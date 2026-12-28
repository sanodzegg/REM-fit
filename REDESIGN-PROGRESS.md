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

**Editing the redesign template in the theme editor.** Choosing "redesign" from the editor's page picker keeps showing the old homepage. On the development theme (local `shopify theme dev` or its preview link), the redesign page has a "Dev only: edit the redesign in the theme editor" link at the top that opens this (`layout/redesign.liquid`; never shown on the live theme or inside the editor; remove at go-live):
https://admin.shopify.com/store/rem-fit-uk/themes/187478212988/editor?previewPath=%2F%3Fview%3Dredesign
You're on the right template when the left panel shows "Redesign header" and "Redesign footer".

The preview page has `noindex` (set in the layout while the template suffix is `redesign`). Customers never see it unless they have the link.

Local `shopify theme dev` shows an upload error on every page because of `assets/site.webmanifest` ("Cannot overwrite generated asset"). This was already the case before the redesign. Use the development theme link instead.

## Status

| # | Piece | Status | Notes |
|---|---|---|---|
| 0 | Structure (layout, template, groups, base CSS) | Done, 2 Dec | Checked on the development theme |
| 1a | Header: announcement bar (topbar) | Done, 4 Dec | `rf-announcement-bar`, added through the theme editor (df4f668). Checked at 390 and 1440 |
| 1b | Header: nav, mega menu, mobile drawer | Built, 5 Dec. Main menu and metafields set up 5 Dec, drawer links menu 6 Dec | `rf-nav`. Checked on the development theme at 390, 768, 1023, 1024, 1100, 1279, 1280, 1400 and 1440, with a 17px Windows scrollbar from 1023 up. Phone header with centred logo and search in the menu, 23 Dec |
| 2 | Hero | Built 6 Dec, rebuilt 12 Dec, rebuilt 22 Dec | `rf-hero`, the canvas "Hero, stakeholder request (Christmas gift)": gift copy and photo with a seal, tension card with five mattresses, trust line. In `index.redesign.json` with the five hybrids and three promises. The 12 Dec "C. Collage" version is saved on the canvas as "Hero, live version saved 22 Dec (backup)". Award badges moved next to the button on 23 Dec. Winter Sale version from 31 Dec |
| 3 | Awards and promises | Built 10 Dec, moved 23 Dec | `rf-awards`, in `index.redesign.json` after the hero. Checked at 390, 768 and 1440. Award badges and the BHF logo still to pick in the editor (open items 22 and 23) |
| 4 | Shop the range (shop by sleeper) | Built 10 Dec, moved 23 Dec | `rf-range`, in `index.redesign.json` after the awards with the five hybrids. Checked at 390, 768 and 1440. Best value photo still to pick (open item 25) |
| 5 | What's inside | Built 11 Dec, moved 23 Dec | `rf-inside`, in `index.redesign.json` after shop the range with the canvas parts and facts. Checked at 390, 768, 1100, 1280 and 1440. Sharper cutaway photo still to upload (open item 28) |
| 6 | Reviews | Built 11 Dec, moved 23 Dec | `rf-reviews`, in `index.redesign.json` after what's inside with the canvas's four reviews. Checked at 390, 768 and 1440. Review picks and the 100,000 claim still to confirm (open items 30 and 31) |
| 7 | Complete the bed | Built 19 Dec, moved 23 Dec | `rf-bed`, in `index.redesign.json` after the reviews with five categories |
| 8 | Sleep, researched | Built 19 Dec, moved 23 Dec | `rf-sleep`, in `index.redesign.json` after complete the bed with the canvas's findings. Checked at 320, 390, 768, 1100, 1280 and 1440. Copy still to confirm (open item 32) |
| 8b | Sleep guides | Built 23 Dec | `rf-blog`, the last homepage section: five picked blog posts and a button to the whole blog. Not from a canvas board, built on Laurie's request |
| 9 | Footer with SEO text | Built 19 Dec, moved 23 Dec | `rf-footer`, in `rf-footer-group.json`. Checked at 320, 390, 768, 1100 and 1440. On every page in `theme.liquid` since 23 Dec (live once pushed) |
| 11 | Finance page | Built 22 Dec | `rf-finance`, template `page.finance`, at `/pages/finance`. States each lender's offer and links to its full terms; the credit warning is in the page intro. All four lenders have approved it, per Laurie |
| 10 | Switch over to live | Header done 21 Dec, hero 22 Dec, footer and the rest of the homepage 23 Dec (live once pushed) | Sections move one by one into `theme.liquid`. See the checklist below |

Section order and backgrounds come from DESIGN.md 2: topbar purple-deep, nav white, hero lav-tint (purple until the 22 Dec gift hero), awards white, shop by sleeper purple, look inside white, reviews lav-tint, complete the bed purple, research lav-tint, footer purple-deep.

## How it is built

**A separate layout instead of branches in `theme.liquid`.** `theme.liquid` loads about 500KB of global Booster CSS (`rem-fit.css` and the inlined `global-scss`). That CSS includes uppercase text and positive letter-spacing, both banned by DESIGN.md. It also has header JS hardcoded to the old header. The redesign layout loads none of it, so nothing we build can break the existing pages.

**Moving sections into theme.liquid (plan since 21 Dec).** The site stays on Booster (no Dawn move). The redesign sections move one by one into the default `theme.liquid`, and `layout/redesign.liquid` is retired once the homepage has moved. So `booster.js` runs alongside every redesign section and can be used by them (for example `BoosterTheme.ELEMENTS.openSearch`, a global `const`, not on `window`). Booster's CSS applies too, so check each section against it before moving it: compare computed styles with the same section on `/?view=redesign`.

