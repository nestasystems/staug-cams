# Watch St. Augustine — website pages

Everything for watchstaugustine.com besides the camera feed (which is the rest of this repo).

## What's here
- `pages/` — an exact copy of the code inside each live page's GoHighLevel Custom Code element (snapshot taken 2026-12-09 from the live site). **This folder is the source of truth.** To change a page, edit the file here, then paste the whole file into that page's Custom Code element.
- `pages/nights-of-lights/` — extra files for the Nights of Lights page: the latest head tracking code (SEO + schema), the GoHighLevel setup sheet, and a full-page preview.
- `assets/nights-of-lights-og.jpg` — share image for the Nights of Lights page.
- `tools/nights-of-lights-builder/` — generator for the Nights of Lights page (`python3 build.py`).
- `PAGE-SEO.txt` — page title, meta description (≤155 chars) and keywords for each page, to paste into the builder's SEO boxes.
- `assets/badge.png` — the "Recommended on Watch St. Augustine" badge. Must live at https://watchstaugustine.com/badge.png
- `cards/` — print-ready leave-behind card (front = page 1, back = page 2) and its source.
- `tools/build.py` — the original generator for pages 2–7. ⚠️ **Out of date:** the live pages were edited after it was last run (for example, the Restaurants page now lists 27 places, and it still offers the retired St. George Street camera). Running it will overwrite the current pages with older versions. Don't run it until it's brought up to date.
- `business-snippets.txt` — badge code + live-cam link to give each business.

## Page addresses (GoHighLevel funnel "Watch St. Augustine")
| File | Address |
|---|---|
| 1-home-page.html | https://watchstaugustine.com/ |
| 2-restaurants.html | https://watchstaugustine.com/restaurants |
| 3-about.html | https://watchstaugustine.com/about |
| 4-restaurant-ice-plant.html | https://watchstaugustine.com/ice-plant |
| 5-restaurant-17-king.html | https://watchstaugustine.com/17-king |
| 6-restaurant-the-floridian.html | https://watchstaugustine.com/the-floridian |
| 7-restaurant-la-nouvelle.html | https://watchstaugustine.com/la-nouvelle |
| 8-nights-of-lights.html | https://watchstaugustine.com/nights-of-lights |

No trailing slashes. GoHighLevel doesn't support nested paths, so restaurant pages sit at the top level.

## Adding a restaurant
1. Add a dict to `RESTAURANTS` in `tools/build.py` (copy an existing one). Facts from the restaurant's own site; the story in Matt and Malena's words.
2. `python3 tools/build.py` — writes to `pages/` next to the script.
3. Create a new funnel step in GoHighLevel with the slug as its path, paste the page in, fill the SEO boxes.
4. Copy the regenerated Restaurants page in too (it lists every pick).

## The plan, in short
List first, then visit. Pages are free, no ads, no commissions. Malena visits each owner to tell them they made the list, hands them a card, collects two photos and a sentence, and books a 90-day follow-up with a traffic report. Working docs (visit checklist, tracker, report template) are in the Google Drive folder "Watch St. Augustine - Local Picks".

## Change log
- **2026-12-09** — Snapshot of all 8 live pages saved to `pages/`. Added the Nights of Lights page. Homepage: Nights of Lights menu link, footer link and seasonal banner (hides itself after Jan 18, 2027); St. George Street camera removed (it became a paid camera).
