# Content log

## Week of 6 to 13 December 2026 (built 5 Dec 2026, first run, Sunday to Sunday)
08:00 stories
- Sun 6: stat 77% back pain (Mattress Finder)
- Mon 7: tip "Most adults need 7 to 9 hours of sleep a night" (NHS)
- Tue 8: stat 84% temperature regulation (Mattress Finder)
- Wed 9: tip "Keep it cool. Around 16-18°C is the ideal bedroom temperature" (The Sleep Charity)
- Thu 10: stat 72% motion isolation (Mattress Finder)
- Fri 11: fact "REM stands for rapid eye movement" (US National Institutes of Health)
- Sat 12: stat 65.8% side sleepers (Mattress Finder)
- Sun 13: tip "Same bedtime. Same wake-up time. Even at weekends." (no source shown)

13:00 stories
- Sun 6: "Sunday plans: horizontal."
- Mon 7: quote, Thomas Dekker, The Gull's Hornbook: "Sleep is that golden chain that ties health and our bodies together."
- Tue 8: "Current status: five more minutes."
- Wed 9: fact "You spend about a third of your time asleep." (US National Institutes of Health)
- Thu 10: quote, Shakespeare, Macbeth: "Sleep that knits up the ravell'd sleave of care."
- Fri 11: "Friday night plans: pyjamas by nine."
- Sat 12: Irish proverb: "A good laugh and a long sleep are the best cures in the doctor's book."
- Sun 13: "Out of office. Gone to bed."

19:00 feed
- Sun 6: grid, stat 77% (both)
- Mon 7: promo award (Instagram); Facebook had Laurie's queued gift-tag post
- Tue 8: grid, tip 7 to 9 hours (both)
- Wed 9: reel "What 105,165 UK sleepers told us" 77% / 84% / 72% (both)
- Thu 10: promo unwrap (Facebook); Instagram had Laurie's queued gift-tag post
- Fri 11: grid, Shakespeare quote (both)
- Sat 12: promo pillows (both)
- Sun 13: promo award (Facebook), promo unwrap (Instagram)

18:00 promo stories rotate the four purple designs, placed around Laurie's own queued posts.

## Week of 14 to 20 December 2026 (built 12 Dec 2026, Monday to Sunday)
08:00 stories
- Mon 14: fact "You spend about two hours dreaming each night" (US National Institutes of Health)
- Tue 15: tip "Relax for at least an hour before bed" (NHS)
- Wed 16: tip "Sharing a bed? 5ft wide should be your minimum" (The Sleep Charity)
- Thu 17: fact "REM sleep first occurs about 90 minutes after falling asleep" (US National Institutes of Health)
- Fri 18: tip "Make sure your bedroom is dark and quiet" (NHS)
- Sat 19: fact "At first, babies sleep 16 to 18 hours a day" (US National Institutes of Health)
- Sun 20: tip "No TV or devices right before bed" (NHS)

13:00 stories
- Mon 14: "Top of Monday's list: an early night."
- Tue 15: quote, Coleridge, The Rime of the Ancient Mariner: "Oh sleep! it is a gentle thing, Beloved from pole to pole!"
- Wed 16: "Halfway to the weekend. All the way to bed."
- Thu 17: quote, Thomas Hood, Miss Kilmansegg and Her Precious Leg: "Oh bed! oh bed! delicious bed! That heaven upon earth to the weary head."
- Fri 18: "Weekend forecast: 100% chance of a lie-in."
- Sat 19: quote, Benjamin Franklin, Poor Richard Improved, 1758: "Early to bed, and early to rise, makes a man healthy, wealthy and wise."
- Sun 20: "Dear Father Christmas, more sleep, please."

18:00 stories
- Mon 14, Wed 16, Fri 18, Sun 20: promo, the approved Christmas video (mp4 on the Shopify CDN)
- Tue 15: tip "Quality pillows: replace every two to three years" (The Sleep Charity)
- Thu 17: brand "100-night trial. 15-year guarantee. And free delivery."
- Sat 19: fact "Even a standby light can affect your sleep" (The Sleep Charity)

