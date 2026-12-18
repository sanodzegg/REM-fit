# REM-Fit social media assets

Working files for the always-on Facebook and Instagram schedule. Nothing here is part of the Shopify theme;
this folder lives only on the `claude/social-assets` branch.

- `kit/build.py` renders story (1080x1920) and grid (1080x1350) images from a `plan.json`.
- `kit/reel.py` renders an animated stats reel from a `reel.json`.
- `kit/xmas.py` overlays a message on a lifestyle photo (crop in fractions of the photo); `kit/xmas_reel.py` makes a slow-moving photo reel. See `xmas-2026/`.
- `kit/a/` holds the brand font, logo, product cut-outs, award logos and lifestyle photos.
- One dated folder per week (the Sunday it starts) holds that week's plan and rendered files.

Flow: render JPEGs -> commit here -> schedule in Buffer with the raw GitHub URL pinned to the commit (images). Video only: Shopify `fileCreate` from the raw GitHub URL -> Shopify CDN URL in Buffer. See RUNBOOK section 5 for why.

Rules: purple #3F2155, gold #F3DFAE, Nunito. British English, sentence case. Every stat carries its source.
No bows or ribbons. Never describe the 5000 Lux Elite as firm.
