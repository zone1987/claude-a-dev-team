# Changelog

## 2.0.3 (2026-11-30)

### Changed

- `shopware-migrator` takes its inventory of removed `sw-*` components, `$tc`, deprecated props, blocks and
  methods from `sw-check`, and verifies with it that no migration finding is left.

## 2.0.2 (2026-10-14)

### Changed

- `DEPRECATION-HANDLING.md`: deprecations are registered in `docs/DEPRECATIONS.md` (with `@deprecated` on the using
  element), the upgrade steps live in `docs/UPGRADE-<next>.md`, both excluded from the release archive.

## 2.0.1 (2026-10-14)

### Changed

- The copied list of plugin rules in the agents is replaced by a pointer to `sw-testing-standard` and the plugin rule book in `sw-guidelines`.

## 2.0.0 — 2026-08-20

Restructured from 8 skills into 2 domain skills. **Breaking:** every skill ID changed.

### Why

8 skills cost 3,525 characters of the skill listing budget — 44 % of the 8,000 available at a
200k context window, from this plugin alone. Claude Code truncates descriptions on overflow starting
with the least-used skills, so most of these silently stopped auto-activating.

### Changed

- **8 skills → 2**, grouped by domain. Listing cost 3,525 → 550 characters
  (44 % → 7 %).
- **No knowledge removed.** Every former `SKILL.md` body became a reference file; all reference
  files and bundled assets carried over, verified by content against a backup of the old layout
  (`scripts/verify-bundle.py`). 1061 reference files and 9 bundled files remain.
- **References are flat siblings**, one level deep, with a table of contents in every file over
  100 lines that has more than two sections.
- **Descriptions rewritten** to the `<statement>. Use when <anchor>` pattern, under 200 characters,
  anchored on vocabulary specific to this domain rather than generic nouns.
- **`license` MIT**; author reduced to a GitHub handle.

Each former skill is now a file named after its topic inside the domain directory. The domain
`SKILL.md` maps them.

## 1.0.0

Initial release — 8 skills, one per documentation topic.