19:00 feed
- Mon 14: grid, fact two hours dreaming (both)
- Tue 15: grid, tip relax before bed (Facebook); Instagram had Laurie's queued pillows post
- Wed 16: grid, Coleridge quote (Facebook); Instagram had Laurie's queued award post
- Thu 17: grid, Hood quote (both)
- Fri 18: grid, tip dark and quiet (both)
- Sat 19: promo reel, the approved Christmas video with the "award" caption (both)
- Sun 20: grid, "Dear Father Christmas, more sleep, please." (both)

Notes
- No Mattress Finder stats this week: all four ran in the week of 6 December (three-week rule).
- Offer checked live on 12 Dec (announcement bar and home page of the live theme: free luxury pillows worth £99.98).
- Promo stills NOT used. `social-media/promo/` does not exist on this branch and `promo.json` has no `commit`: the four designs are still PNGs on the Shopify CDN only. The cloud run cannot reach cdn.shopify.com to convert them, and the hosting rule forbids giving Buffer a Shopify CDN image URL. Promo ran from the approved video instead (video is allowed on the Shopify CDN). To restore the rotating stills, commit the eight designs as JPEGs under `social-media/promo/` and add `commit` plus the file names to `promo.json`.

## Christmas lifestyle set, 18 to 25 December 2026 (built 18 Dec 2026 in chat with Laurie)
Eight Christmas room photos Laurie supplied (kit/a/x-*.jpg), rendered with `kit/xmas.py` and `kit/xmas_reel.py`. Files in `social-media/xmas-2026/`.
Awareness only: product benefits and Christmas messages, no offer, price or Boxing Day sale mention. Product facts from the live 4000 Ortho Elite and 5000 Lux Elite pages on 18 Dec.

Stories (Facebook at the time shown, Instagram five minutes later)
- Fri 18 16:00: "Give yourself the gift of a great night's sleep." (5000)
- Fri 18 20:30: "All is calm. All is bright." (4000)
- Sat 19 10:30: "Wake up to a better Christmas morning." (4000)
- Sat 19 20:30: "Treat yourself. You've earned a proper night's sleep." (5000)
- Sun 20 10:30: "Support, right to the edge." (5000)
- Sun 20 20:30: reel "gift of sleep" as a video story
- Mon 21 10:30: "Pocket springs that move independently." (4000); 18:00: "5,000 reasons to look forward to bed." (5000)
- Tue 22 10:30: "Like it firm?" (4000); 18:00: "Cool, calm and collected." (5000)
- Wed 23 10:30: "Three reasons to trust your sleep to REM-Fit." (awards); 18:00: "Two more sleeps. Make them good ones."
- Thu 24 10:30: "Not a creature was stirring. That's the idea."; 18:00: "Early night tonight? He only comes when you're asleep."
- Fri 25 10:30: "From all of us at REM-Fit." (Merry Christmas); 18:00: "Sleep in heavenly peace."

19:00 feed
- Mon 21: grid "The gift of a great night's sleep." (awards)
- Tue 22: reel "gift of sleep" (5000 Lux Elite benefits)
- Wed 23: grid "Firm support for long winter nights." (4000)
- Thu 24: reel "'Twas the night before Christmas" (A Visit from St. Nicholas, 1823)
- Fri 25: grid "From all of us at REM-Fit." (Merry Christmas)

