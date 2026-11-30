#!/usr/bin/env python3
"""Compact Shopware diagnostics: runs `shopware-lsp check` on plugin source only and prints a short digest."""
import argparse
import collections
import json
import os
import re
import shutil
import subprocess
import sys
import time

PRUNE = {"node_modules", "vendor", "public", "dist", "build", ".git", "var", "coverage", ".cache", "storybook-static"}
EXTENSIONS = {".php", ".twig", ".js", ".ts", ".mjs", ".vue", ".xml", ".yml", ".yaml", ".json", ".scss"}
MAX_FILE_BYTES = 400_000
SEVERITY = {1: "E", 2: "W", 3: "I", 4: "H"}
SEVERITY_RANK = {"error": 1, "warning": 2, "info": 3, "hint": 4}
ABBREVIATIONS = (
    ("Resources/app/administration/src/", "adm/"),
    ("Resources/app/storefront/src/", "sf/"),
    ("Resources/views/", "views/"),
    ("Resources/config/", "config/"),
)
QUOTED = re.compile(r"'([^']*)'")


def find_binary():
    for candidate in (os.environ.get("SHOPWARE_LSP"), shutil.which("shopware-lsp"), os.path.expanduser("~/bin/shopware-lsp")):
        if candidate and os.access(candidate, os.X_OK):
            return candidate
    return None


def is_shop_root(path):
    has_core = os.path.isdir(os.path.join(path, "vendor/shopware/core")) or os.path.isdir(os.path.join(path, "vendor/shopware/platform"))
    return has_core and os.path.isfile(os.path.join(path, "bin/console")) and os.path.isdir(os.path.join(path, "custom"))


def find_root(start):
    path = os.path.abspath(start)
    while True:
        for candidate in (path, os.path.join(path, "shopware")):
            if is_shop_root(candidate):
                return candidate
        parent = os.path.dirname(path)
        if parent == path:
            return None
        path = parent


def extension_dirs(root, folder):
    base = os.path.join(root, "custom", folder)
    if not os.path.isdir(base):
        return []
    return sorted(os.path.join(base, name) for name in os.listdir(base) if os.path.isdir(os.path.join(base, name)) and not name.startswith("."))


def resolve_targets(root, names, cwd):
    if names:
        targets = []
        for name in names:
            path = os.path.abspath(name)
            if not os.path.isdir(path):
                matches = [d for folder in ("static-plugins", "plugins", "apps") for d in extension_dirs(root, folder) if os.path.basename(d) == name]
                if not matches:
                    sys.exit(f"sw-check: unknown plugin or path '{name}'")
                path = matches[0]
            targets.append(path)
        return targets
    custom = os.path.join(root, "custom") + os.sep
    if cwd.startswith(custom):
        parts = cwd[len(custom):].split(os.sep)
        if len(parts) >= 2:
            return [os.path.join(custom, parts[0], parts[1])]
    targets = extension_dirs(root, "static-plugins") or extension_dirs(root, "plugins")
    return targets + extension_dirs(root, "apps")


def source_files(target):
    start = os.path.join(target, "src") if os.path.isdir(os.path.join(target, "src")) else target
    files = []
    for directory, subdirs, names in os.walk(start):
        subdirs[:] = [d for d in subdirs if d not in PRUNE and not d.startswith(".")]
        for name in names:
            if os.path.splitext(name)[1] not in EXTENSIONS or ".min." in name:
                continue
            path = os.path.join(directory, name)
            if os.path.getsize(path) <= MAX_FILE_BYTES:
                files.append(path)
    return files


def run_check(binary, root, files):
    diagnostics = []
    relative = [os.path.relpath(f, root) for f in files]
    for offset in range(0, len(relative), 3000):
        result = subprocess.run(
            [binary, "-root", root, "-json", "check", "-severity", "hint", "-fail-on", "error", *relative[offset:offset + 3000]],
            cwd=root, capture_output=True, text=True,
        )
        try:
            diagnostics.extend(json.loads(result.stdout or "[]") or [])
        except json.JSONDecodeError:
            tail = " | ".join((result.stderr or result.stdout).strip().splitlines()[-3:])
            sys.exit(f"sw-check: shopware-lsp failed (rc={result.returncode}): {tail[:300]}")
    return diagnostics


