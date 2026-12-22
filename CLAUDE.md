# REM-Fit UK theme: rules for every agent

This is the REM-Fit UK Shopify theme (Booster). Read this file, [DESIGN.md](DESIGN.md) and [REDESIGN-PROGRESS.md](REDESIGN-PROGRESS.md) before changing anything, and follow them exactly. If a request conflicts with them, say so before you act.

## How changes ship

- `master` syncs to the live theme through Shopify's GitHub integration. A push to `master` is live straight away.
- Run `git fetch` before you push. Integrate other people's commits (Giorgi's, Laurie's, the Shopify bot's). Never force-push, rebase shared history or drop anyone's commits.
- One-line commit messages that say what changed.
- Theme code changes go through this repo. Don't make or publish theme copies, and don't edit theme files through the Admin API: they drift from git and get overwritten.
- `templates/*.json`, `sections/*-group.json` and `config/settings_data.json` belong to the theme editor. Its saves come back as "Update from Shopify" commits and win over local edits. Re-read these files right before you edit them, and prefer putting content in through the editor or a section's schema presets. A template holds at most 25 sections.
- Keep each file's line endings as they are (some files are CRLF). Check `git diff --stat` before you commit: a whole-file diff means you changed them.

## The redesign convention

The header, the homepage sections and the footer are the redesign, built from DESIGN.md. Every new or changed piece of UI follows it.

- **Files.** A section is `sections/rf-<name>.liquid` with its own `assets/rf-<name>.css` and, only if it needs one, `assets/rf-<name>.js`, loaded from the section. Shared snippets are `snippets/rf-*.liquid`. Each section has its own class prefix (`rf-<name>__…`).
- **Base.** The section's root element carries `rf` and one colour pair class (`rf-bg-white`, `rf-bg-lav`, `rf-bg-purple`, `rf-bg-deep`). Use `rf-wrap`, `rf-btn`, `rf-link` and the rest of `assets/rf-base.css`. Colours, sizes, radii, shadows and easing come from the tokens in `assets/redesign.tokens.css`, never raw values. Two neighbouring sections never share a background.
- **Booster CSS.** The sections run inside `layout/theme.liquid`, where Booster's global CSS also applies. After a change, compare the computed styles of your section with the same section on `/?view=redesign`. Fix a leak in `rf-base.css`, or by keeping the Booster rule away from `.rf` (for example `a:not(.button):not(.rf a):hover`), not with `!important`.
- **Code.** Plain and small: CSS first, and a small custom element that only flips state. No libraries (sliders use native scroll snap). In rf Liquid files, no header or paragraph comments; a one-line comment only where something would break otherwise. Explanations go in REDESIGN-PROGRESS.md.
- **What the client can edit.** Copy, links, images, products and collections, repeating items as blocks, on/off toggles, and timing such as auto-advance. Not colours, fonts, sizes or spacing. Setting labels are plain English, and help text is one or two short sentences. Every section ships real defaults in its schema `presets`. Add a schema setting in the same edit as the Liquid that reads it, or before it.
- **DESIGN.md's hard rules** (no italics, uppercase, positive letter spacing, em dashes, emoji, decorative gradients, glow and the rest) apply to everything you write: markup, CSS, defaults, help text and docs. Don't force them on content the client types in the editor.
- **Check** at 390, 768 and 1440 wide (also 1100 and 1280 for desktop layouts): no sideways scroll, nothing clipped, reduced motion respected, `shopify theme check` clean for the files you touched.
- **Record it.** Update REDESIGN-PROGRESS.md in the same change: the status table, the file table, the customisation table if settings changed, the section's notes, and a dated line in the log.