- Header: moved 21 Dec. In `theme.liquid`, `{% sections 'rf-header-group' %}` sits directly inside `.container`, not in `.container__top-part`, because the nav's sticky wrapper needs a tall parent. The landing templates (`no-header`, `landing-no-header`, `landing-alt-header`) keep the old info bars and no header, as before. The Mattress Finder's "hide theme chrome" also hides `.shopify-section-group-rf-header-group`.
- Booster CSS leaks found and fixed in `rf-base.css`: global-scss sets `p, span { color: var(--textColor) }`, a 5px radius on `button` and a grey box on `blockquote` (fixed 23 Dec). The reset now has `.rf :where(p, span) { color: inherit }` and `border-radius: 0` on buttons. Booster also sets its own font stack on headings, so the heading reset has `font-family: inherit` (22 Dec). And global-scss has `a:not(.button):hover { color: var(--accentColor) }`, which beats one-class hover rules such as `.rf-mm__pill:hover` (purple text on the purple pill). That rule now skips links inside `.rf` (`a:not(.button):not(.rf a):hover` in `snippets/global-scss.liquid`), so every redesign link keeps its own hover; old pages are unchanged (22 Dec).
- Hero: moved 22 Dec. `rf_hero` replaces the old `custom-homepage-hero` (key `hero`) at the top of `templates/index.json`, after the disabled video section. The old hero was removed, not disabled, because a template holds at most 25 sections and the file already had 25; its settings are in git (def414e). Computed styles match `/?view=redesign` at 390 and 1440.
- Rest of the homepage: moved 23 Dec. `templates/index.json` now holds only the redesign: the hero, then `rf_awards`, `rf_range`, `rf_inside`, `rf_reviews`, `rf_bed` and `rf_sleep`, copied from `index.redesign.json` with their content (the disabled old video section at the top stays). Every old Booster section in between was removed, since the redesign is the whole homepage and the file was at the 25-section limit: the active ones were a video row, two icon column rows, two featured collections, an image and picture row, a video and text row, the 24-review testimonial slider, two image and text rows, a second video row, the blog posts row, the "Better Sleep, Backed by Science" SEO text (the footer's SEO text replaces it) and two custom HTML "Original research" blocks (Sleep, researched links the same research pages). Their settings are in git (78bc210). One Booster leak: global-scss styles every `blockquote` (grey box, 36px padding, 1.2em text, a left border), which hit the review quotes. `rf-base.css` now resets it under `.rf`. After that, computed styles of all six sections match `/?view=redesign` at 390, 768, 1100, 1280 and 1440. The only Booster hover or focus rules that reach them are `button:hover` (a pointer cursor) and `:focus { outline: 0 }`, which the `.rf :focus-visible` ring beats.
- Top links (22 Dec): the old grey `top-info-bar` is rebuilt as `rf-top-links`, between the announcement bar and the nav in the header group. It uses the same two menus (`top-bar-menu` left, `top-bar-menu-right-2` right), picked in the section settings.
- The old footer's phone bottom bar (`mobile-bottom-navigation`, z-index 99) stays, without its Menu item (22 Dec), since the new nav has the menu. It covered the bottom of the drawer, so `rf-nav.css` hides it while the menu is open (`html.rf-nav-lock`).
- The terms page's own CSS (in the page content) leaves 20px above a section it jumps to, which put headings behind the sticky nav. `rf-nav.css` sets `.rf-legal .rf-block` to 96px, and from 901px starts the sticky contents list below the nav, scrolling inside itself on short screens (22 Dec).
- Footer: moved 23 Dec. In `theme.liquid`, `{% sections 'rf-footer-group' %}` replaces `footer` and `subfooter` (subfooter had no blocks). `.wrapper--bottom` (info badges and the footer) now sits after `</main>`, not inside it, so the footer is the page's footer landmark; the info badges band stays as it was. The landing templates show the new footer, as they showed the old one. booster.js has nothing to do with the footer, so nothing in it changed. What `sections/footer.liquid` also did: the phone bottom bar (`mobile-bottom-navigation`) and the price badge tooltip script (`snippets/layout__saving-badge-tooltip.liquid`, unchanged) now render from `theme.liquid` after the footer. The Klaviyo embed `SWwMvG` was the old "Get Exclusive Discounts" signup, which the new footer's newsletter replaces, so it is dropped (open item 34 now matters). The PDP's space above the footer (`pdp-reworked.css`) now targets `.shopify-section-group-rf-footer-group`, and the Mattress Finder's "hide theme chrome" also hides the phone bar, which is no longer inside `.wrapper--bottom`. Below 768px the fixed 55px phone bar covered the end of the footer (it hid the old footer's last line too), so `rf-footer.css` adds 55px to the footer's bottom padding when the bar is on the page. `sections/footer.liquid` and `subfooter.liquid` are no longer rendered; delete them once the footer has been live for a while.
- Dropped with the old header: the Booster search pop-up (the new search icon goes to `/search` until the new search design is built, which can use Booster's search or Shopify's `/search/suggest` directly), and two extras already hidden on live (the product quick-nav bar and the homepage icon row).

| File | What it does |
|---|---|
| [layout/redesign.liquid](layout/redesign.liquid) | Clean layout: Nunito, tokens, `rf-base.css`, tracking copied from `theme.liquid`, then the header group, `content_for_layout` and the footer group. No Booster CSS, `booster.js` or jQuery. |
| [templates/index.redesign.json](templates/index.redesign.json) | The redesigned homepage, using `"layout": "redesign"`. Holds the hero, the awards and promises, shop the range, what's inside, the reviews, complete the bed and sleep, researched. |
| [sections/rf-header-group.json](sections/rf-header-group.json) | "Redesign header" section group. Holds the announcement bar (four default messages) and the nav (five Mega menu blocks seeded from the canvas). |
| [sections/rf-announcement-bar.liquid](sections/rf-announcement-bar.liquid) | Announcement bar (topbar). Class prefix `rf-ab`. Loads its own CSS and JS. |
| [assets/rf-announcement-bar.css](assets/rf-announcement-bar.css) / [.js](assets/rf-announcement-bar.js) | Topbar styles, and the `<rf-announcement-bar>` custom element that runs the rotation. |
| [sections/rf-nav.liquid](sections/rf-nav.liquid) | Nav bar, desktop mega menus and the phone and tablet drawer. Class prefixes `rf-nav`, `rf-mm`, `rf-dr`. |
| [snippets/rf-nav-product.liquid](snippets/rf-nav-product.liquid) | One product as a mega menu card or a drawer row: short name, firmness gauge, price and monthly price. |
| [assets/rf-nav.css](assets/rf-nav.css) / [.js](assets/rf-nav.js) | Nav styles, and the `<rf-nav>` custom element (open and close, scroll lock, Rebuy basket, editor block selection). |
| [sections/rf-hero.liquid](sections/rf-hero.liquid) | Hero, the Christmas gift version with "Find your tension" below. Class prefix `rf-hero`. |
| [snippets/rf-was.liquid](snippets/rf-was.liquid) | The crossed-out price before a sale, for the hero and shop the range. It takes the compare-at price of the size behind the "from" price, and shows nothing when that size isn't reduced. Styled as `.rf-was` in `rf-base.css`. |
| [snippets/rf-hero-sale.liquid](snippets/rf-hero-sale.liquid) | The hero's sale version (copy, photo, pillows, 10 years seal), shown between two dates. Pictures: `assets/rf-hero-sale.jpg`, `assets/rf-hero-pillows.webp`. |
| [snippets/rf-hero-winter.liquid](snippets/rf-hero-winter.liquid) | The hero's Winter Sale version, shown from its first day. Pictures: `assets/rf-hero-sale.jpg` and the `assets/rf-hero-snow*.svg`, `rf-hero-flake*.svg` and `rf-hero-drift.svg` artwork. |
| [snippets/rf-dated-text.liquid](snippets/rf-dated-text.liquid) | A text that changes to another one on a set date. Used by the hybrid mattresses page header and range intro. |
| [snippets/rf-hero-award.liquid](snippets/rf-hero-award.liquid) | One award badge in the hero, with its alt text. |
| [assets/rf-hero.css](assets/rf-hero.css) / [.js](assets/rf-hero.js) | Hero styles, and the `<rf-hero>` custom element (picks a mattress and points the button and its line at it). |
| `assets/rf-hero-gift.jpg` | The canvas gift photo (bed, tree, two pillows on lavender), used when no photo is picked. |
| [sections/rf-awards.liquid](sections/rf-awards.liquid) | Awards and promises, the bento. Class prefix `rf-awards`. |
| [assets/rf-awards.css](assets/rf-awards.css) | Awards and promises styles. No JavaScript. |
| [sections/rf-range.liquid](sections/rf-range.liquid) | Shop the range, "Tell us how you sleep": sleeper tabs, spotlight card and the rest of the range. Class prefix `rf-range`. |
| [assets/rf-range.css](assets/rf-range.css) / [.js](assets/rf-range.js) | Shop the range styles, and the `<rf-range>` custom element (tabs, arrow keys, cards, auto-advance, editor block selection). |
| [sections/rf-inside.liquid](sections/rf-inside.liquid) | What's inside, "Look inside": cutaway photo with numbered pins, part card and fact strip. Class prefix `rf-inside`. |
| [assets/rf-inside.css](assets/rf-inside.css) / [.js](assets/rf-inside.js) | What's inside styles, and the `<rf-inside>` custom element (pins, part list, arrows, editor block selection). |
| [sections/rf-reviews.liquid](sections/rf-reviews.liquid) | Reviews, "Sleepers say it best": copy, Trustpilot line and arrows beside a deck of review cards. Class prefix `rf-reviews`. |
| [assets/rf-reviews.css](assets/rf-reviews.css) / [.js](assets/rf-reviews.js) | Reviews styles, and the `<rf-reviews>` custom element (arrows, counter, editor block selection). |
| [sections/rf-bed.liquid](sections/rf-bed.liquid) | Complete the bed: a rail of category photo cards. Class prefix `rf-bed`. |
| [assets/rf-bed.css](assets/rf-bed.css) | Complete the bed styles. No JavaScript. |
| [sections/rf-sleep.liquid](sections/rf-sleep.liquid) | Sleep, researched: copy and bed size guides beside the research bars, stat tiles below. Class prefix `rf-sleep`. |
| [assets/rf-sleep.css](assets/rf-sleep.css) / [.js](assets/rf-sleep.js) | Sleep, researched styles, and the `<rf-sleep>` custom element (the heading's number counts up and the bars grow, once each). |
| [sections/rf-blog.liquid](sections/rf-blog.liquid) / [assets/rf-blog.css](assets/rf-blog.css) | Sleep guides section and its styles. Class prefix `rf-blog`. |
| [snippets/rf-blog-card.liquid](snippets/rf-blog-card.liquid) | One blog post card, large when it is the first. |
| `assets/rf-size-single.svg`, `-double.svg`, `-king.svg` | Size guide icons, from the user's artwork. |
| [snippets/rf-trustpilot.liquid](snippets/rf-trustpilot.liquid) | Trustpilot stars and score line, shared by the nav drawer, the hero and the reviews. |
| [snippets/rf-quiz-offer-switch.liquid](snippets/rf-quiz-offer-switch.liquid) | Quiz offer switch, rendered before `</body>` in `theme.liquid`. From 00:00 on 25 Dec 2026 it changes "10% off" (and the old "7% off") to "5% off", only in sections that link to the Mattress Finder. The quiz itself switches QUIZ10 to QUIZ5 in `assets/mattress-finder.js`. Preview with `?rf_today=2026-12-25`. No end date yet: Laurie will give the date to go back to QUIZ10. |
| [snippets/rf-gocertify-page.liquid](snippets/rf-gocertify-page.liquid) | Loads goCertify in the head on pages whose content has a `<gocertify-iframe>` (key-worker, senior-discount, student-youth-discounts) and reserves space for the frame. Tag Manager's later copy does not duplicate the frame. |
| [sections/rf-finance.liquid](sections/rf-finance.liquid) | Finance page: intro, lender cards, questions and legal text. Class prefix `rf-finance`. |
| [assets/rf-finance.css](assets/rf-finance.css) | Finance page styles. |
| [sections/rf-footer-group.json](sections/rf-footer-group.json) | "Redesign footer" section group. Holds the footer: four Link column blocks and four SEO text blocks. |
| [sections/rf-footer.liquid](sections/rf-footer.liquid) | Footer: statement and newsletter band, payment, social and awards, link columns, SEO text, legal. Class prefix `rf-foot`. |
| [assets/rf-footer.css](assets/rf-footer.css) / [.js](assets/rf-footer.js) | Footer styles, and the `<rf-footer>` custom element (phone accordion, Read more, editor block selection). |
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
- `.rf-btn`, `.rf-icon-btn` and `.rf-link` lift 1px on hover. Each has an invisible 2px ring (`::after`) so a pointer resting on its edge stays over it. Without the ring the hover drops, the button moves back under the pointer and the colour flickers. Anything new that lifts on hover needs the same: a ring at least as wide as the lift, or the hover on a parent that doesn't move. A ring is clipped by `overflow: hidden` on the element itself, so clip an inner layer instead.
- The highlighted phrase in headings uses `--rf-orange-text` on light backgrounds rather than `--rf-orange`, following the DESIGN.md 12 contrast rule.

### Customisation (what the client can change)

The client must be able to run these sections from the theme editor, without being able to change every detail.

- **Editable:**
  - copy, links and images, and the products or collections a section uses
  - repeating items (messages, cards, links) as blocks, which can be added, removed and reordered
  - on/off toggles for optional parts
  - behaviour such as auto-rotate and its timing
- **Not editable:** colours, fonts, sizes, spacing and radii. These come from DESIGN.md, so the design can't drift.
- Setting labels and help text are written in plain English for a non-developer. Help text (setting info and paragraphs) is one or two short sentences at most (decided 6 Dec); the detail lives in this file and the section's header comment. Each section ships with real defaults, in its schema `presets` and in the group or template JSON.

| Section | What the client can change |
|---|---|
| Announcement bar | Messages, up to 6 blocks, each with text, an optional shorter text for phones, an optional link, and an optional first and last day (with products it waits for to go on sale). Auto-rotate on or off. Time per message, 3 to 10 seconds (default 5). |
| Navigation | Logo (falls back to the Theme settings logo). Main menu and drawer links menu (Shopify menus). Sticky on or off. Search, help (with link) and account icons on or off. Text inside the search box in the phone and tablet menu. The account setting also adds a My account link at the end of the drawer's extra links, and both show only while customer accounts are turned on in Settings, Customer accounts. Price from which cards show a monthly price (default £250). Trustpilot line: on or off, score word, rating, review count. |
| Navigation, Quiz button block (one) | The Find my mattress button in the bar and the drawer card: title, small line, link. Remove the block to hide it. |
| Hero | Heading, tilted highlight ("2 free pillows"), text (bold allowed), button text and link. Award badges next to the button on or off, up to 3 from the store's Award entries (empty shows the three 2026 awards), and their link. Photo (else the built-in gift photo). Gift seal on or off, its text and amount. Tension card: heading, text, shorter text for phones, which mattress starts selected, button text before the mattress name ("Shop the"), quiz link text and link. Up to 5 Mattress blocks (product, line after the feel). Sale version: on or off, first and last day, small line, heading, offer and the words beside it, free gift line, button text, end date line, text in the firmness picker, 10 years seal on or off, photo. Winter Sale version: on or off, first and last day (empty last day keeps it on), small line, heading, offer and the words beside it, text, button text, text in the firmness picker, seal on or off with its figure and text, photo. Trust line: Trustpilot on or off with score word, rating and link, up to 4 Promise blocks. |
| Awards and promises | Heading and text. Big tile: photo (with focal point), partner logo, big number and the word after it, title, text, link text and link. Up to 4 tiles as blocks: Promise (big number, word after it, title, text, link text, link) and one Award badges block (up to 4 badges picked from the store's Award entries, title, link text, link). Promise colours follow their order (orange, lavender, purple); the badges tile is always lavender. |
| What's inside | Heading and text, cutaway photo (else the built-in one) and its label. Part blocks: name, label, text, and the pin's place on the photo (across and down, in %). Fact blocks: bold text and text. |
| Reviews | Heading and text. Trustpilot line: on or off, score word, rating, review count, link. Up to 8 Review blocks: big quote, review, name and the line under the name. Card colours follow their order (orange, white, purple, peach). |
| Complete the bed | Heading and text. Up to 6 Category blocks: name, text, products (for the "from" price), photo, badge and whether it's orange, link text and link. |
| Sleep, researched | Small line, heading and which part of it is orange, text, source line, heading over the size guides. Up to 6 Bar blocks (finding, percentage), 4 Stat blocks (big number, text, link text, link) and 5 Size guide blocks (bed size, icon, width, length, link). The first bar and the first stat are orange. |
| Sleep guides | Heading, text, which blog, button text. Up to 5 Guide blocks (blog post, shorter title, topic, photo). |
| Shop the range | Heading and text. Button text, monthly price on or off, heading over the other mattresses, compare link text and URL. Auto-advance through the tabs on or off, and seconds per tab (3 to 10). Up to 6 Sleeper blocks, one per tab: tab name, mattress (product picker), photo (else the product's main image), award line, three reasons, tile tag. Name, price, monthly price and firmness come from the product. |
| Finance page | All copy, the button, lenders (name, text, link) and questions as blocks, credit warning, legal text. |
| Footer | Statement and which part of it is peach. Newsletter: on or off, heading, text, button, message after signing up, Klaviyo list ID and public API key. Logo (else the Theme settings logo in white), payment names, social links on or off (the links are Theme settings, Social media), award badges on or off and which, delivery line. SEO heading and introduction. Name after the copyright year, legal menu, email, small print. Up to 4 Link column blocks (heading, menu) and 4 SEO text blocks (heading, text with links). |
| Navigation, Mega menu block (up to 8, shared with the quiz block) | Which menu item it belongs to (by title; the editor sidebar lists the block by it). Start open in the phone menu (drawer only; the first ticked wins). Intro line. Up to 5 products (else the item's collection). Shop all link text. One highlighted side link. Up to 3 quick links, each with an icon. Promo tile: image, heading, text, button. |

### Section notes

**Top links.** Rebuilt from the old grey top bar on the user's request (22 Dec). It isn't in the canvas, so the styling follows DESIGN.md:
- Lav-tint background, so it differs from the purple-deep topbar above and the white nav below.
- 36px tall. Links are purple, 13/18px at weight 700, with a 2px underline on hover (and on the current page) and the 1px lift.
- Each link fills the row's height. The focus ring sits inside the link (offset -3px), so the nav below doesn't cover it.
- Desktop only, from 1024px, where the nav shows its links; under that the drawer has the menu. Gaps are 8px between links up to 1279px and 16px from 1280px, so all eight links fit at 1024.
- No setting for colours or size. The two menus are the only settings.

**Announcement bar.** Built from DESIGN.md 7 and the canvas topbar:
- Purple-deep, 40px tall.
- Text 13/18px at weight 700, rising to 14/20px from 700px.
- The message area is up to 560px wide, between two 36px arrows.

Behaviour:
- One message shows at a time. All messages share a grid cell, so the bar never jumps in height.
- Rotation pauses on hover, on keyboard focus, when the bar is off screen and in a background tab.
- It stops for good once the shopper uses the arrows. It never runs with reduced motion.
- In the theme editor, selecting a message block shows that message and holds it.
- With one message the arrows are hidden. With no messages the bar doesn't render.
- A message with a first and last day shows only between them, UK time, and only once every product picked in it has a compare-at price. A small script in the section decides before anything paints, because a cached page could be out of date. Preview any page with `?rf_today=2026-12-25`.

Two deliberate readings of DESIGN.md:
- **Live region.** DESIGN.md 12 asks for `aria-live="polite"` on the rotating message. The live region is `off` while the bar rotates on its own and switches to `polite` once the shopper uses the arrows. Otherwise screen readers would be interrupted every 5 seconds, which the WAI carousel pattern advises against.
- **Arrow size.** DESIGN.md 6 asks for 44px touch targets, but the bar is 40px tall. The arrows look like the canvas's 36px circles, but their hit area is 44px wide and 40px tall.

**Nav.** Built from DESIGN.md 7 and the canvas "Menus" page (`Menu.dc.html`, `menu.css`, `rf.css`).

Where the content comes from:
- Nav links: the Shopify menu chosen in the section. Only two levels are used.
- An item opens a mega menu when it links to a collection, has links nested under it, or has a Mega menu block. Anything else is a plain link (Topper).
- Side links in the mega menu: the item's nested links.
- Product cards: the Mega menu block's product list, else the first five products of the item's collection. Five cards fill the row. The promo tile is one column, like a card (user's request, 22 Dec): with a promo the row has one column per card plus one, at least four, so three cards and a promo split it four ways.
- "Shop all" link: the item's own link.
- Card name: `custom.short_name`, else the title without "REM-Fit®". Firmness gauge: `custom.firmness`, hidden when empty. Its label comes from the number, with the same bands as the collection range section (under 4 Soft, under 7 Medium, under 9 Medium-firm, else Firm); no label metafield (decided 5 Dec). Price: lowest variant, with "from" when prices vary.
- Monthly price: the product card bands (3 months up to £50, 6 up to £250, 9 up to £450, else 12), rounded to the pound. Shown from £250 by default, so pillows and bedding have none (see open item 2).

Behaviour:
- Mega menus open on click (decided 4 Dec), one at a time. They close on a second click, Escape (focus goes back to the button), the scrim, a click outside, tabbing out of the nav, or crossing the desktop breakpoint.
- Each panel sits in the DOM right after its button, so keyboard users tab straight into it.
- The drawer sits right after the burger for the same reason. It slides in from the left and back out (decided 6 Dec). Its categories are an accordion, one open at a time. CSS animates each panel's grid row (0fr to 1fr), so no fixed heights, and rf-nav.js only flips aria-expanded. A category starts open when its Mega menu block has "Start open in the phone menu" ticked; the header group ticks Mattresses, as on the canvas.
- Page scroll is locked while anything is open. The panel can scroll inside itself on short screens.
- The drawer fills the screen from the bar down (decided 6 Dec), not just its content's height. It follows resizes and the phone's browser toolbar (`dvh`), and the lavender links and Trustpilot block stretches to the bottom when the categories are closed.
- Sticky is a section setting (decided 4 Dec), on by default. Only the nav sticks; the topbar scrolls away.
- Search is an icon that goes to the search page from 700px up. Under 700px the bar has no search icon: the logo is centred between the burger and the basket (a 1fr, auto, 1fr grid, so it stays centred whatever sits either side). The drawer has a search box at the top at every width it is used, a plain form to the search page that also matches part words (Laurie, 23 Dec, replacing icon only on phones). The search results page design still comes later (decided 4 Dec).
- Basket opens Rebuy Smart Cart when it has loaded, otherwise goes to `/cart`. The count updates on Rebuy's `rebuy:cart.change` event.
- Theme editor: selecting a Mega menu block opens that panel (or its drawer category on smaller screens).
- Theme editor only: a strip above the bar says why a block isn't showing (Mega menu item not in the menu, a second block for the same item, no item set, or a Quiz button without a title or link). Selecting that block highlights its line.

Deliberate readings of DESIGN.md and the canvas:
- **Desktop links from 1024px, not 1100px (decided 5 Dec), and the quiz button as an orange icon from 1024 to 1279px.** The full canvas bar (six links, the quiz button, four icons) needs a 1391px window once the 17px Windows scrollbar is counted. Laptops at 1024 to 1279px (1280-wide screens at 125% scaling, small Surface laptops, windows that aren't full screen) and iPads held sideways should get the links. Without the full quiz button the bar fits from 1024 with 28px to spare. So from 1024 to 1279px the quiz shows as a 44px orange icon in the account icon's place (same width), with its title and small line in a label on hover and keyboard focus. The full button and the account icon return at 1280. Without a Quiz button block the account icon stays. Tiers, measured with the scrollbar:
  - 1024 to 1279px: links, orange quiz icon, search, basket (account icon hidden while there's a quiz block). Tighter link padding (6px). Mega menus have a 220px side column and four card columns. Cards come first and the promo takes one column, so with four cards and a promo the fourth card hides.
  - 1280 to 1399px: the full quiz button and the account icon come back (27px to spare at 1280). Five card columns, 220px side column.
  - 1400px+: canvas spacing, help icon, 312px side column (9px to spare at 1400).
  - The old 1280 breakpoint overflowed by 6px on 1280px Windows laptops. Fixed by the tighter spacing.
  - The bar is 72px tall from 700px and 80px from 1100px, as in DESIGN.md.
- **Open nav item is purple with white text**, as on the canvas `menu.css`. DESIGN.md 7 says "hovered or open link gets lav-tint". Hover is lav-tint.
- **Account icon follows the store's customer accounts setting** (decided 6 Dec). It and the drawer's My account link show only while the section toggle is on and customer accounts are turned on. They're off today (open item 18).
- **Drawer shows products, not the nested links**, as on the canvas. Links like Kids mattress go in the drawer links menu if they're needed on phones. An item that has nested links but no products lists its nested links in the drawer instead.
- **Panel shadows are clipped above** so they don't cast a grey band onto the white bar.

**Hero.** First built on the 6 Dec prompt from the old `.ha` hero, rebuilt on 12 Dec from "C. Collage" and rebuilt again on 22 Dec from the stakeholder request on the canvas page "Hero (Stakeholder request)", board "Hero, stakeholder request (Christmas gift)" (`HeroGift.dc.html`). The 12 Dec version is on the canvas as "Hero, live version saved 22 Dec (backup)" and in git before this change.

Layout:
- Lav-tint, padding 24 / 32 / 36px top and 32 / 40 / 44px bottom (the canvas's, not the usual section padding).
- Top: H1 (44 / 60 / 72px), the highlight in a tilted purple pill with peach text (46 / 60 / 76px), text, button. Then the gift photo, full bleed on phones, 11 : 10 beside the copy from 1100px. A gold seal sits over the photo's top-right corner, sized from the photo's width. Under 700px, where the photo bleeds to the screen edge, the seal moves in so its right edge lines up with the content (user's request, 22 Dec).
- Tension card: white, radius 24 / 24 / 26. Phones: one row per mattress (number, name, price) and a full-width button with the quiz link under it. From 700px the mattresses sit side by side (one column each), the heading and text share a line, and the button, the mattress's line and the quiz link share a row.
- Award badges sit in the button's row, so they show on the first screen: 42px tall on phones (38px under 375px wide), 64px from 700px. They drop under the button when they don't fit. No white plate, since they are on lav-tint and not on the photo. A badge file slightly wider than square (the Good Housekeeping winner roundel, which has clear space around it) is cropped square and scaled up to match the others. With none picked, the three 2026 awards load by handle, as in `rf-awards` (Laurie's request, 23 Dec).
- Sale version (Laurie's artboard "Boxing Day Sale", 23 Dec): replaces the gift copy and photo from the first to the last day, UK time, and only while every mattress in the picker has a compare-at price behind its "from" price, so the offer never shows before the prices change. Both versions are in the page and a one-line script picks one before anything paints, because a cached page could hold the wrong one. Preview: `/?rf_today=2026-12-25`. It breaks DESIGN.md on purpose, as on the artboard Laurie asked for: capitals and wide letter spacing on the small line and seal, and a red offer block (`--rf-sale`). Use these nowhere else, except the red on the product page's sale tag (Laurie, 25 Dec).
- Winter Sale version (Laurie's pick, artboard "A. Snowy night", 28 Dec): works like the sale version, from 31 December with no last day. Preview: `/?rf_today=2026-12-31`. A full-width purple band with snow holds the copy and photo, a snow drift ends it, and the tension card overlaps the drift. It keeps the red offer block on purpose, and the snow is decoration made for this sale only. When the sale prices come off, the hero goes back to the gift version, which offers free pillows, so change that content before the sale ends.
- Trust line: Trustpilot, promises. Two columns on phones, one centred wrapping row from 700px.

Where the content comes from:
- Mattresses: Mattress blocks, softest to firmest. Number from `custom.firmness`, name from `custom.short_name` without " Hybrid", lowest price with "from" when sizes differ. Mattresses without a firmness are left out, and the editor lists them.
- The line next to the button is the feel from the number (same bands as before) plus the block's "Line after the feel".
- Photo: the section's photo, else `assets/rf-hero-gift.jpg`. The seal is placed for the gift photo; turn it off for a photo that has something in that corner.

Behaviour:
- Tapping a mattress marks it and points the button ("Shop the …") and its line at it. Every option carries its link, button text and line. Without JavaScript the starting mattress's button still works.
- Theme editor: selecting a Mattress block selects it.
- No auto-advance, photo slider, quiz card or background animation: the new board has none.

Deliberate readings of DESIGN.md and the canvas:
- **Lav-tint hero**, not DESIGN.md's purple, as on the stakeholder board. Its neighbours (white nav, white awards) still differ.
- **Trustpilot says "Great, 4.2 out of 5"**, as on the board (Trustpilot's word for 4.2), with no review count. The score word is a setting.
- **Option borders** (2px lav-line, lav-300 on hover) are kept from the board, though DESIGN.md 5 separates cards by colour.

**Awards and promises.** Built from DESIGN.md 7 ("Bento tile", "Award plate") and the canvas board "Awards and promises, Bento" (`ProofBento.dc.html`, `proof.css`; the Homepage board uses the same markup), on the 10 Dec prompt. Structure and styling follow the hero.

Layout:
- White, after the purple hero. Section header from `rf-base.css` (`rf-head`, `rf-h2`, `rf-lead`) at the feature H2 size (38 / 52 / 68px), with the canvas's 28 / 36 / 44px gap to the tiles.
- The big tile (photo, scrim, partner logo plate, 100 nights) comes first: full width and 420 / 440px tall on phones and tablets, the left half from 1100px.
- The other tiles sit two to a row. On phones the badges tile and an unpaired last promise take the full row, so the canvas's three promises and badges come out as orange and lavender side by side, then purple, then badges. From 700px a tile left alone in its row (an odd number of tiles) takes the full row. From 1100px they fill the right half in rows of at least 300px. Checked: 657 x 614px big tile and 322 x 300px tiles at 1440, as on the canvas.
- Each whole tile is a link (as on the canvas) when it has one, and lifts 3px on hover; the photo zooms slowly and the badges pop. Without a link it's a plain tile with no arrow and no lift.

Where the content comes from:
- Award badges: the store's Award entries (the same ones as the hero and the product page strip), up to 4. With none picked it loads the Good Housekeeping Sleep Awards winner, GHI Approved and Expert Reviews 2026 badges by handle, as the footer does. Alt text is the award's title and awarding body. In a row on phones and tablets; from 1100px four go two by two and three stay in a row.
- Photo and partner logo: Files. The photo's alt text comes from Files, else it's empty (it sits inside the link, whose text says what it is). With no focal point set, the crop is the canvas's 50% 25%, which keeps the couple's heads in on tablets.

Deliberate readings of DESIGN.md and the canvas:
- **H2 is 38px on phones** (DESIGN.md "Section H2, feature (reviews, awards)"). The canvas has 36.
- **Rows grow with longer text** instead of the canvas's fixed 300px rows clipping it. With the canvas copy they are exactly 300px.
- **Partner logo is empty in the template.** The store only has the stacked BHF logo (`British_Heart_Foundation.png`), which is unreadable at 26 to 34px tall. The canvas uses the wide logo (open item 22).
- **Delivery and finance links** go to the Delivery section of the terms page (`/pages/terms-and-conditons#delivery`) and to the finance page (`/pages/finance`) (22 Dec, Laurie's request).
- **Words as the big number** ("Free", more than three characters) are smaller, 36 / 60 / 52px in a row as tall as the numbers', so they fit beside the word after them. The unit drops to its own line where it doesn't fit (under 390px, and from 1100px to under 1280px).

**Shop the range.** Built from DESIGN.md 7 ("Tabs", "Spotlight card", "Firmness slider") and the canvas board "Shop the range, By sleeper" (`RangeSleeper.dc.html`, `sleeper.css`), on the 10 Dec prompt. The rest of the range follows "Rest of the range, D. Photo tiles" (the one on the Homepage board, 11 Dec prompt). Structure and styling follow the hero.

Layout:
- Purple, after the white awards. Section header from `rf-base.css` at the default H2 size (36 / 52 / 64px).
- Tabs scroll sideways on phones (the picked one slides to the middle) and wrap from 700px. The spotlight card is image then body on phones, half and half from 700px, and `7fr 5fr` with a 620px minimum from 1100px. The rest of the range is photo tiles under a heading and a "Compare all five" link: two columns under 1100px (4:5 on phones, 4:3 from 700px), one row of 360px tiles from 1100px with a round arrow. Each tile shows the firmness pill, the block's tag, the short name and the "from" price over a bottom scrim, using the same photo as the spotlight. The picked mattress's tile is hidden.
- **One height for every tab (user's request).** The canvas card changes height with each mattress, so the layout below it jumped. All panels now sit in the same grid cell (hidden ones with `visibility: hidden`), so the card is always as tall as the tallest panel. Inside each panel, everything down to the tension slider stays at the top and the price and button sit at the bottom (`margin-top: auto`). It's CSS only, so it holds when the window is resized or the copy changes. Checked: 895px on phones, 581px at 768 and 620px at 1440 on every tab (11 Dec, after the pick line was removed), with the price row in the same place each time.
- Picking a card shows that mattress, moves focus to its tab (the card disappears) and scrolls back up to the tabs if they're above the screen. Tabs follow the ARIA tabs pattern: arrow keys, Home and End.
- The photo fades in and the tension knob slides from the last mattress's spot when the tab changes. Auto-advance (6 seconds) pauses on hover and off screen, stops on any interaction and is off with reduced motion.

Where the content comes from:
- Name (`custom.short_name`), price, monthly price and firmness (`custom.firmness`, with the same bands as the hero) come from the product, and the button links to it. Monthly price uses the product card bands (open item 2), with "0% APR" as on the canvas.
- Award logos: the product's own `custom.awards` entries (the ones its product page shows), up to 2, on a white plate at the top right of the photo and smaller on the tiles. Nothing shows for a product without any. Under 360px wide the tiles show one.
- Photo: the block's photo, else the product's main image. The 3000 Supreme, 4000 Ortho Elite and 5000 Lux Elite photos are the canvas's lifestyle shots from the store's files, and Natural Lux and Pocket 1000 use clean lifestyle shots since 23 Dec, because their main images have logos and a tension label drawn on them that the crop cut off. Card thumbnails are the products' main images (Christmas ones at the moment).
- Tab names, reasons, award lines and card text are the canvas's copy.

Deliberate readings of DESIGN.md and the canvas:
- **Natural Lux shows 7/10**, its `custom.firmness` value. The canvas has 7.5 (open item 26).
- **Best value has no photo of its own.** The canvas photo (Pocket 1000 with the Good Housekeeping badges) isn't in the product's media any more, so it falls back to the main image, the Christmas one (open item 25).
- **"from" prices only when variants differ in price**, like the hero.

**What's inside.** Built from DESIGN.md 7 ("Hotspot pin", "Dot pager", "Fact strip") and the canvas board "What's inside, Cutaway" (`InsidePhoto.dc.html`, `inside.css`; the Homepage board has the same markup and data), on the 11 Dec prompt. Structure and styling follow the hero and shop the range.

Layout:
- White, after the purple shop the range. Section header from `rf-base.css` (36 / 52 / 64px).
- Phones and tablets: photo, then the part card, then the fact strip (one column on phones, three from 700px). Desktop: photo 8fr, side 4fr.
- **Pins stay on their part at every width.** The photo's frame always has the photo's own shape (`--rf-inside-ar`, from the image), and pins are placed in % of it. On desktop the photo box is a sixth shorter than the photo and the photo covers it, cropping a little off each side (as the canvas does at 1440); the outer pin (15% across) stays at least 31px inside at 1100. Swapping the photo means moving the pins in each Part block.
- **Part list from 1440px only.** The list plus the card is taller than the photo below 1440, which left grey bands above and below it at 1100 (106px each). Below 1440 the pins and arrows do the job, as on tablet, and the card stretches to the photo's height. At 1440 the list shows, as on the canvas.
- **One card height.** Every part's text sits in the same grid cell, so the card keeps the longest part's height and the arrows don't move (242px on phones, 235px at 768, 263px at 1440).
- A pin, a part in the list or the arrows (which wrap round) pick a part; its pin turns orange with a ring, the dots follow and the card text changes (announced politely to screen readers). Picking a Part block in the editor shows it. No auto-advance; the canvas has none.

Where the content comes from:
- **Photo:** the canvas cutaway is a retouched crop of the 3000 Supreme's `3000SupremePocketSpringscopy` product image (the "3000 Pocket Springs" callout painted out). It comes from Files only, picked in the section; until one is picked the frame shows a grey placeholder at the canvas photo's shape (1070 x 570), so the pins still sit where they will (open item 28).
- Copy, pin places and facts are the canvas's, in the template and the editor preset.

**Reviews.** Built from DESIGN.md 7 ("Review deck", "Trustpilot line") and the canvas board "Reviews, Card deck" (`ReviewsDeck.dc.html`, `reviews.css`; the Homepage board has the same markup and reviews), on the 11 Dec prompt. Structure and styling follow what's inside.

Layout:
- Lavender, after the white what's inside and before the purple complete the bed. Feature H2 size (38 / 52 / 68px). Padding 56 / 80 / 120px, the one section with 120 on desktop (DESIGN.md 4).
- Phones and tablets: heading, text, Trustpilot line and the arrows with "1 of 4", then the deck. Desktop: copy 5fr, deck 7fr, gap 72px, centred.
- **One deck height.** Every card sits in the same grid cell, so the deck keeps the tallest card's height and nothing below moves when the card changes (387px on phones, 380 at 768, 460 at 1440 with the canvas reviews). The name sits at the bottom of each card.
- The front card is straight; the next two peek out behind it, rotated (3 and -3.5deg on phones, 4 and -5 from 700px); the rest wait hidden at the back. The arrows bring the next or previous card to the front (.6s) and wrap round. Only the front card's text is visible, so the deck's polite live region reads the new review. On touch screens a sideways swipe on the deck does the same (left for the next card, more than 40px and more sideways than down); up and down still scroll the page. No auto-advance; the canvas has none.
- Card colours follow the block order: orange, white, purple, peach-soft, then round again.
- Theme editor: picking a Review block brings its card to the front.

Deliberate readings of DESIGN.md and the canvas:
- **Body text on the cards uses each surface's body colour** (ink-strong on orange, ink-2 on white and peach, lav-text on purple) instead of the canvas's 85% opacity.
- **Trustpilot line** is the hero's ("Excellent" then "4.2 out of 5 from 2,914+ Trustpilot reviews", linking to Trustpilot). The canvas says "Excellent, 4.2 out of 5 from 2,745+ reviews".
- **The big quote and the review both sit in the `blockquote`**, and the name is the `figcaption`, so screen readers hear it as one quoted review.

**Sleep guides.** White, after the lav-tint research section and before the purple-deep footer. The first Guide block is the large photo card with the post's excerpt; the rest are lav-tint rows with a square photo, stacked on phones, two by two from 700px, beside the large card from 1100px. Without Guide blocks the blog's five newest posts show. Blog covers have the title drawn on them, so the picked posts use lifestyle photos. Links and text are all in the page without JavaScript.

**Sleep, researched.** Built from DESIGN.md 7 ("Research bars", "Stat tiles") and the canvas board "Sleep, researched, Findings" (`SleepBars.dc.html`, `sleep.css`; the Homepage board has the same markup), on the 19 Dec prompt. Structure and styling follow the reviews and complete the bed.

Layout:
- Lavender, between the purple complete the bed and the purple-deep footer. Research H2 size (40 / 56 / 72px).
- Phones and tablets: copy, size guides, bars, then the tiles. Desktop: copy 5fr, bars 7fr, gap 64px, tiles across the full width 32px below.
- Tiles sit two to a row on phones (a last one alone spans its row) and all in one row from 700px.
- Size guide icons are the user's artwork (19 Dec), 32px tall, picked per block: single, double or king. The white background and rounded frame were taken out of the files and the view cropped to the bed, because at pill size the framed bed was about 15px tall. The bed itself is unchanged.

Behaviour:
- The heading's orange number counts up from 0 (3.2s, slowing down towards the end) and the bars grow (1.1s), each once per page load, when first seen (user's request, 19 Dec). The canvas plays the bars on load, which nobody would see this far down the page. Both rest in their final state, so without JavaScript or with reduced motion they simply show.
- The running count is drawn over the real number, which stays in place, so the heading never re-wraps and screen readers read the real number. It only counts when the orange part of the heading is a plain number.

Where the content comes from:
- The copy and figures are the canvas's. Checked on 19 Dec against `/pages/uk-sleep-statistics`, `/pages/uk-sleeper-preferences` and `/pages/back-pain-mattress-data`, and they match. Those pages say "next update: January 2027", so update the blocks then.
- Tiles link to the statistics and back pain pages. Size guides link to the single, double and king blog posts.

Deliberate readings of DESIGN.md and the canvas:
- **Highlighted number is `--rf-orange-text`**, not the canvas's `--rf-orange`, as in `rf-base.css`.
- **Orange tile text is all ink**, as on the hero quiz card. The canvas's purple link (4.1:1) fails at 13px.

**Footer.** Built from DESIGN.md 7 ("Footer") and the canvas board "Homepage, research and footer" (`MainFooter.dc.html`, `footer.css`), on the 19 Dec prompt. Its root carries `rf`, so it can go into `theme.liquid` as it is.

Layout:
- Purple-deep. Statement band in purple with the newsletter, then logo, payment, social and awards beside the link columns (3fr 9fr on desktop), the SEO text, then legal.
- Link columns: an accordion on phones, one open at a time. From 700px the headings are plain text and every list shows, two columns, then four from 1100px.
- SEO text is cut to 110 to 150px with a fade until "Read more". Tabbing to a link inside it opens it.

Where the content comes from:
- Links: Shopify menus, one per Link column block, and one for legal. A column without a menu is hidden, and the editor says which.
- Social links: Theme settings, Social media, the same ones as the old footer.
- Award badges: the store's Award entries. With none picked it loads Good Housekeeping (`ghi-approved-2026`) and Expert Reviews (`expert-reviews-best-mattress-2026`) by handle.
- SEO text: the canvas's copy with the old homepage section's product links put back in. "Elite range" has no link because that collection is empty (open item 15).
- Newsletter: the footer's own form, so it keeps the design. Since 23 Dec `rf-footer.js` sends the email straight to the Klaviyo list in the section settings (Klaviyo's client subscriptions API, public key `Tk5uDL`, list `VWv26x`, the list the old "Get Exclusive Discounts" form `SWwMvG` used), with marketing consent and source "Footer", the way Klaviyo's own forms do. The API revision is fixed at `2026-07-15` in `rf-footer.js`; Klaviyo retires a revision two years after it comes out, so move it on before July 2028. Without the list ID, or if the script doesn't run, the form posts to Shopify (customer, tag `newsletter`) as before. Klaviyo's Cloudflare blocks automated browsers, so the success path can only be tested in a real browser.

Deliberate readings of the canvas:
- **The SEO introduction runs across the full width**, so the four topics sit in one row of four instead of wrapping to a fifth cell.
- **Five links the canvas left out are back**, on the user's prompt: Good Housekeeping approved in Shop, Compare other brands (the old Compare Hub) in Mattress sizes, Sleep guides (the old Sleep Hub) and My account in Help, Spin and win beside the other discounts. Sleep health hub moved from REM-Fit to Help so the two sleep hubs sit together and the columns stay even.
- **My account links straight to `/account/login`**, like the old footer. The page works although the account icon is hidden (open item 18). No Orders link, because that is the same page.
- **Payment logos instead of text chips**, on the user's prompt. They are Shopify's own set (`payment_type_svg_tag`), picked by the names in the "Pay with" setting. A name without a logo shows as a text chip.
- **Three discount links instead of one.** The canvas has "Key worker, senior and student discounts", but they are three pages.
- **The email field is 16px**, not 15, so iPhones don't zoom in when it's tapped. Links and buttons on phones are 44px tall.

### Footer menus

Create in Content, Menus. The name sets the handle the footer uses, so type it exactly.

| Menu name | Items (link) |
|---|---|
| Redesign footer shop | Hybrid mattresses (`/collections/rem-fit-hybrid-mattresses`), Pillows (`/collections/rem-fit-pillows`), Bed frames and divans (`/collections/bed-frames`), Halo mattress topper (`/products/rem-fit-halo-topper`), Protectors (`/collections/rem-fit-mattress-protectors`), Luxury bamboo bedding (`/products/rem-fit-luxury-bamboo-bedding-set`), Kids mattress (`/products/rem-fit-remy-kidz-mattress`), Good Housekeeping approved (`/collections/good-housekeeping-approved-collection`), Help me choose (`/pages/mattress-finder`) |
| Redesign footer sizes | Single (`/collections/single-mattress`), Small double (`/collections/small-double-mattress`), Double (`/collections/double-mattress`), King size (`/collections/king-size-mattress`), Super king (`/collections/super-king-mattress`), Compare mattresses (`/pages/mattress-comparison-page`), Compare other brands (`/pages/compare-mattresses`) |
| Redesign footer help | Support and FAQ (`/pages/faq`), Contact us (`/pages/contact`), Delivery and returns (`/pages/terms-and-conditons#delivery`), Sleep trial (`/pages/100-night-sleep-trial`), Register my cover (`/pages/register-your-cover`), Sleep health hub (`/pages/sleep-health-hub`), Sleep guides (`/pages/sleep-guides`), My account (`/account/login`) |
| Redesign footer about | About us (`/pages/about-us-1`), Reviews (`/pages/trustpilot-reviews`), Awards (`/pages/rem-fit-awards-page`), Blog (`/blogs/all`), Refer a friend (`https://rem-fit-uk.refr.cc/join/default`), Key worker discount (`/pages/key-worker`), Senior discount (`/pages/senior-discount`), Student discount (`/pages/student-youth-discounts`), Spin and win (`/pages/spin-and-win`) |
| Redesign footer legal | Terms and conditions (`/pages/terms-and-conditons`, spelled like that), Privacy policy (`/pages/privacy-policy`), Refund policy (`/pages/terms-and-conditons#trial`), Finance (`/pages/finance`) |

### Nav data setup

**Menus** (Online Store, Navigation, Add menu). The menu name sets the handle the section uses, so use these names exactly.

1. **Redesign main menu** (`redesign-main-menu`)

| Item | Links to | Nested under it |
|---|---|---|
| Mattresses | Collection: Hybrid Mattresses | All hybrid mattresses (Hybrid Mattresses); Good Housekeeping approved (Good Housekeeping Approved Collection); Kids mattress (product: Remy Kidz Eco Mattress). Optional: Elite range, Black Friday deals |
| Divan beds | Collection: Divan Beds | Chesterfield headboard, Cube headboard, Modern headboard (the three divan products) |
| Bed frames | Collection: Bed frames (`bed-frames-1`, the 3 frames only) | none |
| Pillows | Collection: Pillows | none |
| Bedding | Collection: Mattress Protectors | none |
| Topper | Product: REM-Fit Halo Memory Foam Topper | none |

2. **Redesign drawer links** (`redesign-drawer-links`): Compare mattresses, Reviews, 100-night sleep trial, Old mattress removal (the delivery section of the terms page, added 23 Dec), Support and FAQ, Register my guarantee. Not My account: the nav adds it after these links itself (decided 6 Dec), so it follows the store's customer accounts setting.

**Product metafields** (Settings, Custom data, Products, Add definition):

| Name | Namespace and key | Type | Validation | Used for |
|---|---|---|---|---|
| Short name | `custom.short_name` | Single line text | none | Card and drawer name, for example "Pocket 1000 Hybrid" |
| Firmness | `custom.firmness` | Decimal | min 1, max 10, 1 decimal place | Gauge and "7/10" |

Canvas values: 3000 Supreme 6 Medium, Pocket 1000 7 Medium-firm, 5000 Lux Elite 7.5 Medium-firm, Natural Lux 7.5 Medium-firm, 4000 Ortho Elite 9 Firm (the old mega menu shows the same numbers).

### Conventions

- Each section uses its own class prefix, so styles never collide (DESIGN.md 7).
- No carousel library (decided 4 Dec). Rails use native scroll-snap (`.rf-rail`). Rotating, tabbed or stacked content uses small custom elements like `<rf-announcement-bar>`. Revisit (Embla) only if a prompt needs looping, mouse drag or synced galleries.
- Section group and template JSON (`rf-header-group.json`, `index.redesign.json`) round-trips through Shopify's GitHub sync, and the theme editor's state wins. Add sections and their content through the theme editor (each section's preset seeds real defaults). Treat local edits to these JSON files as likely to be overwritten.
- Header and footer sections go into `rf-header-group` and `rf-footer-group`. Homepage sections go into `index.redesign.json`.
- Prices, images and product names come from Shopify, never from the canvas (see open items).
- No header or paragraph comments in redesign Liquid sections and snippets (decided 10 Dec). This file and the schema carry the explanations; code keeps one-line comments only where something would break otherwise.

## Open items and decisions needed

| # | Item | Owner | Status |
|---|---|---|---|
| 1 | **Prices.** Live prices differ from the canvas (Pocket 1000 is from £314.99 live, £349.99 on the canvas). Sections must take prices from Shopify. | Us | Rule noted |
| 2 | **Monthly finance terms.** The product page splits price over 3, 6, 9 or 12 months by price band (under £50, £50 to £250, £250 to £450, £450+, rounded to the pound). The canvas shows pillows and protectors "over 3 months", but the product-page rule gives 6. Which is right? The nav uses the product-page bands and only shows a monthly price from £250 (a setting), so pillows and bedding show none for now. | Laurie | Open |
| 3 | **Trustpilot count.** DESIGN.md says "4.2 out of 5 from 2,914+ reviews, check the live count". Get the real numbers before launch. | Laurie | Open |
| 4 | **Firmness (tension) data.** Decided 4 Dec: product metafields `custom.firmness`, plus `custom.short_name` for card names. See "Nav data setup". The hero and shop-by-sleeper will read the same fields. | Giorgi | Done 5 Dec: definitions created, five hybrids filled (Natural Lux is 7, not the canvas's 7.5). Other products use the title fallback |
| 5 | **Search.** Decided 4 Dec: the nav has the icon only, linking to the search page. Changed 23 Dec for phones: a search box in the menu instead of the icon. The search experience gets designed later. | Giorgi | Later |
| 6 | **Quiz link.** The menu, the homepage and the product template buttons go to the new Mattress Finder (`/pages/mattress-finder`), which is live. The links typed into page content in Shopify admin were changed too. | Laurie | Done |
| 7 | **GTM tag uses jQuery.** An old Magento-era Google Ads remarketing tag in GTM-NFT2J24 (it checks `body.catalog-product-view`) calls `jQuery`. It already fails on live because GTM runs before jQuery loads. Not a regression, but whoever owns GTM should rewrite or remove it. | GTM owner | Open |
| 8 | **Klarna `remove:` filter no longer works.** Klarna's script URL has changed, so the filter on `content_for_header` strips nothing. `theme check` flags it as an error. Kept in both layouts for now. | Us | Later |
| 9 | **Fonts.** Nunito loads from Google Fonts, as DESIGN.md says. Self-hosting it on the Shopify CDN would be faster (`theme check` warns about remote assets). | Us | Later |
| 10 | **Old top bar links.** Today's desktop-only top bar (`top-info-bar`) shows two link menus, `top-bar-menu` and `top-bar-menu-right-2`. The new design has no place for them. Decide whether they move to the nav or the footer, or are dropped. | Laurie | Done 22 Dec: kept, as the `rf-top-links` row above the nav (user's call) |
| 11 | **Announcement bar content.** It is seeded with the canvas's four evergreen messages, which match the facts in today's live bar. None has a link yet. Seasonal lines (Black Friday and similar) are added as message blocks in the editor. | Laurie | Add links if wanted |
| 12 | **Quiz discount.** Decided 4 Dec: 10%, matching the old mega menu. DESIGN.md 6 updated. | Us | Done |
| 13 | **Mega menu offers.** The blocks are seeded with the canvas copy: Save £200 on a divan, Save £150 on a bed frame (both with a mattress), Buy 2 protectors save 10% (15% on 3, 20% on 4), pillows save up to 20%. The old theme carries the same offers. Confirm they're still running. | Laurie | Open |
| 14 | **"7 questions".** The quiz button says "7 questions, 10% off" (from the canvas). Check the quiz it links to really has 7 questions. | Laurie | Open |
| 15 | **Elite range link.** The canvas lists "Elite range" under Mattresses. A collection `elite-hybrid-mattresses` exists but shows no products on the storefront. Fill and publish it, or leave the link out. | Laurie | Open |
| 16 | **Nav departures from DESIGN.md.** Desktop links start at 1024px, not 1100px, with the quiz as an orange icon in place of the account icon from 1024 to 1279px, and the open item is purple as on the canvas (see "Nav" above). Approve or change. | Laurie | Open |
| 17 | **Sleep Pod and the emoji quiz link.** Today's `main-menu` also has Sleep Pod and "Help Choose My Mattress". The canvas has neither (the quiz button replaces the second). A seventh item won't fit on a 1024px laptop. Decide where Sleep Pod goes (footer, drawer links or a Mattresses side link). | Laurie | Open |
| 18 | **Customer accounts are off.** The store's sign-in links setting (Settings, Customer accounts) is off, so `shop.customer_accounts_enabled` is false. The current header already hides its account button for this reason, and the redesign nav hides the account icon and the drawer's My account link the same way. Turn it on if the redesign should show them. | Giorgi | Open |
| 19 | **Remove the dev-only editor link at go-live.** The "Dev only" link at the top of `layout/redesign.liquid` (development themes only). | Giorgi | Open |
| 20 | **Hero award badges.** Pick them in the theme editor (Hero, Award badges): Good Housekeeping Institute approved 2026, Good Housekeeping Sleep Awards 2026 winner, Expert Reviews best mattress 2026, as on the canvas. Section settings can't be pre-filled with Award entries from code. | Giorgi | Done 23 Dec: they load by handle when none are picked |
| 21 | **Hero photo alt text.** The hero photos may have no alt text in Files (`5000-DIVAN-COUPLE-HOLDING-MATTRESS-01B-web.jpg` has none), so screen readers skip them. Add one per photo in Content, Files, for example "Two people lifting a REM-Fit 4000 Ortho Elite mattress onto a grey divan base". | Giorgi | Dropped 22 Dec: the gift hero has one photo, with its own alt text |
| 22 | **BHF logo for the trial tile.** Upload the wide British Heart Foundation logo (heart and words side by side, as on the canvas) to Files and pick it in Awards and promises, Partner logo. The store only has the stacked one. | Giorgi | Open |
| 23 | **Awards and promises badges.** The three 2026 badges in the store's Award entries now show by default (22 Dec). Still optional: the T3 Platinum Award from the canvas, which needs a T3 Award entry and all four picked in the theme editor. | Giorgi | Open |
| 24 | **Awards and promises copy and links.** The copy is the canvas's. Confirm: "triple winner" at the Good Housekeeping Sleep Awards 2026, 15-year guarantee on every mattress, free two-person delivery to the room of choice with old mattress removal, 0% APR up to 12 months with Zopa (Laurie, 22 Dec: no 9.9% offer; Klarna, Clearpay and PayPal are the shorter options). The finance page is live since 22 Dec with Zopa's 0% offer and the Klarna, Clearpay and PayPal plans, each linked to its full terms. All four lenders have approved it, per Laurie. Change the figures only with the lender's approval. | Laurie | Open |
| 25 | **Shop the range, Best value photo.** Pick a photo in Shop the range, Best value block. The canvas uses the Pocket 1000 on a wooden frame with the Good Housekeeping badges, which isn't in the product's media any more, so it shows the product's main image (the Christmas one at the moment). | Giorgi | Open |
| 26 | **Shop the range copy.** The tab names, reasons, award lines and tile tags are the canvas's. Confirm the claims (three layers of Hampshire wool, English-steel springs, hand side-stitched edge, "best mattress of 2026" and "our lowest price" for the Pocket 1000, and the others). Natural Lux is 7/10 in its product fields but 7.5 on the canvas: check which is right. | Laurie | Open |
| 27 | **Photo alt text in Files.** `4000OrthoEliteLifestyle.jpg` says "tension badge, firm orthopaedic tension 9 out of 10" and `5000LuxEliteLifestyle.jpg` says "Good Housekeeping Approved 2026"; neither describes the photo. Shop the range reads them to screen readers. Fix them in Content, Files, for example "A couple laughing on a REM-Fit 4000 Ortho Elite". | Giorgi | Open |
| 28 | **What's inside photo.** Upload a sharper retouched cutaway (about 2000px wide, same crop as the canvas cutaway, 1070 x 570, no callout) to Files, pick it in What's inside, and check the pins still sit on their parts. Give it alt text in Files. | Giorgi | Open |
| 29 | **What's inside copy.** The parts, labels and facts are the canvas's. Confirm the claims: "every hybrid is built from the same five parts" (the Natural Lux uses wool instead of foam), the zoned comfort layer, "up to 5000" springs, CertiPUR foams throughout and 25cm deep across the whole range. | Laurie | Open |
| 30 | **Which reviews.** The four reviews are the canvas's, real Trustpilot reviews, but they name old products (Ortho 500, 400, 600 Lux Elite). Pick reviews of current mattresses if wanted, and check we may quote them with first names. Swap them in the theme editor (Reviews, Review blocks). | Laurie | Open |
| 31 | **"Over 100,000 people sleep on a REM-Fit".** The reviews text is the canvas's. Confirm the figure. | Laurie | Open |
| 32 | **Sleep, researched copy.** Confirm three lines. "72% of Brits aren't getting enough sleep" is under 7 hours a night on the statistics page. "£40bn yearly cost" is "up to £40 billion" in that page's summary. The source line says 105,165 respondents, but the pages work out each percentage from the people who answered that question (102,497 for back pain, for example). | Laurie | Open |
| 33 | **Footer menus.** All five exist and match the "Footer menus" tables, including the five links from item 35 and Sleep health hub under Help. | Giorgi | Done 19 Dec |
| 34 | **Newsletter to Klaviyo.** Since 23 Dec the footer sends emails straight to the Klaviyo list `VWv26x` (the old form's list), so no Shopify sync is needed. Sign up once in a real browser with a test address and check it arrives on that list. Giorgi gets Klaviyo access 24 Dec: check then. | Giorgi | Open, check 24 Dec |
| 35 | **Links the new footer dropped.** Good Housekeeping, Spin and Win, Compare Hub, Sleep Hub and My Account are back, in the "Footer menus" tables. | Giorgi | Decided 19 Dec |
| 36 | **"Compare all" went to the wrong page.** The hero and shop the range linked to `/pages/compare-mattresses`, which compares other brands (Emma vs Simba). Both now go to `/pages/mattress-comparison-page`, our five hybrids. | Giorgi | Done 19 Dec |
| 37 | **Canvas copy against live copy.** The old SEO text also promised free next-day delivery and a 200-night trial; the canvas drops that paragraph. Footer links and the rest of the redesign say 100 nights. Confirm. | Laurie | Open |
| 38 | **Old finance wording outside the theme and in unused templates.** The basket (Rebuy Smart Cart) still says "0% credit with PayPal, Klarna & Dividebuy"; change it in Rebuy to "0% credit with Zopa, Klarna, Clearpay & PayPal". The templates `product.info-prioritized`, `mattress-bundle`, `hukd-special` and `reworked` still say DivideBuy, but no live product uses them. Zopa's own product page widget links its T&Cs to an old DivideBuy address. | Laurie | Open |

## Switch-over checklist (after approval)

- [ ] Run `shopify theme list -s rem-fit-uk` and confirm which theme is live. Laurie's Claude sometimes publishes "(Claude)" copies, so diff the live theme against master before publishing anything.
- [x] Homepage: move the sections from `index.redesign.json` into `index.json`, on `theme.liquid` (plan since 21 Dec, see "Moving sections into theme.liquid"). Check each one for Booster CSS leaking in first. Hero 22 Dec, the other six 23 Dec, local until pushed.
- [ ] Retire `layout/redesign.liquid` and `templates/index.redesign.json` (and the dev-only editor link and the `noindex` branch in the layout) once the homepage is live and checked.
- [x] Header on every page: `rf-header-group` renders in `theme.liquid` in place of the old header and info bars, and `theme.liquid` loads Nunito, `redesign.tokens.css` and `rf-base.css`. Done 21 Dec, local until pushed.
- [x] Footer on every page: render `rf-footer-group` in `theme.liquid` in place of the old footer. Done 23 Dec, local until pushed.
- [x] The old `sections/footer.liquid` does more than show a footer. Moved: the `.saving_badge_tooltip` script and the phone bottom bar. Dropped: the Klaviyo form `SWwMvG` (the old newsletter signup). Done 23 Dec.
- [ ] Before pushing the footer: sign up once with a test address and check it reaches the Klaviyo list (open item 34).
- [x] Old sticky-header JS in `theme.liquid`: now runs only on the landing templates. Done 21 Dec.
- [x] Basket icon opens Rebuy Smart Cart, and the count updates after add to basket on a product page. Checked 21 Dec.
- [ ] Confirm the tracking list above still matches `theme.liquid`.
- [ ] Check every page type (home, product, collection, cart, page, blog, search, account) at 390, 768 and 1440px.

## Log

- **2 Dec 2026.** Decided on the separate layout and building in Booster. Added the layout, preview template, empty header and footer groups and `rf-base.css`. Fixed the token file name in DESIGN.md. Checked on the development theme. Master was caught up with live and published by the user; `REM-fit/master` is the live theme.
- **2 Dec 2026, later.** Built the announcement bar (`rf-announcement-bar`) and added it to the header group with four default messages. Agreed the customisation rule: content and behaviour are editable, design tokens are not. Checked on the development theme:
  - 40px tall, purple-deep, Nunito 700, 13px on mobile and 14px from 700px.
  - All four messages fit on one line at 390px.
  - Arrows go to the next and previous message and stop the rotation. The live region switches to `polite`.
  - No new console errors. Theme check is clean for the new files.
- **4 Dec 2026.** The announcement bar was committed (72bc27e). A theme-editor save on live (3 Dec, Shopify bot) and the later "catch up" commit wrote the header group back with no sections, so the bar no longer renders. Fix: add it again from the theme editor (Redesign header, Add section, Announcement bar; the preset brings the four messages). Decided: no carousel library, native rails. Started planning the nav.
- **4 Dec 2026, later.** Opened the redesign template in the editor with the `previewPath` link (the page picker doesn't switch to it) and added the announcement bar back. Shopify's bot committed it (df4f668). It's working on live at `/?view=redesign`.
- **5 Dec 2026.** Built the nav (`rf-nav`): bar, click-to-open mega menus and the drawer, from the user's decisions on 4 Dec (menus from Shopify, firmness from a product metafield, quiz 10% off, click not hover, sticky as a setting, search icon only). Seeded the header group with five Mega menu blocks from the canvas. Checked on the development theme against `main-menu` at 390, 768, 1279, 1280, 1400 and 1440: panels open one at a time, Escape returns focus, scroll locks, sticky holds, drawer accordion works, no new console errors, theme check clean. The group JSON now points at the new menus, so the nav shows no links until they're created.
- **5 Dec 2026, later.** The firmness label now always comes from the number, with the same bands as the collection range section, so there is no `custom.firmness_label` metafield. Giorgi created `redesign-main-menu` and the `short_name` and `firmness` metafields. On the development theme, all six items render, and the five hybrid cards show short names and firmness (6, 7, 7.5, 7 and 9). `redesign-drawer-links` doesn't exist yet, so the drawer's extra links are empty.
- **5 Dec 2026, evening.** The Find my mattress button is now a Quiz button block (one at most), not section settings. The Mega menu block's "Menu item" setting id changed from `item` to `title` so the editor sidebar names each block after its item. The header group JSON was updated to match. Kept the Shopify menu for the items and the blocks for the mega menu content: menus are store data and carry over to Dawn, nested side links are native there, and the nav still works with no blocks.
- **5 Dec 2026, evening, later.** Added the editor-only setup notes to the nav. Tested on the development theme by forcing them on with a renamed block, a duplicate and a quiz with no link, then restored.
- **5 Dec 2026, night.** Moved desktop links from 1280px to 1024px. Between 1024 and 1279px the quiz button leaves the bar, and mega menus get four card columns. The old 1280 setup overflowed by 6px on 1280px Windows laptops. Checked at 1023, 1024, 1100, 1279, 1280, 1400 and 1440 with a forced 17px scrollbar: the bar fits everywhere (28, 27 and 9px to spare at 1024, 1280 and 1400), and every mega menu is one row.
- **5 Dec 2026, night, later.** From 1024 to 1279px the quiz is now an orange icon (clipboard with a tick) in the account icon's place, with a label on hover and focus. It has the same width, so the spare room is unchanged. Checked at 1023, 1024, 1279 and 1280 with the scrollbar: the icon and pill swap at the right widths, and the label shows on focus and stays on screen.
- **6 Dec 2026.** The drawer now fills the screen below the bar. Before, it took its height from the window when it opened, so it stopped short if the window grew, and with categories closed it ended above the page. Checked at 390×844, 390×1100 (resized while open) and 820×1180: it reaches the bottom every time and scrolls inside itself. Mega menus still stop at the bottom of the screen (checked at 1280×600).
- **6 Dec 2026, later.** My account in the drawer no longer comes from the drawer links menu. The nav adds it after the menu's links when "Show account" is on and customer accounts are turned on for the store, the same check as the account icon and the current header. Customer accounts are off on the store today, so both are hidden, and the editor shows a note saying why. Checked on the development theme both ways (forcing the check on, then restoring the file). `redesign-drawer-links` was created 6 Dec; its My account item should be removed so it isn't listed twice once accounts are on.
- **6 Dec 2026, evening.** Cut every help text in the nav and announcement bar to one or two short sentences.
- **6 Dec 2026, evening, later.** DESIGN.md's hard rules (no italics, uppercase, em dashes, emoji, glowing dots and so on) apply to what we build and write, not to the client's content. Removed the italics reset from `rf-base.css` so client rich text keeps its italics; no redesign markup uses `em` or `i`.
- **6 Dec 2026, night.** The drawer slides in from the left and back out, and its categories open and close with a grid row animation. Both are driven by CSS from `data-open` and `aria-expanded` instead of `hidden`, and hidden with `visibility` once closed so they can't be tabbed into. Added "Start open in the phone menu" to the Mega menu block, replacing "the first category starts open"; Mattresses is ticked in the header group. Checked at 390×844: slide in and out, open and close mid-animation, 6px of room for focus rings with no layout shift, closed panels not focusable. Reduced motion turns the animations off through `rf-base.css`. Note: a group JSON setting uploaded before its schema exists is dropped by Shopify, so the JSON had to be re-uploaded once.
- **6 Dec 2026, night, later.** Smoother motion, all with DESIGN.md's `cubic-bezier(.2,.7,.2,1)`. The burger icon turns into an X: the outer lines meet and rotate and the middle one fades, in .35s. Mega menus drop down over .55s and their content fades in after; going straight from one item to another swaps panels without the drop. They pull back up when closed, and the scrim fades both ways. Panels and the scrim now use `data-open` with `visibility` instead of `hidden`. The mega card hover shadow is softer (0 6px 18px at 8%, was 0 16px 32px at 16%). Checked at 1440×900 (open, switch, close mid-animation) and 390×844 (icon).
- **6 Dec 2026, night, latest.** Clicks felt late. Measured with real clicks: 24 to 48ms from click to the next frame, so the delay was visual. For the first ~100ms the mega menu's content was invisible (60ms delay, then a slow fade), the panel faded in from transparent and the purple pill took 150ms. Now the pill and panel show on the first frame, only the drop and a .35s content fade animate (content past half by 90ms), and the drop takes .45s. Also fixed a leak from the drawer change: an open category set `visibility: visible`, which overrode the closed drawer's `hidden`, so its links could be tabbed to and read out while the menu was closed. It now uses `inherit`.
- **6 Dec 2026, night, touch.** Taps still felt late on mobile. The page has no horizontal overflow and has the device-width viewport, so double-tap zoom wasn't holding taps, and frames move within one or two after the click. The gap is that a tap only counts when the finger lifts. Added a pressed state on touch-down (burger and icons, drawer categories, rows, links and the quiz card), `touch-action: manipulation` on the nav and drawer so no browser or in-app webview waits for a double tap, no grey tap flash, hover styles for mice only so they don't stick after a tap, and the touchstart listener iOS needs for `:active`. DevTools touch emulation adds lag of its own, so judge it on a real phone.
- **6 Dec 2026, night, iPhone.** Category open and close felt a bit laggy on an iPhone. Likely cause: Safari's engine (all iPhone browsers) runs height and grid row animations at up to 60fps, while scrolling and transforms run at 120. A JavaScript fix that moved everything with transforms (FLIP) was tried, then dropped the same night: the user found it too much code for an accordion. A library (GSAP Flip and the like) would run the same measuring with extra weight on every page. Back to the plain CSS grid row transition (.3s); rf-nav.js only flips aria-expanded. Checked at 375×717: switching, closing, double tap, closed drawer content hidden and not focusable. If it still feels laggy on the phone, next suspect: product thumbnails lazy-loading as a category opens.
- **6 Dec 2026, night.** The editor's page picker still wouldn't open the redesign template. Added a dev-only link at the top of the redesign page (`layout/redesign.liquid`) that opens the live theme's editor straight on it. It shows only when the theme's role isn't main (local theme dev, development theme preview), never inside the editor, and only on the redesign template. Checked: shows on local dev, the live theme reports role main so it stays hidden there. Remove at go-live.
- **6 Dec 2026, night.** Made the phone menu's quiz button a bit slimmer (user's request): 80px down to 65px tall (padding 10px, arrow circle 40px). The whole card stays the tap target.
- **6 Dec 2026, night.** Tightened the phone menu's product rows (user's request). At 375px the name column was 156px, too narrow for "4000 Ortho Elite Hybrid" (175px) and "7.5/10, Medium-firm" (166px), because "from £399.99" took 91px. Now "from" sits on a small line above the price (column 54px), the image is 48px and the gap 10px, so the name column is 201px. The firmness label never breaks at its hyphen; under about 340px it drops below the gauge. Checked at 320, 360, 375 and 768 (two columns): every mattress row fits on one line from 360 up, nothing overflows. Long product titles without a `custom.short_name` metafield (three divan beds, two pillows, three bedding items) still take two or three lines.
- **6 Dec 2026, night.** Built the hero ("Find your tension", user's prompt) as `rf-hero` and put it in `index.redesign.json` with the four hybrids (3000 Supreme, Pocket 1000, 5000 Lux Elite, 4000 Ortho Elite; Pocket 1000 selected first, as on the canvas), the canvas photo from the store's files, Compare all to `/pages/compare-mattresses` and the Trustpilot review page. Moved the Trustpilot stars into `snippets/rf-trustpilot.liquid` so the nav drawer and the hero share them (drawer output unchanged). Checked on local theme dev at 375, 768, 1440 and 1920: chips move the gauge and switch the details, the copy lines up with the nav, nothing overflows. Theme check clean. Award badges and the photo's alt text are open items 20 and 21.
- **6 Dec 2026, late.** Hero, user's follow-up: photos are now Photo blocks and slide when there are two or more (scroll snap, dots, optional auto-slide); the picker can auto-advance through the mattresses; the gauge can be dragged. Each auto mode has its own toggle and seconds setting. Template seeded with three photos and both auto modes on. Checked on local theme dev at 375 and 1440: drag picks the nearest mattress and settles on release, dots and chips stop auto-advance, reduced motion turns both off, no overflow. Moved the dots bottom-left after the Gorgias chat button covered them on desktop. Theme check clean.
- **10 Dec 2026.** Hero gauge now spans the picked mattresses (softest far left, firmest far right) instead of the 1 to 10 scale, on the user's request. Drag uses the same positions.
- **10 Dec 2026.** Removed the header and paragraph comments from the redesign sections and snippets (rf-announcement-bar, rf-nav, rf-hero, rf-nav-product, rf-trustpilot), on the user's request. Fixed the hero drag flicker: the pick switched on every pixel at the halfway point between two mattresses (19 switches in 20 small moves), now it needs 2.5% past halfway (0 switches); and the details keep one height, so the content below no longer jumps 23px on phones when the mattress changes.
- **10 Dec 2026, later.** Built Awards and promises (`rf-awards`, user's prompt: the canvas bento, structured and styled like the hero) and put it in `index.redesign.json` after the hero, with the canvas copy, the jumping couple photo (`ORTHO-JUMPING-BLUE-ROOM.jpg`, from the store's files) and links to the trial, guarantee registration, shipping policy, Klarna and awards pages. Checked on local theme dev at 390, 768 and 1440: canvas sizes, no sideways scroll, four stand-in badges fit (one row on phones, two by two in a 300px tile on desktop), and a lone last tile spans its row. Theme check clean. BHF logo, badges and copy checks are open items 22 to 24.
- **10 Dec 2026, evening.** Built Shop the range (`rf-range`, user's prompt: the canvas "By sleeper" board, structured and styled like the hero, with one height for every tab) and put it in `index.redesign.json` after the awards, with the five hybrids, the canvas copy and the lifestyle photos from the store's files. Every tab keeps the tallest tab's height, with the price row at the bottom. Checked at 390, 768 and 1440: tabs, cards, arrow keys, auto-advance and reduced motion. Theme check is clean for the new files. New open items 25 to 27.
- **11 Dec 2026.** Shop the range, user's follow-up: the rest of the range is now the canvas photo tiles (option D, as on the Homepage board) with a "Compare all five" link to `/pages/compare-mattresses`, and the "Our pick for:" line and its setting are gone. The block's card text is now the tile tag ("For side sleepers" and so on). Checked at 390, 768 and 1440: tiles at canvas sizes, every tab still one height, tile clicks pick the mattress, no overflow. Theme check clean. Not changed: the Homepage board now shows a three-stat spec row instead of the tension slider; that waits for a prompt.
- **11 Dec 2026, later.** Built What's inside (`rf-inside`, user's prompt) from the canvas cutaway board and put it in `index.redesign.json` after shop the range, with the canvas parts, pin places and facts. The canvas photo ships as a theme asset until a sharper one is in Files. Pins sit in % of the photo, so they stay on their parts; on desktop the photo crops at most a sixth, and the part list shows from 1440 so the photo never letterboxes. Checked at 390, 768, 1100, 1280 and 1440: pins, list, arrows (wrap), dots, one card height, reduced motion, no overflow. Theme check clean for the new files. New open items 28 and 29.
- **11 Dec 2026, evening.** What's inside: the cutaway photo is no longer a theme asset; it's picked from Files in the section, with a placeholder until then. Switching parts now fades every part of the change together (tab, its number, pin ring, card text, dots) over .25s, where before the number and text switched instantly next to a .15s background fade, which read as a snap or flicker.
- **11 Dec 2026, night.** Built Reviews (`rf-reviews`, user's prompt: the canvas card deck) and put it in `index.redesign.json` after what's inside, with the canvas's four reviews (Charlotte, Kirsty B., Neil M., Chris) as Review blocks and the hero's Trustpilot line. Checked on local theme dev at 390, 768 and 1440: canvas sizes, arrows wrap and the counter follows, the deck keeps one height on every card, no sideways scroll. Theme check clean for the new files. New open items 30 and 31.
- **11 Dec 2026, night, later.** Reviews, user's follow-up: swipe on touch screens. Fixed the arrows flickering when hovered from below or the sides. The 1px hover lift moved the button off a pointer resting on its lower edge (all 17 test points along it lost hover), so hover dropped and came back on and off. `.rf-btn`, `.rf-icon-btn` and `.rf-link` in `rf-base.css` now have a 2px invisible ring that keeps the hover area still (17 of 17 stay hovered), which also fixes the hero, shop the range and mega menu promo buttons. The same pattern still lifts the awards tiles (3px), mega menu cards (4px), the nav quiz pill and the topbar arrows.
- **11 Dec 2026, night, latest.** Same hover fix for the rest, on the user's request. The topbar link and arrows and the nav quiz pill get the 2px ring. Mega menu cards now lift when their list item (`rf-mm__cell`, which doesn't move) is hovered. Awards tiles get a 4px ring; the tile no longer clips its content (the ring would be clipped), so the big tile's photo layer clips itself to the rounded corners. Checked: every test point along each lower edge stays hovered when lifted (awards tiles, topbar arrow, quiz, three mega cards), nothing spills out of a tile at 320, 390, 768, 1100 or 1440, the quiz ring stays 10px clear of the next icon. The topbar has no linked message yet, so its link wasn't tested on the page.
- **12 Dec 2026.** Hero rebuilt to the redesigned canvas hero "C. Collage" (user's prompt: the new version on the canvas). Gauge and drag removed; chips sit on the purple; new highlight pill above the H1; new orange quiz card with example answer tags (seeded with the nav's Typeform link); photos move into a smaller tile under the card with the award plate top-left; animated background (shrinking circle, shine, scattering dots and rings) and a staggered rise-in. Copy on the card is ink and says 10% off (see the hero notes). Checked with headless Chrome at 768, 1100, 1280 and 1440; tags kept in the flow below 1360px after they ran over the quiz heading at 1280. Phone width still to check in a real browser. Theme check clean for the hero.
- **19 Dec 2026.** Complete the bed (`rf-bed`) added after the reviews, with five categories.
- **19 Dec 2026, later.** Built Sleep, researched (`rf-sleep`, user's prompt: the canvas findings board) and put it in `index.redesign.json` after complete the bed, with the canvas's four bars, four stats and three size guides. Checked on local theme dev with headless Chrome at 320, 390, 768, 1100, 1280 and 1440: canvas sizes, bars wait and then grow, reduced motion shows them straight away, no sideways scroll, no script errors from the section. Theme check clean for the new files. New open item 32.
- **19 Dec 2026, later still.** Sleep, researched, user's follow-up: the user's bed icons in the size guides and a count-up on the heading's number. Checked at 390 and 1440 with headless Chrome: counts once, doesn't replay when scrolled away and back, heading height never changes, reduced motion shows the final number. Theme check clean for the new files.
- **19 Dec 2026, evening.** Count-up slowed from 1.6s to 3.2s with a gentler finish. Hero: every mattress's name and price now sit above its buttons, so the layout no longer switches between a row and a stack. Checked at 390, 768, 1100 and 1440 with headless Chrome: same position for all four mattresses, hero height doesn't change between them.
- **19 Dec 2026, night.** Built the footer (`rf-footer`, user's prompt: the canvas footer) and put it in `rf-footer-group.json`. Checked on local theme dev with headless Chrome at 320, 390, 768, 1100 and 1440, with the old footer menus and then the planned links: accordion, Read more and less, keyboard focus, no sideways scroll, no script errors. The newsletter form was not submitted, so it doesn't create a test customer. Theme check clean. New open items 33 to 37.
- **19 Dec 2026, night.** Footer: payment logos replace the text chips, and the five dropped links are placed in the menu tables. Checked at 320, 390, 768, 1100 and 1440.
- **19 Dec 2026, night.** Footer menus finished in Shopify: the five links added and Sleep health hub moved to Help. Every column and legal link matches the tables and loads on the live site; the social links weren't tested. Still open: the Klaviyo check (item 34).
- **21 Dec 2026.** Plan changed: no Dawn move, and the redesign sections move one by one into `theme.liquid`. The new header (announcement bar and nav) now replaces the old header and both info bars on every page except the landing templates. Fixed two Booster CSS leaks in `rf-base.css` (text colour on `p`/`span`, button radius) and hid the old phone bottom bar while the drawer is open. Checked on local theme dev against `/?view=redesign` by computed style: product, collection, old homepage and a blog post at 1440 (no differences), product page at 500 with the drawer open and closed. The nav sticks on every page, mega menus open above the page, the basket opens Rebuy and the count updates. `booster.js` starts as before. The console shows nothing new; the GTM `jQuery is not defined` error is already on live. Open item 10 (old top bar links) now matters: those links are gone from desktop.
- **21 Dec 2026, later.** Accent colour changed on the user's request: `--rf-orange` #F0602A → #D9A441 (gold), `--rf-orange-hover` #FF7A47 → #E8B85E (same hue, lighter, as the old hover was to the old orange). Token names unchanged; every fill, hover, pressed and selected state reads them, so no section CSS changed. DESIGN.md table updated. Ink text on gold is 8.25:1 (was 5.67:1). Gold against white is 2.25:1 and against lav-tint 1.98:1, under the 3:1 for non-text, which affects the focus ring and the gold bars and pins on light sections. `--rf-orange-text` and the peach tokens are still orange.
- **21 Dec 2026, later still.** The rest of the orange set moved to gold, at the accent's hue (39°): `--rf-orange-text` #C2410C → #8A5D0F (5.75:1 on white, 5.07 on lav-tint), `--rf-peach` #FFB59A → #F1CB7E (8.71:1 on purple), `--rf-peach-soft` #FFE7DB → #FBEDD0, `--rf-peach-tint` #FFF1EA → #FDF4E3, `--rf-rust` #9A3412 → #734A0D (7.08:1 on the tint). Every pair meets or beats its old contrast; the eyebrow colour on the cream review card goes from 4.37:1 to 4.96:1. Token names unchanged, DESIGN.md table updated.
- **22 Dec 2026.** The old phone bottom bar was removed, then brought back on request without its Menu item (the new nav has the menu). It now has Mattresses, Pillows, Extra Off, Cart and Chat, at 20% each. It still hides while the drawer is open.
- **22 Dec 2026, later.** The old grey top bar came back on request, rebuilt in the new header as `rf-top-links` (lav-tint, purple 13px links) between the announcement bar and the nav, with the same two menus. Desktop only, from 1024px.
- **22 Dec 2026, night.** Hero rebuilt to the stakeholder request on the canvas (user's prompt: "Hero, stakeholder request (Christmas gift)"). Gift copy, tilted "2 free pillows", gift photo with seal (`assets/rf-hero-gift.jpg` from the canvas), tension card with five Mattress blocks (Natural Lux added) and a trust line with Promise blocks. Photo slider, quiz card, monthly price, auto-advance and the animated background removed. `rf-trustpilot` gained `stars_only`. `index.redesign.json` reseeded. Checked at 390 (device emulation), 768 and 1440: no sideways scroll, picking a mattress updates the button, its link and its line. Theme check clean for the hero.
- **22 Dec 2026, night, later.** Hero moved to the live homepage: `rf_hero` replaces `custom-homepage-hero` in `templates/index.json` (25-section limit, so the old one is removed; settings in git def414e). Fixed one Booster leak, the heading font stack, in `rf-base.css`. Checked against `/?view=redesign` by computed style at 390 and 1440 (no differences), no sideways scroll, picker works. Phone seal moved in from the screen edge (user's request).
- **22 Dec 2026, night, last.** Mega menu quick-link pills lost their text on hover in `theme.liquid` (Booster's global link hover colour won). Fixed in `snippets/global-scss.liquid` by leaving links inside `.rf` out of that rule. Scanned every `.rf` element on the homepage for other Booster hover, focus and active rules: none left.
- **22 Dec 2026, night.** Mega menu promo tile narrowed to one column on the user's request (it spanned every empty column, two of five beside three cards). Checked Divan beds, Bed frames and Bedding at 1100, 1280 and 1440 on local theme dev: the promo is a card's width, never taller than the cards, and its button fits.
- **22 Dec 2026, late (Laurie's requests).** Trustpilot now reads "Great, 4.1" on the homepage, side menu and product pages (Trustpilot showed 4.1, Great, 2,984 reviews; the word and score in DESIGN.md 7 are out of date). Hero trust line on phones: Trustpilot on its own centred line, promises in one row under it. Phone bottom bar: Extra Off opens the goCertify pop-up again (Rebuy's empty `#rebuy-bubble-global-alert-modal` box covered it once the bar had five items), and Pillows and Cart use the main domain. `rf-gocertify-page` loads goCertify straight away on the three discount pages. goCertify wording on product pages changed from 8% to 10%. The quiz offer switches from QUIZ10 to QUIZ5 on 25 Dec (`rf-quiz-offer-switch`, `mattress-finder.js`), with no end date yet.
- **23 Dec 2026.** Added `CLAUDE.md` at the repo root, so every Claude agent working here (ours and Laurie's) reads the shipping process and the redesign convention before changing anything.
- **23 Dec 2026, later.** Footer moved to every page: `rf-footer-group` replaces the old footer and subfooter in `theme.liquid`, outside `<main>`. The phone bottom bar and the price badge tooltip script now render from the layout; the old Klaviyo newsletter embed is dropped for the new footer's newsletter. PDP footer spacing and the Mattress Finder's hide list updated, and the footer clears the phone bar. Checked on local theme dev against `/?view=redesign` by computed style at 390, 768 and 1440: no differences except Booster's styles on the form's hidden inputs. No sideways scroll; the accordion and Read more work; homepage, a product page and a collection render the new footer. The tooltip script couldn't be clicked through (no saving badges on those pages today). Theme check: nothing new in the touched files.
- **23 Dec 2026, night.** Footer newsletter sends emails straight to Klaviyo, like the old form: two new settings (Klaviyo list ID `VWv26x`, public API key `Tk5uDL`), the request in `rf-footer.js`, and a message line for the result. Request shape checked against Klaviyo with an invalid email (only the email was rejected). The error path checked in the browser with a fake key: the message shows and the page stays. The success path is untested because Klaviyo blocks the automated browser. Theme check clean for the footer.
- **22 Dec 2026, late, last.** Trustpilot review count set to "2,980+" on the homepage, side menu, product pages and Reviews page button (Trustpilot showed 2,984). Stars left as they were on Laurie's request.
- **23 Dec 2026, night, later.** The rest of the homepage moved to the live homepage: awards, shop the range, what's inside, reviews, complete the bed and sleep, researched now follow the hero in `templates/index.json`, and the old Booster sections between the hero and the footer are removed (settings in git 78bc210). Fixed one Booster leak, the global `blockquote` box on the review quotes, in `rf-base.css`. Checked on local theme dev against `/?view=redesign` by computed style at 390, 768, 1100, 1280 and 1440: no differences, no sideways scroll. Range tabs, inside pins, review arrows and the sleep counter and bars work with booster.js on the page. Theme check clean for the touched files.
- **22 Dec 2026, last.** Moved the long notes out of `rf-quiz-offer-switch` and `rf-gocertify-page` into the file table here, and updated the Trustpilot line in DESIGN.md 7 to "Great", 4.1, 2,980+. No visible change.
- **22 Dec 2026, Laurie's requests on Awards and promises.** "£0 delivery" is now "Free delivery", the delivery link goes to the new terms page, the finance link no longer opens the blank Klarna page, and the badges tile shows the three 2026 award logos. Same content in `index.json` and `index.redesign.json`. Layout checked on a static copy at 320, 360, 390, 411, 768, 1100, 1280 and 1440: nothing clipped, no new sideways scroll.
- **22 Dec 2026, terms page links.** Links to a section of the terms page now stop below the nav bar instead of behind it, and the footer's Klarna link (menu `redesign-footer-legal`) goes to the Klarna section of the terms page, because `/pages/klarna` is blank. Temporary, until the finance page is built (item 24).
- **22 Dec 2026, terms page and footer.** The terms page's contents list no longer slides under the nav on desktop. In the footer menus, Delivery and returns and Refund policy now go to the new terms page (`#delivery` and `#trial`) instead of the old store policies. The mega menus' delivery quick link (`quick_2_link` in `rf-header-group.json`) still goes to the old shipping policy.
- **22 Dec 2026, finance tile and delivery links.** The finance tile's text is now "0% APR with Zopa. Or pay with Klarna, Clearpay or PayPal." (Laurie: no 9.9%, add PayPal), in both homepage templates and the preset. The four mega menus' Delivery quick link goes to the Delivery section of the terms page.
- **22 Dec 2026, finance page.** Built `rf-finance` and `page.finance.json` (Laurie). The root holds three colour bands, since it is a whole page. The copy names Zopa, Klarna, Clearpay and PayPal and gives no rates, instalments or "interest free": since 15 July 2026 a lender has to approve that wording.
- **22 Dec 2026, finance page live.** `/pages/finance` is published. The homepage finance tile and the footer's Finance link (was Klarna) go to it.
- **22 Dec 2026, 0% on the finance page.** Laurie confirmed Zopa has approved the 0% wording, so the heading, intro and Zopa card now state 0% APR for up to 12 months.
- **22 Dec 2026, plans on the finance page.** Laurie confirmed the other three lenders have approved too. Added their interest-free plans and a Credit warning setting to the Lender block. Cards are two by two from 700px, since they hold more text.
- **22 Dec 2026, finance tiles.** Laurie asked for no warning text in the tiles, only a link to the full terms. Removed the Lender block's Credit warning setting. The Zopa tile links to its retail finance page, since Zopa has no public finance terms page. The warning in the page intro stays.
- **22 Dec 2026, Natural Lux finance text.** "DivideBuy" is now "Zopa" in the Natural Lux page's finance accordion, at Laurie's request. The basket's "Dividebuy" line isn't in the theme.
- **22 Dec 2026, terms page Klarna link.** In the page content (Shopify admin, not the theme), the Klarna section's link to Klarna's terms was a 404. It now goes to `https://www.klarna.com/uk/terms-and-conditions/`.
- **22 Dec 2026, DivideBuy line removed.** The "0 Finance" columns block in 20 product and collection templates said "Finance your REM-Fit with DivideBuy. 0% APR financing as low as £31/month", with the £31 typed in. It now says "Spread the cost with 0% finance. See your options.", linked to `/pages/finance`, and its heading reads "0% Finance". Laurie's request.
- **23 Dec 2026, old quiz links in the templates.** The "Find The Best Mattress For Me" buttons that opened the Typeform quiz (`FVRbF3`) now go to `/pages/mattress-finder`: Remy Kidz (`product.eco-mattresses`), topper, clearance product and collection, rejuvenated, Remy Plus, mattress bundle and three more product templates. `page.compare_products.liquid` opens a different form (`bUUOrsDB`) and wasn't changed. Links typed into page content in Shopify admin are separate from the theme and still to do. Laurie's request.
- **23 Dec 2026, old quiz links in page content.** Changed in Shopify admin, not the theme, to `/pages/mattress-finder`: the orthopaedic mattress, awards, mattress comparison, UK sleeper preferences and back pain data pages, the hybrid mattresses collection description, and the "How to choose a mattress" blog post.
- **23 Dec 2026, Natural Lux delivery note.** Product data, not the theme: `varia.delayed_delivery` on all 14 Natural Lux variants now holds the delayed delivery message, which the add to cart block saves to the order as `Note`. It needs changing back when normal delivery returns.
- **23 Dec 2026, Natural Lux delivery week.** All five delivery lines in `product.natural-mattress` now say week commencing 18 January (was 11 January). The line under the title, the tick line and the order note are product data and were changed in Shopify at the same time. Laurie's request.
- **23 Dec 2026, quiz buttons sent again.** Shopify skipped the push with the quiz button links (PR #25), about 40 seconds after another push. The nine templates were saved again with only an end-of-file line break changed, so they sync. Leave a few minutes between merges and check the live files after each.
- **23 Dec 2026, award badges in the hero.** The three 2026 award logos moved from the trust line's empty setting to the row with the hero button, linked to `/pages/rem-fit-awards-page`, so they show without scrolling on phones and desktop. The awards section below is unchanged. Laurie's request.
- **23 Dec 2026, sleep guides on the homepage.** New `rf-blog` section after sleep, researched: how to choose a mattress, best pillow for neck pain, memory foam or springs, best mattress for back pain, wool mattresses, and a View all guides button to `/blogs/all`. Laurie's request.
- **23 Dec 2026, clean photos in shop the range.** Natural Lux and Pocket 1000 now use photos without logos or a tension label drawn on them, and the award logos come from each product's Awards field on a white plate (new on/off setting). Laurie's request.
- **23 Dec 2026, was prices.** The hero's tension card and shop the range show the old price crossed out next to the "from" price when a compare-at price is set in Shopify. Nothing shows outside a sale. The menu and complete the bed show the current price only. Laurie's request, for the sale from 25 December.
- **23 Dec 2026, Boxing Day Sale hero.** A sale version of the hero from Laurie's artboard, set to show from 25 to 30 December once the sale prices are in, then go back to the gift version.
- **23 Dec 2026, Boxing Day Sale in the top bar.** Messages in the announcement bar can now have dates. The sale message shows first, on every page, from 25 to 30 December once all five hybrids are on sale. Laurie's request.
- **23 Dec 2026, phone header.** The logo is centred under 700px, the search icon moves into the menu as a search box at the top, and the menu has an Old mattress removal link, since shoppers search for it. Tablet and desktop bars are unchanged. Laurie's request.
- **24 Dec 2026, Christmas hours on the contact page.** The purple notice in `page.contact` now lists the customer service office's Christmas opening times and says Lisa, our AI assistant, can help while the office is closed, instead of the Black Friday high demand message, and the usual opening times point to it. Take both out from 4 January. Laurie's request.
- **24 Dec 2026, usual hours on the contact page.** The opening times now say Monday to Friday, 9am to 5pm (was 09:30-16:30), to match Gorgias and the help centre. Laurie's request.
- **25 Dec 2026, red sale tag on product pages.** The "Save 15%" tag beside the product page price is now the hero's sale red (`--rf-sale`) instead of black, with one rule at the end of `rem-fit.css`. The outlined tag beside the title and the collection page tags are unchanged. Laurie's request.
- **28 Dec 2026, free pillow widget ends with the Boxing Day Sale.** The product pages' free gift widget (`free-gift-section`) has a new theme setting, Last day to show the widget, set to 2026-12-30, because the Winter Sale from 31 December has no free gifts. Preview: `?rf_today=2026-12-31` on a product page. The rules that add the pillows to the basket are in the EG Auto Add to Cart app and end at the same time. Laurie's request.
- **28 Dec 2026, Winter Sale from 31 December.** From 00:00 UK time on 31 December, without anyone changing anything: the hero shows its Winter Sale version, the top bar says "Winter Sale: 10% off all mattresses", the bottom bar drops the free pillows message, the hybrid mattresses page header and range intro drop the Christmas gift and free pillows, and the product page countdown is removed even from cached pages. The bottom bar's messages and the hybrid page's texts have a new change date setting. Preview any page with `?rf_today=2026-12-31`. Laurie's request.
