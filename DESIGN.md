# REM-Fit design system
 
Rules for building REM-Fit pages and sections. Everything here comes from the approved homepage redesign. When something isn't covered, copy the nearest existing homepage section. Don't invent a new pattern.
 
Tokens live in `assets/redesign.tokens.css`. Use the variables, not raw hex values. Shared reset, layout, buttons and links live in `assets/rf-base.css`.
 
Visual reference (the approved homepage canvas): https://claude.ai/artifact/NzKHTqjVqavbmGjCyNdyeP
 
---
 
## 1. Hard rules
 
- No italics anywhere. Reset `em` and `i` to `font-style: normal` when you use them semantically.
- No uppercase text and no `text-transform: uppercase`. Eyebrows and labels use sentence case.
- No positive letter spacing. Tracking is only ever negative, and only on display type (see 3).
- No glowing dots, pulsing status dots or neon effects.
- No `[bracket]` placeholders, lorem ipsum or invented stats in UI. If a fact is missing, ask for it.
- No em dashes in copy. Use commas, full stops or "and".
- No decorative gradients on backgrounds. Gradients are allowed only as image scrims (dark fade under text on photos) and on the firmness slider track.
- No emoji. Icons are inline stroke SVGs (see 9).
- White text never goes on orange (it fails contrast at 3.3:1). Orange fills always take ink text.
- Never place two sections with the same background next to each other.
---
 
## 2. Color
 
### Core palette
 
| Token | Hex | Use |
|---|---|---|
| `--rf-purple` | #3F2155 | Brand. Dark section backgrounds, primary buttons, headings on light backgrounds |
| `--rf-purple-deep` | #2B1640 | Topbar, footer, panels inside purple sections |
| `--rf-purple-mid` | #58327A | Chip hover on purple, slider track |
| `--rf-orange` | #D9A441 | Accent fills only: main CTA, active tab, selected pin, highlighted bar, deal badge. Gold since 21 Dec 2026 (was #F0602A); the token keeps its name |
| `--rf-orange-hover` | #E8B85E | Hover and pressed state of orange fills (was #FF7A47) |
| `--rf-orange-text` | #8A5D0F | Dark gold as small text on white or lavender (eyebrows such as "Our pick for: side sleeper"). Was #C2410C |
| `--rf-peach` | #F1CB7E | Light gold for arrow links, highlighted words and counters on purple only. Was #FFB59A |
| `--rf-lav-tint` | #F3EFF8 | Light section background, soft tiles, hover on white |
| `--rf-ink` | #121317 | Default text on white, all text on orange |
| `--rf-ink-2` | #4B4459 | Body copy on light backgrounds |
| `--rf-trustpilot` | #00B67A | Trustpilot stars only |
 
### Supporting
 
| Token | Hex | Use |
|---|---|---|
| `--rf-lav-soft` | #D9CFE6 | Secondary text and lead paragraphs on purple |
| `--rf-lav-text` | #E4DCEE | Body text inside purple cards |
| `--rf-lav-hero` | #EAE3F2 | Hero subcopy and Trustpilot line on purple |
| `--rf-lav-muted` | #BFB2D0 | Small labels on purple-deep (footer) |
| `--rf-lav-fine` | #9C92AC | Legal fine print on purple-deep |
| `--rf-lav-line` | #ECE6F3 | Hairline dividers on white |
| `--rf-lav-200` | #E6DDF1 | Hover on lavender surfaces |
| `--rf-ink-strong` | #2E2838 | List items and bar labels on white |
| `--rf-ink-muted` | #6B6378 | Captions, data sources, slider end labels |
| `--rf-placeholder` | #8A8199 | Input placeholder |
| `--rf-peach-soft` | #FBEDD0 | Soft cream card surface (one review card style). Was #FFE7DB |
| `--rf-peach-tint` + `--rf-rust` | #FDF4E3 / #734A0D | Award pill: cream background, bronze text. Was #FFF1EA / #9A3412 |
 
On purple, use white overlays: `--rf-on-dark-14` for dividers and chips, `--rf-on-dark-22` for outline pill borders, and `.08` to `.16` for tiles and their hover.
 
### Text and background pairs
 
