# Redesign progress

Header, footer and homepage redesign for REM-Fit UK. Deadline: **25 December 2026**.
Built in this Booster theme (not the Dawn migration) because of the deadline.

- Design rules: [DESIGN.md](DESIGN.md). Tokens: [assets/redesign.tokens.css](assets/redesign.tokens.css). Follow both exactly.
- Visual reference (approved canvas): https://claude.ai/artifact/NzKHTqjVqavbmGjCyNdyeP
- Each component is built from its own written prompt. The canvas is a visual reference only.

## How to preview

| Where | URL |
|---|---|
| Live theme (after master is pushed) | `https://www.rem-fit.co.uk/?view=redesign` |
| Development theme | `https://rem-fit-uk.myshopify.com/?preview_theme_id=191848907132&view=redesign` |

The preview page has `noindex` (set in the layout while the template suffix is `redesign`). Customers never see it unless they have the link.

Local `shopify theme dev` shows an upload error on every page because of `assets/site.webmanifest` ("Cannot overwrite generated asset"). This was already the case before the redesign. Use the development theme link instead.

## Status

| # | Piece | Status | Notes |
|---|---|---|---|
| 0 | Structure (layout, template, groups, base CSS) | Done, 2 Dec | Checked on the development theme |
| 1 | Header: topbar, nav, mega menu, mobile drawer | Waiting for prompt | |
| 2 | Hero | Waiting for prompt | |
| 3 | Awards and promises | Waiting for prompt | |
| 4 | Shop the range (shop by sleeper) | Waiting for prompt | |
| 5 | What's inside | Waiting for prompt | |
| 6 | Reviews | Waiting for prompt | |
| 7 | Complete the bed | Waiting for prompt | |
| 8 | Sleep, researched | Waiting for prompt | |
| 9 | Footer with SEO text | Waiting for prompt | |
| 10 | Switch over to live | Not started | See the checklist below |

Section order and backgrounds come from DESIGN.md 2: topbar purple-deep, nav white, hero purple, awards white, shop by sleeper purple, look inside white, reviews lav-tint, complete the bed purple, research lav-tint, footer purple-deep.

## How it is built

**A separate layout instead of branches in `theme.liquid`.** `theme.liquid` loads about 500KB of global Booster CSS (`rem-fit.css` and the inlined `global-scss`). That CSS includes uppercase text and positive letter-spacing, both banned by DESIGN.md. It also has header JS hardcoded to the old header. The redesign layout loads none of it, so nothing we build can break the existing pages.

| File | What it does |
|---|---|
| [layout/redesign.liquid](layout/redesign.liquid) | Clean layout: Nunito, tokens, `rf-base.css`, tracking copied from `theme.liquid`, then the header group, `content_for_layout` and the footer group. No Booster CSS, `booster.js` or jQuery. |
| [templates/index.redesign.json](templates/index.redesign.json) | The redesigned homepage, using `"layout": "redesign"`. No sections yet. |
| [sections/rf-header-group.json](sections/rf-header-group.json) | "Redesign header" section group. Empty. |
| [sections/rf-footer-group.json](sections/rf-footer-group.json) | "Redesign footer" section group. Empty. |
| [assets/rf-base.css](assets/rf-base.css) | Shared base from DESIGN.md, scoped to `.rf`. |

### Tracking and apps in the redesign layout

Copied from `theme.liquid`. **If any of these change in `theme.liquid`, change them in `layout/redesign.liquid` too.**

- Hyros script, `_conv_*` variables, Clarity (`xbg1rj5w2u`)
- `schema-organization` and `schema-breadcrumbs` snippets
- `settings.headHTML`, `settings.headJS`, `settings.bodyHTML` (holds the GTM noscript), `settings.bodyJS`
- Gorgias chat button styling, and hiding it on mobile
- `inject-js-after-scroll-or-click` (Google Ads, GTM, Trustpilot, Klarna and the rest, loaded after the first scroll or click)
- `content_for_header`, with the same Klarna `remove:` filter

Checked on the development theme on 2 December: Rebuy Smart Cart, Gorgias, Klaviyo, GTM and Clarity all load. The console shows the same four errors as the live homepage and nothing new.

### Base CSS (`assets/rf-base.css`)

