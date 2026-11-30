# shopware-lsp binary

The script looks for the binary in `$SHOPWARE_LSP`, then on `PATH`, then in `~/bin/shopware-lsp`.

## Install or update

The `check` command with `-json` needs a 0.3.x pre-release; 0.1.x has neither. Pick the archive for the
platform from the [releases](https://github.com/shopware/shopware-lsp/releases) and verify it against
`checksums.txt`:

```bash
v=0.3.61; a=shopware-lsp_${v}_darwin_arm64.zip      # darwin_amd64, linux_amd64, linux_arm64, windows_amd64
d=$(mktemp -d) && cd "$d"
gh release download "$v" -R shopware/shopware-lsp -p "$a" -p checksums.txt
grep " $a\$" checksums.txt | shasum -a 256 -c -
unzip -q "$a" && install -m 755 shopware-lsp ~/bin/shopware-lsp
shopware-lsp version
```

## Cost

- **Index**: built on the first run per shop root and cached in `~/Library/Caches/shopware-lsp/<hash>`
  (Linux: `~/.cache/shopware-lsp`). About 30 s and up to 1 GB on a full 6.7 shop; later runs take 5 to 8 s.
- **Memory**: about 1 GB resident during a run over all extensions.
- **Root**: the directory holding `vendor/shopware/core`. The script finds it from the current directory,
  including a `shopware/` subdirectory of a DDEV project. The index needs `vendor`; only the output is
  limited to source files.

## Not used

The binary also offers `mcp` and `serve`. Both are avoided: one MCP `diagnostics` call returned 755,000
characters on the same shop, and the entity schema tools return about 120,000 characters each.