class Source:
    def __init__(self):
        self.cache = {}

    def text(self, path):
        if path not in self.cache:
            try:
                with open(path, encoding="utf-8", errors="replace") as handle:
                    self.cache[path] = handle.read()
            except OSError:
                self.cache[path] = ""
        return self.cache[path]

    def line(self, path, number):
        lines = self.text(path).split("\n")
        return lines[number] if 0 <= number < len(lines) else ""


def is_false_positive(code, message, path, line, source):
    if code in ("php.arguments", "php.returnType") and "::empty(" in line:
        return True
    if code == "php.returnType" and re.search(r"expected return type iterable<.*>, got \S+Collection$", message, re.I):
        return True
    if code == "symfony.service.missing" and message.startswith("Service '."):
        return True
    if code == "symfony.parameter.missing":
        name = (QUOTED.findall(message) or [""])[0]
        if f"%{name}%" not in line and "getParameter(" not in line and "param(" not in line:
            return True
    if code in ("frontend.snippet.missing", "symfony.translation.key.missing", "admin.snippet.missing"):
        key = (QUOTED.findall(message) or [""])[0]
        if not key or (" " not in key and (key.endswith(".") or key.startswith("."))):
            return True
        if re.search(r"['\"][\w.-]+\.['\"]\s*~", line):
            return True
        if "~" in line and f"'{key}'" not in line and f'"{key}"' not in line:
            return True
    if code == "admin.cms-element.not-found":
        name = (QUOTED.findall(message) or [""])[0]
        if re.match(r"\s*['\"]?" + re.escape(name) + r"['\"]?\s*:\s*\{", line):
            return True
    if code == "twig.function.deprecated" and "sandboxed" in message and "sandboxed" not in source.text(path):
        return True
    return False


def short_location(path, line, plugin_of):
    plugin, rest = plugin_of(path)
    rest = rest[4:] if rest.startswith("src/") else rest
    for long, short in ABBREVIATIONS:
        if rest.startswith(long):
            rest = short + rest[len(long):]
            break
    parts = rest.split("/")
    if len(parts) > 5:
        rest = "/".join(parts[:1] + ["…"] + parts[-3:])
    return f"{plugin}:{rest}" + (f":{line}" if line else "")


def template_of(messages):
    if len(set(messages)) == 1:
        return messages[0], ""
    if all(QUOTED.search(m) for m in messages):
        return QUOTED.sub("'…'", messages[0]), ""
    words = [m.split(" ") for m in messages]
    prefix = []
    for column in zip(*words):
        if len(set(column)) > 1:
            break
        prefix.append(column[0])
    common = " ".join(prefix) + (" " if prefix else "")
    return common + "…", common


def token_of(message, common):
    quoted = QUOTED.findall(message)
    if quoted and not common:
        return ",".join(quoted)
    return message[len(common):] if common and message.startswith(common) else message


