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
