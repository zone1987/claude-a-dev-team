---
name: sw-check
description: Compact Shopware diagnostics via shopware-lsp: admin mt-* migration, $tc, snippets, CMS elements, DI, Twig, PHP types. Use when checking Shopware plugin code, shopware-lsp, or sw-check.
---

# sw-check

Runs `shopware-lsp check` over plugin **source only** and prints a digest of about 60 lines, grouped by
rule code. A full shop costs about 1,600 tokens instead of 1.1 MB of raw diagnostics.

## Run

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/sw_check.py" [plugin-name|dir ...]
```

- **Scope**: run inside a plugin directory to check only that plugin; from the shop root it checks every
  extension in `custom/static-plugins` (else `custom/plugins`) plus `custom/apps`. Name plugins to narrow it.
- **Pruned, never read**: `vendor`, `node_modules`, `public`, `dist`, `build`, `var`, `coverage`, `*.min.*`.
- **Drill down** into one rule instead of rerunning broad: `--code admin.snippet --limit 0`.
- **Other flags**: `--severity warning` drops hints, `--max-lines N` caps output, `--raw` disables the
  false-positive filter.
- **Exit code** 1 when an error remains, so it works as a gate.

## Reading the digest

- **Line 1**: extensions, files, seconds, findings per severity (`E` error, `W` warning, `H` hint), filtered count.
- **Group line**: `<sev> <code> <count>: <message>`; `'…'` marks the varying part.
- **Items**: `<value> @ <Plugin>:<path>:<line> (+n)` or, for uniform messages, files with counts.
  `adm/` = `Resources/app/administration/src/`, `sf/` = storefront `src/`, `views/` = `Resources/views/`.

Fix errors first, then `admin.twig.migration.*` and `admin.vue-i18n.tc-deprecated` before a 6.7/6.8 upgrade.
Read only the files a finding names. Confirm an unexpected finding against the source line before
changing code; extend the filter when it is a new false positive.

## Reference map

- **[BINARY.md](references/BINARY.md)**: installing and updating `shopware-lsp`, index cache, first-run cost.
- **[RULE-CODES.md](references/RULE-CODES.md)**: every rule code seen in practice, what it means, the fix, and
  the false positives the script drops.

## Source

Wraps [shopware/shopware-lsp](https://github.com/shopware/shopware-lsp) `check` (0.3.61 pre-release,
retrieved 2026-11-30). Filter rules were measured against 13 production plugins on Shopware 6.7.
