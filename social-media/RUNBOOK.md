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
  - Stagger the two channels: Facebook at the slot time, Instagram 5 minutes later (08:05, 13:05, 18:05, 19:05). Never two Instagram posts in the same minute.
  - Facebook: `metadata {"facebook":{"type":"story"|"post"|"reel"}}`.
  - Instagram story: `{"instagram":{"type":"story","shouldShareToFeed":false,"link":"https://www.rem-fit.co.uk"}}`.
  - Instagram feed: `{"instagram":{"type":"post"|"reel","shouldShareToFeed":true}}`.
  - Media is attached by Buffer asset id, not by URL (changed 18 Dec 2026: `create_post` no longer takes a media URL). First `upload_asset` with `organizationId` and `url` = the raw GitHub URL (section 5); it returns an `id` and `status`. If the status is `processing`, check `list_assets` until it is `ready`. Then attach: images `[{"image":{"id":<asset id>,"metadata":{"altText":...}}}]`, video `[{"video":{"id":<asset id>,"metadata":{"title":...}}}]`. One upload serves both channels and any number of posts: reuse the id.
  - Stories carry no caption. Feed captions end "rem-fit.co.uk" on Facebook and "Link in bio." on Instagram.
- BEFORE scheduling, `list_posts` (status draft + scheduled, both channels) for the week. Laurie also queues posts by hand. Plan around what is already there: never delete, move or edit a post this runbook did not create in the same run.
- Facebook refuses the same image twice within about a day ("already got this one scheduled"). If a create is refused for that reason, do not retry and do not work round it: the slot is already covered or use a different design.
- Instagram "There is an issue with the media included": the fetch of the image failed on Meta's side. With JPEGs uploaded to Buffer from raw GitHub this should be rare. The daily check retries it once with the same asset id (if the asset is gone, upload it again from the same raw GitHub URL); a second failure is reported, not retried again.
- Do not put the same promo design in a story and a feed post on the same day.

## 4. Making the images
- Clone `https://github.com/sanodzegg/REM-fit`, branch `claude/social-assets` (this branch only; NEVER commit to `master`, which is the live Shopify theme).
- `python3 social-media/kit/build.py <plan.json> <outdir>` renders stories (1080x1920) and grids (1080x1350). Templates: `stat`, `photo`, `quote`, `dark`. See the docstring and `2026-12-06/plan.json` for a worked example.
- `python3 social-media/kit/reel.py <reel.json> <out.mp4>` renders a stats reel (see `2026-12-06/reel.json`). Add `stills` first and look at the frames.
- Needs Python Playwright and `/usr/bin/google-chrome`, and ffmpeg. If the renderer cannot run, stop and alert: do not post unstyled or unchecked images.
- LOOK at every rendered image (contact sheet) before committing: no overflowing or clipped text, logo present, source line present where needed.
- File names: `YYYY-MM-DD-HHMM-<story|grid|reel>-<slug>.jpg`.

## 5. Hosting
WHY THIS IS THE WAY IT IS (8 Dec 2026): the Shopify CDN negotiates image format on the `Accept` header (`Vary: Accept`) and serves AVIF or WebP to any fetcher that advertises them, whatever the file extension says. Buffer hands Instagram the URL rather than the bytes, and Instagram's publishing API accepts JPEG only, so Instagram posts fed from the Shopify CDN failed at random with "There is an issue with the media included". Facebook's fetcher copes, which is why only Instagram broke. Raw GitHub serves the committed bytes with `image/jpeg` whatever the Accept header, so it is the image host for BOTH channels. Do not move images back to the Shopify CDN.

UPDATE (18 Dec 2026): Buffer now takes media as an uploaded asset rather than a URL on the post. `upload_asset` fetches the file once from the URL you give it and Buffer keeps its own copy, which is what the networks receive. Raw GitHub is still the source for that upload, for images AND video: both a JPEG and an mp4 uploaded from a raw GitHub URL came back `ready` on 18 Dec and scheduled on both channels. The Shopify `fileCreate` step for video is no longer needed. Everything else here still holds: JPEG only, pin to the commit SHA, and do not use a Shopify CDN URL as the upload source for an image (Buffer's fetch could be served AVIF or WebP). Not yet confirmed at the time of writing: that posts built this way publish cleanly on Instagram. The first ones are due 18 Dec 16:05; if the daily check sees media errors on them, say so in the report.

1. Every image is a baseline JPEG (`build.py` already writes JPEG at quality 92), sRGB, under 8 MB, 1080x1920 for stories and 1080x1350 for grids. Never a PNG. If a design arrives as PNG (Claude Design exports are PNG), convert it to JPEG with Pillow (`Image.open(p).convert("RGB").save(out, "JPEG", quality=92)`) and commit the JPEG.
2. Commit the week folder (and `log.md`) to `claude/social-assets`, push, note the full commit SHA.
3. Source URL for the Buffer upload, images and video alike: `https://raw.githubusercontent.com/sanodzegg/REM-fit/<commit SHA>/social-media/<week>/<file>` (pin to the SHA, never to the branch name, so the file uploaded is exactly the one committed and checked). Promo images are at `social-media/promo/<name>.jpg`; `promo.json` gives the names.
4. Upload each file to Buffer once with `upload_asset` (section 3) and keep the returned asset id for every post that uses it. Video (mp4): same route, no Shopify step. Keep reels small (the 18 Dec reels were about 4 MB at `crf 24`). If a reel fails on Instagram with a media error, retry it once; if it fails again, report it rather than re-encoding. A promo video that exists only on the Shopify CDN (`promo.json` `cdn` + `url`): try `upload_asset` with that URL (untested as of 18 Dec; video is not format-negotiated, so it should be served as mp4). If Buffer refuses it, report it rather than posting without the video.
5. Before uploading, open one of the raw GitHub image URLs and check it returns HTTP 200 with `Content-Type: image/jpeg`, and check each `upload_asset` result reports `mimeType: image/jpeg` (or `video/mp4`) and the expected width and height. If GitHub is refusing (403, 429, 404 on a fresh commit), wait two minutes and check again; if it still fails, send the ALERT and stop rather than falling back to the Shopify CDN for images.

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
- `promo.json` lists the current promotion, its approved images and captions. Use only those for promo slots. The images are JPEGs committed under `social-media/promo/` and are referenced by raw GitHub URL pinned to the commit in `promo.json` (`commit`), exactly like the weekly images.
- Before using it, check the offer is still live on the store (Shopify: the products, discounts or the home page). If it has ended, or `promo.json` has an `ends` date that has passed, post NO promo: fill those slots with non-promo content and say so in the push.
- `promo.json` may also carry `videos` (mp4s in `social-media/promo/`, same commit), `store_check` (what counts as the offer being live), `wording_rules` and `schedule_guidance`. Follow them. Upload promo videos with `upload_asset` from the raw GitHub URL like any reel.
- New promotional artwork is made with Laurie in chat and then added to `promo.json`. A scheduled run does not invent offer artwork, prices or end dates.

## 8. Record and report
- Append the week to `log.md`: date, slot, type, the line used, source.
- One push notification, five lines at most: week covered, how many posts scheduled per channel, anything skipped and why, anything that needs Laurie.