- Everything is scoped to `.rf` (the `<body>` in the redesign layout). The reset uses `:where()` so section styles override it easily.
- Sections that will later run inside `theme.liquid` (header, footer) must put `rf` on their own root element.
- Colour pairs: put one of `.rf-bg-white`, `.rf-bg-lav`, `.rf-bg-purple` or `.rf-bg-deep` on a section. Children read `--rf-c-heading`, `--rf-c-body`, `--rf-c-muted`, `--rf-c-link`, `--rf-c-hl` and `--rf-c-eyebrow`.
- Layout: `.rf-wrap` (container and gutters), `.rf-section` (vertical padding), `.rf-rail` (sideways scroller under 1100px).
- Section header: `.rf-head`, `.rf-h2`, `.rf-lead`, `.rf-hl` (highlighted phrase), `.rf-eyebrow`.
- Buttons and links: `.rf-btn` with `--primary` (on light), `--light` (on purple) or `--orange`. Also `.rf-icon-btn` (and `--lg`), `.rf-link`, `.rf-arrow-link`.
- The highlighted phrase in headings uses `--rf-orange-text` on light backgrounds rather than `--rf-orange`, following the DESIGN.md 12 contrast rule.

### Conventions

- Each section uses its own class prefix, so styles never collide (DESIGN.md 7).
- Header and footer sections go into `rf-header-group` and `rf-footer-group`. Homepage sections go into `index.redesign.json`.
- Prices, images and product names come from Shopify, never from the canvas (see open items).

## Open items and decisions needed

| # | Item | Owner | Status |
|---|---|---|---|
| 1 | **Prices.** Live prices differ from the canvas (Pocket 1000 is from £314.99 live, £349.99 on the canvas). Sections must take prices from Shopify. | Us | Rule noted |
| 2 | **Monthly finance terms.** The product page splits price over 3, 6, 9 or 12 months by price band (under £50, £50 to £250, £250 to £450, £450+, rounded to the pound). The canvas shows pillows and protectors "over 3 months", but the product-page rule gives 6. Which is right? | Laurie | Open |
| 3 | **Trustpilot count.** DESIGN.md says "4.2 out of 5 from 2,914+ reviews, check the live count". Get the real numbers before launch. | Laurie | Open |
| 4 | **Firmness (tension) data.** No product metafield holds firmness. Today it is hardcoded in snippets (6/10 Medium, 7/10 Medium-firm and so on). The mega menu, hero and shop-by-sleeper all need it. Decide where it lives: section settings or a product metafield. | Us and Laurie | Open |
| 5 | **Search.** The canvas has a search button but no designed search state. | Us | Open |
| 6 | **Quiz link.** "Find my mattress, 7 questions, 5% off" should point to the new Mattress Finder. That quiz is still an alternate template (`/pages/mattress-finder?view=mattress-quiz`), waiting for Laurie's sign-off. | Laurie | Open |
| 7 | **GTM tag uses jQuery.** An old Magento-era Google Ads remarketing tag in GTM-NFT2J24 (it checks `body.catalog-product-view`) calls `jQuery`. It already fails on live because GTM runs before jQuery loads. Not a regression, but whoever owns GTM should rewrite or remove it. | GTM owner | Open |
| 8 | **Klarna `remove:` filter no longer works.** Klarna's script URL has changed, so the filter on `content_for_header` strips nothing. `theme check` flags it as an error. Kept in both layouts for now. | Us | Later |
| 9 | **Fonts.** Nunito loads from Google Fonts, as DESIGN.md says. Self-hosting it on the Shopify CDN would be faster (`theme check` warns about remote assets). | Us | Later |

## Switch-over checklist (after approval)

- [ ] Run `shopify theme list -s rem-fit-uk` and confirm which theme is live. Laurie's Claude sometimes publishes "(Claude)" copies, so diff the live theme against master before publishing anything.
- [ ] Homepage: move the sections from `index.redesign.json` into `index.json` and set `"layout": "redesign"` there. With no suffix, the `noindex` tag goes away automatically.
- [ ] Header and footer on every other page: render `rf-header-group` and `rf-footer-group` in `theme.liquid` in place of the old header, info bars and footer. Test early for old CSS leaking in, ideally around mid-December, not on the 24th.
- [ ] Remove or adapt the old sticky-header JS in `theme.liquid`, which targets `#shopify-section-header--default`.
- [ ] Check that the basket icon opens Rebuy Smart Cart and that the cart count updates.
- [ ] Confirm the tracking list above still matches `theme.liquid`.
- [ ] Check every page type (home, product, collection, cart, page, blog, search, account) at 390, 768 and 1440px.

## Log

- **2 Dec 2026.** Decided on the separate layout and building in Booster. Added the layout, preview template, empty header and footer groups and `rf-base.css`. Fixed the token file name in DESIGN.md. Checked on the development theme. Master was caught up with live and published by the user; `REM-fit/master` is the live theme.