| Background | Headings | Body | Muted | Links / accents |
|---|---|---|---|---|
| White | purple | ink-2 | ink-muted | purple underline link, orange-text eyebrow |
| Lavender tint | purple | ink-2 | ink-muted | purple, orange-text eyebrow |
| Purple | white | lav-soft | lav-soft | peach arrow links, white underline links |
| Purple-deep | white | lav-soft | lav-muted, lav-fine | peach |
| Orange | ink | ink-strong | ink-strong | purple (large text or icons only, 4.1:1) |
 
Checked contrast: ink-2 on white 9.3, ink-muted on lav-tint 5.0, orange-text on white 5.2 (4.6 on lav-tint), peach on purple 7.9, lav-soft on purple 9.0, lav-fine on purple-deep 5.5, ink on orange 5.7.
 
### Section background rhythm (homepage order)
 
Topbar purple-deep, nav white, hero purple, awards white, shop by sleeper purple, look inside white, reviews lav-tint, complete the bed purple, research findings lav-tint, footer purple-deep.
 
A new section takes whichever of white, lav-tint or purple differs from both neighbours.
 
---
 
## 3. Typography
 
One family: **Nunito** (Google Fonts, weights 400, 600, 700, 800, 900). Fallback: `system-ui, -apple-system, 'Segoe UI', sans-serif`. Default line-height 1.5. Use `-webkit-font-smoothing: antialiased`.
 
### Weights
 
| Weight | Use |
|---|---|
| 900 | Headings, buttons, prices, big figures, card titles, arrow links |
| 800 | Nav items, tabs, chips, labels, small UI text, underline links |
| 700 | Meta text, captions, list items, fine UI copy |
| 600 | Body paragraphs and lead copy |
| 400 | Hero subcopy only |
 
Body copy is 600, not 400. That heavier body is part of the look.
 
### Scale (mobile / tablet 700px+ / desktop 1100px+)
 
| Role | Size px | Line-height | Tracking | Weight |
|---|---|---|---|---|
| Hero H1 | 44 / 60 / 84 | 1, desktop .95 | -.03em | 900 |
| Section H2 (default) | 36 / 52 / 64 | 1.02, desktop .98 | -.03em | 900 |
| Section H2, feature (reviews, awards) | 38 / 52 / 68 | 1, desktop .98 | -.03em | 900 |
| Section H2, research | 40 / 56 / 72 | 1, desktop .96 | -.03em | 900 |
| Footer statement | 34 / 44 / 64 | 1.05, desktop .98 | -.03em | 900 |
| Lead paragraph | 17 / 18 / 19 | 1.55 | 0 | 600 |
| Product name (spotlight) | 28 / 30 / 42 | 1.05 | -.02em | 900 |
| Card title | 22-24 / 28 / 30 | 1.1 | -.01em | 900 |
| Quote (review card) | 22 / 30 / 38 | 1.22, desktop 1.15 | -.015em | 900 |
| Big stat figure | 48 / 72 / 88 | .85 | -.05em | 900, tabular |
| Hero stat (100 nights) | 104 / 132 / 200 | .85 | -.05em | 900 |
| Price | 26 | 1.2 | 0 | 900, tabular |
| Tile title | 16 / 17 / 18 | 1.25 | 0 | 900 |
| Body | 15-16 | 1.45-1.55 | 0 | 600-700 |
| Small body | 14-15 | 1.5 | 0 | 600 |
| Label / eyebrow | 13-14 | 1.2 | 0 | 800-900 |
| Caption, meta | 12-13 | 1.4 | 0 | 700-800 |
| Fine print | 11 | 1.6 | 0 | 600 |
 
Rules:
- Use the default H2 for new sections.
- `text-wrap: balance` on headings, `text-wrap: pretty` on quotes.
- Lead paragraphs max-width 32-34em.
- All numbers that change or line up (prices, stats, counters, ratings) get `font-variant-numeric: tabular-nums`.
- One highlighted phrase per heading at most. Orange on light backgrounds ("105,165"), peach on purple ("It's recovery."). Never italic.
---
 
## 4. Layout
 
- Breakpoints: mobile under 700px, tablet 700px+, desktop 1100px+. Designed at 390, 768 and 1440.
- The homepage canvas used container queries on the page frame. In production, media queries at the same widths are fine.
- Container: `max-width: 1440px`, centred. Side gutters 16 / 32 / 56px. Content never goes wider than the container. Full-bleed backgrounds are fine.
- Section vertical padding 56 / 80 / 112px. Reviews is the one exception at 120 on desktop. The footer uses 24 / 28 / 32.
- Gap between a section's header and its body is 24-28 / 32-36 / 40-44.
### Section header pattern (used by every section)
 