Notes
- Existing posts for 18 to 20 December were left in place; these were added around them. 08:00 and 13:00 on 21 to 25 December are free for the weekly build.
- "All is calm, all is bright" and "Sleep in heavenly peace" are from Silent Night (John Freeman Young's 1859 English text).

## Week of 21 to 27 December 2026 (built 19 Dec 2026, Monday to Sunday)
Built around the Christmas lifestyle set above, which already holds 10:30, 18:00 and 19:00 on 21 to 25 December. This build adds 08:00 and 13:00 every day, and 18:00 and 19:00 on Sat 26 and Sun 27.

08:00 stories
- Mon 21: tip "Get out into natural light in the morning" (The Sleep Charity)
- Tue 22: fact "Some people dream in colour, while others only recall dreams in black and white" (US National Institutes of Health)
- Wed 23: tip "Make sure your mattress, pillows and covers are comfortable" (NHS)
- Thu 24: fact "School-age children and teens need about 9.5 hours of sleep each night" (US National Institutes of Health)
- Fri 25: fact "Your brain and body stay remarkably active while you sleep" (US National Institutes of Health)
- Sat 26: tip "Exercise regularly during the day" (NHS), with "A Boxing Day walk counts."
- Sun 27: fact "Dreams are usually most vivid in REM sleep" (US National Institutes of Health)

13:00 stories
- Mon 21: "Longest night of the year. Challenge accepted." (winter solstice Monday 21 December 2026, Royal Museums Greenwich)
- Tue 22: quote, Shakespeare, Henry IV, Part 2: "O sleep, O gentle sleep, Nature's soft nurse…"
- Wed 23: "Last-minute gift idea: an early night."
- Thu 24: quote, Edward Young, Night Thoughts: "Tired Nature's sweet restorer, balmy Sleep!"
- Fri 25: "Today's plan: eat, nap, repeat."
- Sat 26: "Boxing Day dress code: pyjamas."
- Sun 27: "What day is it? Doesn't matter. Back to bed."

18:00 stories
- Mon 21 to Fri 25: Christmas lifestyle set (already scheduled)
- Sat 26: promo, the approved Christmas video
- Sun 27: tip "Aim to keep naps to about 20 minutes" (The Sleep Charity)

19:00 feed
- Mon 21 to Fri 25: Christmas lifestyle set (already scheduled)
- Sat 26: grid, "Boxing Day dress code: pyjamas."
- Sun 27: promo reel, the approved Christmas video with the "pillows" caption. Spare grid rendered in case the reel is refused: fact, dream in colour.

Notes
- No Mattress Finder stats: all four last ran 6 to 12 December (three-week rule).
- Offer checked live on 19 Dec: the live theme (updated 17 Dec) shows "Free Luxury Pillows (worth £99.98)" in the announcement bar and the Christmas gift hero; no end date set and no scheduled discount in Shopify. The storefront itself could not be opened from the cloud run.
- Promo stills still not usable (PNG on the Shopify CDN only, which the cloud run cannot reach). Promo ran from the approved video, uploaded to Buffer from its Shopify CDN URL (came back ready, video/mp4, 1080x1920, 15 s).
- Scheduled 19 Dec: 36 posts (18 Facebook, 18 Instagram), all from commit 2fc15b35b5a77d02814e08dfd60aee0a1b0ea003 via Buffer upload_asset. Buffer listed 66 scheduled posts for the week afterwards, none in error. The spare dream-in-colour grid was not needed and is unused.

## Organic posts made with Laurie in chat, scheduled 22 Dec 2026 (outside the weekly build)

Images in `social-media/xmas-2026/`, commit 033b36c7686e9f9e62c43baa594dd330ed2777e1, via Buffer upload_asset. Square (1080x1080) feed posts and 1080x1920 stories. Laurie approved designs, captions and times.

- Thu 24 Dec: "Happy Christmas, thank you for all your support this year". Feed 16:00 FB / 16:05 IG, story 16:10 FB / 16:15 IG. No link (not promotional).
- Fri 25 Dec: the existing "Merry Christmas from all of us" feed post moved from 19:00/19:05 to 09:00/09:05, at Laurie's request, so the greeting comes before the sale post.
- Fri 25 Dec: "Boxing Day Sale starts today" (15% off all mattresses + 2 free luxury memory foam pillows worth £99.98, ends 30 December). Feed 16:00 FB / 16:05 IG, story 16:10 FB / 16:15 IG, repeat story 20:05 IG only. Facebook refused the 20:00 repeat story (same content within 24 hours); not retried, the 16:10 Facebook story is still live at 20:00.
- Fri 1 Jan 2027: "Happy New Year, here's to better sleep in 2027". Feed 10:00 FB / 10:05 IG, story 10:10 FB / 10:15 IG. No link.

Notes for the next weekly build
- The Boxing Day Sale runs 25 to 30 December. `promo.json` still holds the pre-sale "free pillows" Christmas promo only; the sale artwork has not been added to it. Do not invent sale artwork.
- 1 January 10:00 to 10:15 is taken on both channels. Plan around it; do not add a second New Year greeting that day.

## Promo changed to the Boxing Day Sale, 22 Dec 2026 (with Laurie in chat)

- `promo.json` now describes the Boxing Day Sale (15% off all mattresses + 2 free luxury memory foam pillows worth £99.98, 25 to 30 December). 9 story designs, 9 feed designs (1080x1350) and 4 videos in `social-media/promo/`, commit eceee6c54527da3b0d3bf2b545467a56c9531a0d. The free-pillows Christmas promo file is archived in `social-media/promo-archive/`.
- Laurie's instruction: promo posts state the full sale, never the pillows alone.
- Replaced in Buffer (same slots, same post ids): Sat 26 Dec 18:00/18:05 story, was the "Our Christmas Gift to You" video, now `bds-video-5000.mp4`. Sun 27 Dec 19:00/19:05 reel, was the same video with the free-pillows caption, now `bds-video-all-mattresses.mp4` with the all-mattresses caption.
- Shopify on 22 Dec 16:20: no 15% mattress discount scheduled yet; Laurie told. The build must run `store_check` before using the promo.

## Sale posts for 26 and 28 to 30 Dec scheduled by hand, 23 Dec 2026 (with Laurie in chat)

Laurie asked not to depend on the Saturday build for the sale posts. Scheduled on both channels (Facebook at the time shown, Instagram 5 minutes later), images and videos from `social-media/promo/` at commit eceee6c, captions as in `promo.json`:

- Sat 26 Dec 10:00 feed: 5000-blush (extra sale feed post; the 19:00 pyjamas post stays).
- Mon 28 Dec 18:00 story: tension-4000. 19:00 feed: 3000-silver-angled.
- Tue 29 Dec 18:00 story: 3000-silver-front. 19:00 reel: bds-video-4000.mp4.
- Wed 30 Dec 10:00 feed: 5000-golden, caption starts "Last day." 18:00 story: bds-video-all-mattresses.mp4. 19:00 feed: 4000-sparkle, caption starts "Last day."

For the build on Sat 26 Dec: the 18:00 and 19:00 slots on 28, 29 and 30 December are filled. Build the 08:00 and 13:00 stories for those days and everything from 31 December to 3 January (no promo), around the 1 January 10:00 greeting. The "another run has built it" stop rule does not apply: these are not the 08:00 and 13:00 stories.

## Week of 28 December 2026 to 3 January 2027 (built 26 Dec 2026, Monday to Sunday)
Built around the hand-scheduled Boxing Day Sale posts (18:00 and 19:00 on 28, 29 and 30 December, plus 10:00 on 30 December) and Laurie's New Year greeting (1 January 10:00 to 10:15). This build adds 08:00 and 13:00 every day, and 18:00 and 19:00 from Thu 31 December to Sun 3 January.

08:00 stories
- Mon 28: fact "Sleep plays a housekeeping role that removes toxins in your brain that build up while you are awake" (US National Institutes of Health)
- Tue 29: tip "Do not eat a big meal late at night" (NHS)
- Wed 30: tip "Only go to bed when you're sleepy" (NHS)
- Thu 31: fact "Melatonin, a hormone released by the pineal gland, helps you feel sleepy when it gets dark" (US National Institutes of Health)
- Fri 1: tip "Keep a sleep diary for two weeks" (The Sleep Charity)
- Sat 2: stat 84% temperature regulation (Mattress Finder)
- Sun 3: stat 65.8% side sleepers (Mattress Finder)

13:00 stories
- Mon 28: "Leftovers for lunch. Nap for pudding."
- Tue 29: quote, Sir Philip Sidney, Astrophel and Stella, sonnet 39: "Come Sleep! O Sleep, the certain knot of peace" (modern spelling)
- Wed 30: "The year is nearly over. The lie-in is not."
- Thu 31: quote, Shakespeare, The Tempest, Act 4 Scene 1: "We are such stuff as dreams are made on, and our little life is rounded with a sleep."
- Fri 1: "Resolution number one: more sleep."
- Sat 2: "New year. Same favourite place: bed."
- Sun 3: "Alarms are back tomorrow. Early night tonight."

18:00 stories
- Mon 28 to Wed 30: Boxing Day Sale (already scheduled by hand)
- Thu 31: "Up till midnight? Tomorrow's lie-in is approved."
- Fri 1: fact "Without sleep, you can't form or maintain the pathways in your brain that let you learn and create new memories" (US National Institutes of Health)
- Sat 2: fact "Caffeine counteracts sleepiness by blocking the actions of adenosine" (US National Institutes of Health)
- Sun 3: tip "Ensure that bedroom clocks are not visible" (The Sleep Charity)

19:00 feed
- Mon 28 to Wed 30: Boxing Day Sale (already scheduled by hand)
- Thu 31: grid, Tempest quote
- Fri 1: grid, "Resolution number one: more sleep."
- Sat 2: grid, stat 84% (Mattress Finder)
- Sun 3: grid, fact "You cycle through non-REM and REM sleep several times during a typical night" (US National Institutes of Health)

Notes
- Sources opened on 26 Dec: nhs.uk/conditions/insomnia; NINDS "Brain Basics: Understanding Sleep"; The Sleep Charity sleep hygiene and sleep diary pages; Folger Shakespeare (The Tempest 4.1); Representative Poetry Online (Sidney, 1599 spelling).
- Not used: "A ruffled mind makes a restless pillow" (Charlotte Brontë, The Professor). The sentence could not be found in the chapters checked, so the attribution counts as doubtful.
- Mattress Finder stats: 84% last ran 9 Dec and 65.8% on 12 Dec, both more than three weeks before their new dates. 77% and 72% not used this week.
- Store check on 26 Dec: the sale is live. All three hybrid mattresses are priced 15% below their compare-at prices (for example 5000 Lux Elite UK Double £679.99 against £799.99), matching `expected_sale` in promo.json. This build schedules no promo of its own: the sale slots to 30 December were already filled by hand, and promo.json has nothing confirmed from 31 December.
- Scheduled 26 Dec: 44 posts (22 Facebook, 22 Instagram), all images from commit 8af449d1555b6ce76eca89447267cf00b2fd4f2c via Buffer upload_asset (22 assets, all ready, image/jpeg, right pixel sizes). No create was refused. Buffer listed 62 scheduled posts for 28 Dec to 3 Jan afterwards (these 44 plus the 18 hand-scheduled ones), none in error, only the two REM-Fit channels, no two posts on a channel in the same minute.
- No promo is scheduled from 31 December: 18:00 and 19:00 on 31 Dec to 3 Jan carry non-promo content. A new promotion needs adding to promo.json before the build on Sat 2 Jan if one should run in the week of 4 January.

## Promo changed to the Winter Sale, and 31 Dec to 3 Jan scheduled by hand, 28 Dec 2026 (with Laurie in chat)

- `promo.json` now describes the Winter Sale: 10% off all hybrid mattresses, from Thu 31 December, no end date (never state one). 6 story designs, 6 feed designs (1080x1350) and the 22.5 s film in `social-media/promo/` (`ws-*`), commit 3c5a997d5dd1bb9e90365d624b8b60db40302d33. The Boxing Day Sale file is archived at `social-media/promo-archive/2026-12-boxing-day-sale.json`; the Boxing Day posts already in Buffer to 30 December are untouched.
- Laurie approved the artwork and film on 28 Dec. The film is silent and opens on the complete advert (his note: videos must start with the message and a product on screen, because the first frame is the thumbnail).
- Captions say "our award-winning hybrid range"; the 4000 and 3000 are not called award-winning on their own. No pillows in this sale as far as is confirmed.
- Scheduled on both channels (Facebook at the time shown, Instagram 5 minutes later), all returned status scheduled, in ADDITION to the non-promo posts the 26 Dec build made for those days (none of those was changed):
  - Thu 31 Dec: 10:00 feed = all ("The Winter Sale starts today: ..."); 10:10 story = film; 16:00 story = 5000.
  - Fri 1 Jan: 12:00 story = all; 15:00 feed = 4000.
  - Sat 2 Jan: 10:00 reel = film; 16:00 story = 3000.
  - Sun 3 Jan: 10:00 feed = natural-lux; 16:00 story = pocket-1000.
- Not confirmed on 28 Dec: the time on 31 December when the prices change on the store. The first sale post is at 10:00.

For the build on Sat 2 Jan (week of Mon 4 to Sun 10 January): run `store_check` in promo.json. If the Winter Sale is live, use it in the 18:00 story every day and in three of the 19:00 feed slots, as `schedule_guidance` says. If it is not live, schedule no promo and say so in the push.

## Week of 4 to 10 January 2027 (built 2 Jan 2027, Monday to Sunday)
Buffer held nothing for 4 to 10 January before this build. Winter Sale promo runs in the 18:00 story every day and in three 19:00 feed slots.

08:00 stories
- Mon 4: tip "Do not sleep in after a bad night's sleep. Stick to your regular sleeping hours instead." (NHS)
- Tue 5: fact "Your body's biological clock is based on a 24-hour day" (US National Institutes of Health)
- Wed 6: stat 77% back pain (Mattress Finder)
- Thu 7: tip "Your bedroom shouldn't be your office, gym or playroom" (The Sleep Charity)
- Fri 8: fact "Stage 3 non-REM sleep is the period of deep sleep that you need to feel refreshed in the morning" (US National Institutes of Health)
- Sat 9: fact "Genes may play a significant role in how much sleep we need" (US National Institutes of Health)
- Sun 10: stat 72% motion isolation (Mattress Finder)

13:00 stories
- Mon 4: "Back to work today. Back to bed tonight."
- Tue 5: quote, Shakespeare, Romeo and Juliet: "Sleep dwell upon thine eyes, peace in thy breast."
- Wed 6: "Decorations down. Duvet stays."
- Thu 7: quote, Shakespeare, Julius Caesar: "Enjoy the honey-heavy dew of slumber."
- Fri 8: "Tonight's big plan: fresh sheets."
- Sat 9: "Cold outside. Warm in bed. Easy choice."
- Sun 10: quote, Keats, Endymion: "…a sleep full of sweet dreams, and health, and quiet breathing."

18:00 stories (Winter Sale, designs from promo.json)
- Mon 4: 5000. Tue 5: all. Wed 6: 4000. Thu 7: natural-lux. Fri 8: pocket-1000. Sat 9: 3000. Sun 10: the film (ws-video-all-hybrids.mp4) as a story.

19:00 feed
- Mon 4: grid, "Back to work today. Back to bed tonight."
- Tue 5: promo grid, Winter Sale 3000
- Wed 6: grid, stat 77% (Mattress Finder)
- Thu 7: promo reel, the Winter Sale film
- Fri 8: grid, fact stage 3 deep sleep (US National Institutes of Health)
- Sat 9: promo grid, Winter Sale 5000
- Sun 10: grid, Keats quote

Notes
- Sources opened on 2 Jan: nhs.uk/conditions/insomnia (reviewed 19 March 2024); NINDS "Brain Basics: Understanding Sleep" (reviewed 25 February 2025; the page says "based on a 24-hour day", not "roughly"); The Sleep Charity sleep environment page; shakespeare.mit.edu (Julius Caesar, Act 2 Scene 1, Brutus; the line ends with a colon in the text); Folger Shakespeare (Romeo and Juliet, Romeo); poets.org (Endymion, Book I, lines 4 and 5, quoted from mid-line with a leading ellipsis).
- Mattress Finder stats: 77% last ran 6 Dec (and in the 9 Dec reel), 72% on 10 Dec, both more than three weeks ago. 84% and 65.8% ran 2 and 3 Jan and are not used.
- Store check on 2 Jan: the Winter Sale is live. All three foam hybrids are priced 10% below their compare-at prices and match `expected_sale` in promo.json exactly (5000 Lux Elite UK Double £719.99 against £799.99, UK King £764.99 against £849.99; 4000 Ortho Elite £584.99 and £629.99; 3000 Supreme £494.99 and £539.99).
- Promo rotation: Sun 3 Jan ran natural-lux (feed) and pocket-1000 (story), so Mon 4 uses 5000. No day has the same design as story and feed.
- Scheduled 2 Jan: 56 posts (28 Facebook, 28 Instagram), four a day on each channel. Weekly images from commit 0e15a6b37ddd946b2ac591ae989d9819ba07809f, promo images and the film from commit 3c5a997d5dd1bb9e90365d624b8b60db40302d33, all via Buffer upload_asset (27 assets, all ready: 26 image/jpeg at the right pixel sizes, 1 video/mp4 1080x1920, 22.5 s). No create was refused. Buffer listed 56 scheduled posts on the two REM-Fit channels for 4 to 10 January afterwards, none in error, no two posts on a channel in the same minute, no Shopify CDN image.
- Buffer reported no failed REM-Fit posts for 28 Dec to 2 Jan when checked on 2 Jan at 11:20.
