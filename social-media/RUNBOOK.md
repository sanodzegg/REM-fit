# REM-Fit social schedule runbook

Owner: Laurie (laurie@rem-fit.co.uk). Set up 5 Dec 2026. He approved scheduling live in Buffer without a draft step.
British spelling. Accurate over optimistic. Nothing is claimed that was not checked in the same run.

## 1. The goal
- Facebook page "REM-Fit UK" and Instagram "remfituk" only.
- At least 2 to 3 stories live at all times on each (a story lasts 24 hours).
- At least one feed item a day on each (grid post or reel).
- Mix: current promotion, sleep tips, stats, quotes, light humour. Topics: sleep, mattresses, rest, recovery, dreams.

## 2. Slots (Europe/London)
| Time | What | Notes |
|---|---|---|
| 08:00 | Story: stat, tip or "did you know" | new image |
| 13:00 | Story: funny line or quote | new image |
| 18:00 | Story: current promotion | from `promo.json`, rotate designs |
| 19:00 | Feed: grid post or reel | about 4 non-promo and 3 promo a week |

A week is Monday to Sunday. Folder name = the Monday, e.g. `social-media/2026-12-14/`.

## 3. Buffer
- Organisation "My organization" `6ace3c47b183c3037e7a4cd5`. Check `get_account` for `currentTime` and the UTC offset (GMT in winter = +00:00, BST in summer = +01:00).
- Facebook channel `6ace3da1778b240e2ff7e5b4`. Instagram channel `6ace3d78778b240e2ff7e3b4`.
- NEVER post to any other channel in the account (Blackbridge and Beadle Crome are other businesses).
- `create_post`: `schedulingType: "automatic"`, `mode: "customScheduled"`, `dueAt` with the offset.
  - Facebook: `metadata {"facebook":{"type":"story"|"post"|"reel"}}`.
  - Instagram story: `{"instagram":{"type":"story","shouldShareToFeed":false,"link":"https://www.rem-fit.co.uk"}}`.
  - Instagram feed: `{"instagram":{"type":"post"|"reel","shouldShareToFeed":true}}`.
  - Images: `[{"image":{"url":<Shopify CDN url>,"metadata":{"altText":...}}}]`. Video: `[{"video":{"url":...,"metadata":{"title":...}}}]`.
  - Stories carry no caption. Feed captions end "rem-fit.co.uk" on Facebook and "Link in bio." on Instagram.
- BEFORE scheduling, `list_posts` (status draft + scheduled, both channels) for the week. Laurie also queues posts by hand. Plan around what is already there: never delete, move or edit a post this runbook did not create in the same run.
- Facebook refuses the same image twice within about a day ("already got this one scheduled"). If a create is refused for that reason, do not retry and do not work round it: the slot is already covered or use a different design.
- Do not put the same promo design in a story and a feed post on the same day.

## 4. Making the images
- Clone `https://github.com/sanodzegg/REM-fit`, branch `claude/social-assets` (this branch only; NEVER commit to `master`, which is the live Shopify theme).
- `python3 social-media/kit/build.py <plan.json> <outdir>` renders stories (1080x1920) and grids (1080x1350). Templates: `stat`, `photo`, `quote`, `dark`. See the docstring and `2026-12-06/plan.json` for a worked example.
- `python3 social-media/kit/reel.py <reel.json> <out.mp4>` renders a stats reel (see `2026-12-06/reel.json`). Add `stills` first and look at the frames.
- Needs Python Playwright and `/usr/bin/google-chrome`, and ffmpeg. If the renderer cannot run, stop and alert: do not post unstyled or unchecked images.
- LOOK at every rendered image (contact sheet) before committing: no overflowing or clipped text, logo present, source line present where needed.
- File names: `YYYY-MM-DD-HHMM-<story|grid|reel>-<slug>.jpg`.

## 5. Hosting
1. Commit the week folder (and `log.md`) to `claude/social-assets`, push, note the commit SHA.
2. Shopify `fileCreate` with `originalSource` = `https://raw.githubusercontent.com/sanodzegg/REM-fit/<commit SHA>/social-media/<week>/<file>`, `filename` = `rem-fit-social-<file>`, `alt` set, `contentType: IMAGE` for images and `FILE` for mp4 (VIDEO fails from an external URL).
3. Query `nodes(ids)` until every file is `READY`; use the `cdn.shopify.com` URL in Buffer. Never give Buffer the GitHub URL.

## 6. Content rules
- Brand: purple #3F2155, gold #F3DFAE, Nunito. Sentence case. No emoji on images. No bows or ribbons. No "first 140 orders" line.
- Every stat or factual tip carries its source on the image and in the caption.
- REM-Fit's own stats (attribution exactly "Based on 105,165 UK sleepers in REM-Fit's Mattress Finder data."): 77% report back pain when shopping for a mattress; 84% want advanced temperature regulation; 72% want motion isolation from a partner; 65.8% sleep on their side at least some of the night. Use no other REM-Fit figure. Reuse each at most once every three weeks.
- Outside facts: only from the NHS, The Sleep Charity, the US National Institutes of Health or a similar public body, checked by web search IN THE SAME RUN, worded as the source words it. No medical claims about REM-Fit products, no "cures", no "clinically proven".
- Quotes: authors dead for 70+ years, or traditional proverbs; check the wording and attribution by web search. If attribution is doubtful, do not use it.
- Humour: original one-liners about sleep and bed. Kind, never about a group of people, nothing about alcohol, health conditions or relationships going wrong.
- Standing promises that may be stated: 100-night trial, 15-year guarantee, free delivery. Awards: Good Housekeeping Sleep Awards 2026 Winner, GHI Approved 2026, Expert Reviews Best Mattress 2026.
- Never call the 5000 Lux Elite "firm" or "extra firm". Never "Made in the UK" for the hybrid range. Pillows and clearance mattresses have no sleep trial.
- Do not repeat a line already in `log.md` within eight weeks.

## 7. Promotion
- `promo.json` lists the current promotion, its approved images and captions. Use only those for promo slots.
- Before using it, check the offer is still live on the store (Shopify: the products, discounts or the home page). If it has ended, or `promo.json` has an `ends` date that has passed, post NO promo: fill those slots with non-promo content and say so in the push.
- New promotional artwork is made with Laurie in chat and then added to `promo.json`. A scheduled run does not invent offer artwork, prices or end dates.

## 8. Record and report
- Append the week to `log.md`: date, slot, type, the line used, source.
- One push notification, five lines at most: week covered, how many posts scheduled per channel, anything skipped and why, anything that needs Laurie.