def main():
    parser = argparse.ArgumentParser(description="Compact shopware-lsp diagnostics for plugin source code.")
    parser.add_argument("targets", nargs="*", help="plugin names or directories (default: plugin of cwd, else all own plugins)")
    parser.add_argument("--code", action="append", default=[], help="show only this rule code (repeatable, prefix match)")
    parser.add_argument("--limit", type=int, default=3, help="locations per rule code, 0 = all")
    parser.add_argument("--severity", default="hint", choices=list(SEVERITY_RANK), help="minimum severity")
    parser.add_argument("--max-lines", type=int, default=60, help="hard cap on printed lines, 0 = none")
    parser.add_argument("--raw", action="store_true", help="keep findings the false-positive filter drops")
    args = parser.parse_args()

    binary = find_binary()
    if not binary:
        sys.exit("sw-check: shopware-lsp not found; install it as described in the sw-check skill (BINARY.md)")
    cwd = os.getcwd()
    root = find_root(cwd)
    if not root:
        sys.exit("sw-check: no Shopware root (vendor/shopware/core) above the current directory")
    targets = resolve_targets(root, args.targets, cwd)
    files = [f for t in targets for f in source_files(t)]
    if not files:
        sys.exit("sw-check: no source files found")

    started = time.time()
    diagnostics = run_check(binary, root, files)
    elapsed = time.time() - started

    targets_sorted = sorted(targets, key=len, reverse=True)

    def plugin_of(path):
        for target in targets_sorted:
            if path.startswith(target + os.sep):
                return os.path.basename(target), path[len(target) + 1:]
        return "?", os.path.relpath(path, root)

    source = Source()
    groups = collections.defaultdict(list)
    seen = set()
    dropped = 0
    minimum = SEVERITY_RANK[args.severity]
    for entry in diagnostics:
        diagnostic = entry.get("diagnostic", {})
        path = entry.get("uri", "").removeprefix("file://")
        code = str(diagnostic.get("code") or diagnostic.get("source") or "unknown")
        severity = diagnostic.get("severity") or 4
        message = " ".join(str(diagnostic.get("message", "")).split())
        number = diagnostic.get("range", {}).get("start", {}).get("line", 0)
        if severity > minimum or any(f"/{d}/" in path for d in PRUNE):
            continue
        if args.code and not any(code.startswith(c) for c in args.code):
            continue
        key = (path, number, QUOTED.findall(message)[:1] and QUOTED.findall(message)[0])
        if code in ("frontend.snippet.missing", "symfony.translation.key.missing"):
            if key in seen:
                continue
            seen.add(key)
        if not args.raw and is_false_positive(code, message, path, source.line(path, number), source):
            dropped += 1
            continue
        groups[code].append((severity, path, number + 1, message))

    out = []
    total = sum(len(v) for v in groups.values())
    counts = collections.Counter(SEVERITY[min(i[0] for i in v)] for v in groups.values() for _ in v)
    summary = " ".join(f"{s}{counts[s]}" for s in "EWIH" if counts[s])
    out.append(f"sw-check {len(targets)} ext, {len(files)} files, {elapsed:.0f}s: {total} findings ({summary or 'clean'}), {dropped} false positives dropped")
    for code, items in sorted(groups.items(), key=lambda kv: (min(i[0] for i in kv[1]), -len(kv[1]), kv[0])):
        severity = SEVERITY[min(i[0] for i in items)]
        messages = [i[3] for i in items]
        template, common = template_of(messages)
        variable = len(set(messages)) > 1
        out.append(f"{severity} {code} {len(items)}: {template[:140]}")
        limit = args.limit or len(items)
        if variable:
            tokens = collections.OrderedDict()
            for _, path, line, message in items:
                token = token_of(message, common)
                tokens.setdefault(token, []).append(short_location(path, line, plugin_of))
            shown = list(tokens.items())[:limit]
            for token, locations in shown:
                extra = f" (+{len(locations) - 1})" if len(locations) > 1 else ""
                out.append(f"  {token[:80]} @ {locations[0]}{extra}")
            if len(tokens) > limit:
                out.append(f"  +{len(tokens) - limit} more")
        else:
            per_file = collections.Counter()
            first_line = {}
            for _, path, line, _ in items:
                per_file[path] += 1
                first_line.setdefault(path, line)
            shown = per_file.most_common(limit)
            parts = [short_location(p, first_line[p] if n == 1 else 0, plugin_of) + (f"({n})" if n > 1 else "") for p, n in shown]
            rest = len(per_file) - len(shown)
            out.append("  " + ", ".join(parts) + (f", +{rest} files" if rest > 0 else ""))
    if args.max_lines and len(out) > args.max_lines:
        hidden = len(out) - args.max_lines + 1
        out = out[:args.max_lines - 1] + [f"… {hidden} lines cut; narrow with --code <code> or a plugin name"]
    print("\n".join(o if len(o) <= 180 else o[:179] + "…" for o in out))
    return 1 if counts["E"] else 0


if __name__ == "__main__":
    sys.exit(main())