- Mobile and tablet: H2, then the lead paragraph 10-12px below.
- Desktop: two-column grid `7fr 5fr`, gap 56px, `align-items: end`. H2 on the left, lead on the right with `padding-bottom: 6px` so it sits on the heading's baseline.
### Common desktop splits
 
- Copy and visual: `5fr 7fr`, gap 64-72px (reviews, research).
- Visual and side panel: `8fr 4fr`, gap 20px (look inside).
- Media and info card: `7fr 5fr` (spotlight).
- Bento: 12-column grid, gap 14px, rows 300px.
### Horizontal scrollers on mobile
 
Rails, tabs and card rows scroll sideways under 700px:
- Bleed to the screen edge with `margin-inline: -16px; padding-inline: 16px`.
- Hide scrollbars.
- `scroll-snap-type: x mandatory` on card rails.
- Cards are 74% wide on mobile and 280px from 700px.
- On desktop they become a static row or grid.
---
 
## 5. Shape and depth
 
| Element | Radius |
|---|---|
| Buttons, tabs, chips, pills, inputs | 999px |
| Review cards | 28px |
| Feature panels, spotlight card, footer band, research card | 26px |
| Bento tiles, category cards, hero panel | 24px |
| Small dark cards, stat tiles | 22px |
| Inner panels (slider box, key list rows) | 16px |
| Number chips, badge plates | 14px |
| Thumbnails | 12px |
| Payment chips | 8px |
 
Shadows are rare. Use one only on floating things:
 
- Review cards: `--rf-shadow-card`.
- Hotspot pins: `--rf-shadow-pin`.
- White logo plates on photos: `--rf-shadow-plate`.
Cards and tiles separate by colour, not by borders or shadows. Hairlines (`--rf-lav-line` on white, `--rf-on-dark-14` on purple) are only for fact strips, footer columns and dividers.
 
---
 
## 6. Buttons and links
 
| Type | Style | Hover | Size |
|---|---|---|---|
| Primary on light | purple background, white text, pill | orange background, ink text | min-height 52px, padding 0 24px, 16px/900 |
| Primary on purple | white background, purple text | lav-tint background | min-height 52-56px, padding 0 28px, 17px/900 |
| Orange CTA (quiz, subscribe) | orange background, ink text | orange-hover | 44-52px |
| Icon button (round) | 44px circle (52px for carousel arrows), purple fill on light, `--rf-on-dark-12` on purple | orange fill with ink icon on light, `.22` on purple | 44px minimum |
| Underline link | 15-16px/800, `text-decoration-thickness: 2px`, `text-underline-offset: 4px` | none | none |
| Arrow link | 14px/900 text plus a 16px right arrow. Peach on purple, purple on light | arrow moves `translateX(3px)` | none |
 
