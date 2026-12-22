# Changelog

## 2.1.0 (2026-12-22)

### Added

- `FRONTENDS-STACK-CHOICE`: recommends Nuxt with Vue for new storefronts, with the parts missing for React and the exceptions.
- `FRONTENDS-CAPABILITY-MAP`: what packages, starter and Store API offer, what is missing, hard limits, own work.
- `FRONTENDS-PROJECT-PLAYBOOK`: questions, order of work, recommendations, definition of done, Claude plugins.
- `FRONTENDS-FIELD-NOTES`: decisions and pitfalls from a complete headless shop.

### Changed

- Binding rule: everything that can be set in Shopware for the storefront shows in the headless storefront exactly as set.
- The agent is the default entry point and follows these files.
- Package versions updated, the deprecated demo store is no longer the suggested start.
- Session reference names the readable cookie and the httpOnly alternative.

## 2.0.1 (2026-10-14)

### Changed

- The copied list of plugin rules in the agents is replaced by a pointer to `sw-testing-standard` and the plugin rule book in `sw-guidelines`.

## 2.0.0 — 2026-08-20

Restructured from 19 skills into 3 domain skills. **Breaking:** every skill ID changed.

### Why

19 skills cost 9,975 characters of the skill listing budget — 125 % of the 8,000 available at a
200k context window, from this plugin alone. Claude Code truncates descriptions on overflow starting
with the least-used skills, so most of these silently stopped auto-activating.

### Changed

- **19 skills → 3**, grouped by domain. Listing cost 9,975 → 873 characters
  (125 % → 11 %).
- **No knowledge removed.** Every former `SKILL.md` body became a reference file; all reference
  files and bundled assets carried over, verified by content against a backup of the old layout
  (`scripts/verify-bundle.py`). 38 reference files and 5 bundled files remain.
- **References are flat siblings**, one level deep, with a table of contents in every file over
  100 lines that has more than two sections.
- **Descriptions rewritten** to the `<statement>. Use when <anchor>` pattern, under 200 characters,
  anchored on vocabulary specific to this domain rather than generic nouns.
- **`license` MIT**; author reduced to a GitHub handle.

Each former skill is now a file named after its topic inside the domain directory. The domain
`SKILL.md` maps them.

## 1.0.0

Initial release — 19 skills, one per documentation topic.
