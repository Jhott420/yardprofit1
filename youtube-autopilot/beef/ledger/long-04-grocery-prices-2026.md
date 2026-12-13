# Long #4: Grocery Prices 2026: What Went Up, What Went Down (USDA)

- **Link:** https://youtu.be/2YbmNy7hOq4, scheduled for 2026-12-14 00:00Z (Dec 13, 6:00 PM CT)
- **Length:** 7:03 (423.4 s) = part 1 144.13 s + part 2 135.01 s + part 3 144.21 s; blackdetect 0
- **Why this topic:** LONGFORM topics #4/#5 need sources this network blocks, and every number here was already in facts/farm.md and facts/beef.md. "grocery prices" ≈ 198K searches/mo (vidIQ). Title score 95 (vidIQ). We rejected "Why Is Beef Up 24% While Eggs Crashed?" (also 95) because it implies a cause.
- **Thumbnail:** farm/thumbs/long04.jpg, "BEEF +24% / EGGS −63% FROM PEAK", on a clean butcher frame (the first frame we tried had an overlay in it).
- **Scripts:** long-04-p1.txt, p2.txt, p3.txt (≈6,470 chars). Specs: long-04-p{1,2,3}spec.json → `python3 long-04-mk4.py spec.json out.json`.
- **Accuracy edits before voicing:** "biggest increase of any meat" → "far more than pork or poultry"; milk and ice cream compared with "last September" (Oct 2025 is NA); "most crop farms" → "most kinds of crop farms … though not specialty crops".

## Chapters
0:00 hook · 0:18 Ch 1 Still going up? · 1:07 Ch 2 What went down · 2:24 Ch 3 What went up · 4:02 Ch 4 Store vs farm · 4:39 Fruit, vegetables, wheat, meat case · 5:50 Ch 5 What it means for farmers · 6:39 Takeaway

## Production
- Voice: vidIQ voiceover (ElevenLabs is low on credits), voice nPczCjzI2devNBz1zQrb, one scriptLines job for 3 lines (98 credits, 422.14 s).
- B-roll: 8 landscape searches (8 credits). New clip codes are in clips-landscape.md.
- Compose: 3 landscape parts with the voice passed as a URL and captions off: 36 + 34 + 36 credits. Part 2's first try failed with asset_load_timeout on clip Q2 (refunded). We dropped Q2 from the chicken pool (now Q1 L1 L3) and resubmitted.
- Captions: farm/captions.py with words from long-03-words.py (w1 363, w2 351, w3 393 words).
- Join: LONGFORM step 4 with n=3; source line "Source: USDA ERS / BLS".
- **vidIQ credits used: ≈212** (98 voice + 8 b-roll + 106 compose).

## Sources
ERS Food Price Outlook (11/24/2026), ERS Meat Price Spreads retail CSV (BLS), ERS Farm Income Forecast. Every number is in facts/farm.md ("Two-year meat price change", "Fresh fruit", "Wheat", "Farm income", the eggs line) and facts/beef.md (beef FPO, Choice farmers' share 49.6%).