- All buttons and links: hover `translateY(-1px)`, active `translateY(1px)` or `scale(.98)`, transitions .15s.
- Focus: `outline: 3px solid var(--rf-orange); outline-offset: 2px` on `:focus-visible`.
- Touch targets are 44px or larger.
- The quiz CTA in the nav is a two-line pill. The title "Find my mattress" is 15px/900, the sub line "7 questions, 10% off" is 12px/800 (10% decided 4 Dec 2026, replacing the canvas's 5%). A round ink 40px arrow button sits inside on the right.
 
---
 
## 7. Components
 
Each section uses its own class prefix so styles never collide. Keep that convention.
 
| Component | Key specs |
|---|---|
| Topbar | purple-deep, 40px tall, one centred rotating message (13/14px, 700), arrow buttons each side, rotates every 5s |
| Nav | white, 64 / 72 / 80px tall. Logo 26 / 30px tall. Desktop links 16px/800 in 44px pill hit areas, hovered or open link gets lav-tint. Burger under 1024px. Under 700px the logo is centred between the burger and the basket, and search is a box at the top of the menu (decided 23 Dec 2026); from 1024 to 1279px the quiz button shows as a 44px orange icon in place of the account icon, with its label on hover and focus, to make room for the links (decided 5 Dec 2026). Cart count badge 18px orange circle with ink text |
| Hero | purple, 50/50 split on desktop (min-height 680px), photo on top on mobile (240 / 360px tall). Firmness panel on purple-deep, radius 24. Firmness chips 4-up, selected chip white with purple text |
| Firmness slider | 10px track. Fill orange. Knob 26px white with 6px orange border (hero), or 22px orange with 4px white border and knob shadow (spotlight) |
| Trustpilot line | green stars, "Great" 900, then "4.1 out of 5 from 2,980+ Trustpilot reviews" (word, score and count as on Trustpilot, 22 Dec 2026; check them live) |
| Award plate | white plate at `rgba(255,255,255,.94)`, radius 14-16, logos 32 / 42 / 52px tall, top-right on hero photo |
| Bento tile | padding 20 / 26 / 30, radius 24, lift `translateY(-3px)` on hover. Surfaces: purple-deep photo tile with scrim, orange, lav-tint, purple |
| Tabs (filter pills) | 46px, 2px border `--rf-on-dark-22`, 15px/800. Active is orange with ink text. They auto-advance until the user interacts, with no progress animation |
| Spotlight card | white on purple, radius 26, image 7fr / body 5fr on desktop, min-height 620px |
| Hotspot pin | 34 / 38 / 42px white circle, purple number 900. Selected is orange with a ring at `inset:-7px`, 2px orange at .55 opacity |
| Dot pager | 8px dots, `--rf-on-dark-28`. Active is a 22px wide orange pill |
| Fact strip | 3 columns from 700px, hairline borders, bold value 16-18px purple plus 14-15px ink-2 text |
| Review deck | stacked cards in one grid cell, back cards rotated ±3-5deg. Card colours rotate orange, white, purple and peach-soft. Avatar 40px circle with initial |
| Category rail | photo cards with a scrim from 40% height, title 22-24px white, sub lav-text, peach arrow link. Deal badge top-left orange (or white "soft"). Desktop: equal widths, hovered card `flex-grow: 1.6` |
| Research bars | white card radius 26. 14px track lav-tint, fill purple (the key stat in orange), value 24 / 30px purple 900 tabular. Grow animation 1.1s |
| Stat tiles | radius 22, purple (one orange). Figure 34px/900, text 13px lav-soft, peach link at the bottom |
| Footer | purple-deep. Statement band in purple, radius 26, padding 18 / 24 / 32x40. Link columns accordion on mobile, 2 then 4 columns. Newsletter input is a white pill with an orange subscribe button inside |
 
---
 
## 8. Imagery
 
- Real product and lifestyle photography only, `object-fit: cover`. No stock illustrations or 3D renders.
- Text on photos always sits on a bottom scrim, for example `linear-gradient(to top, rgba(43,22,64,.92), transparent)` over 60-70% of the height.
- Caption pills on photos: `rgba(18,19,23,.6)` background, white 12-13px/700, radius 999.
- Logos and award badges on photos sit on a white plate, never directly on the image.
- Photo hover: slow zoom `scale(1.04-1.05)` over .7-.8s.
---
 
## 9. Icons
 
- Inline SVG, `fill="none"`, `stroke="currentColor"`, stroke-width 2.2-2.6, round caps and joins, `aria-hidden="true"`.
- Sizes: 16px in links and chips, 18px in arrow buttons, 22px nav icons, 24px burger.
- Chevrons rotate 180deg when open.
---
 
## 10. Motion
 
- Colour and background changes: .15s.
- Movement: `cubic-bezier(.2,.7,.2,1)` at .25-.8s.
- Playful pop (pins, award badges): `cubic-bezier(.3,1.4,.5,1)`.
- Auto-rotating content pauses on interaction and when off screen.
- Always add `@media (prefers-reduced-motion: reduce)` that turns off transitions, animations and auto-advance.
---
 
## 11. Copy voice
 
- Plain, warm and specific. Short sentences. British English (colour, centre, organise).
- Headings are statements, not questions: "Award-winning sleep, risk-free.", "Sleepers say it best."
- Use real numbers from REM-Fit: trial length, guarantee years, prices, review counts. Never round up or invent.
- Prices are shown as "from £349.99" with "or £39 a month" underneath. Format with `en-GB`.
---
 
## 12. Accessibility checklist
 
- Real `<button>` and `<a href>` elements. No click handlers on divs.
- `aria-label` on icon-only buttons. `aria-expanded` on toggles. `aria-live="polite"` on the rotating topbar message.
- All text meets 4.5:1 (see the pairs in 2). Orange text on light is `--rf-orange-text`, never `--rf-orange`.
- Visible focus ring on everything interactive.
- Alt text on product and lifestyle photos. Decorative images get `alt=""`.