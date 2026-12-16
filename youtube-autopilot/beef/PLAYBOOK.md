# The Farm Ledger (formerly The Cattle Ledger) — Shorts playbook (vidIQ real-footage format)

Each Short is about 35–45 s, vertical, with real stock footage, one narrator, and big number overlays.

1. **Topic.** Take the next unposted line from `facts/beef.md`: the NEXT UP list first, then the Queue. When the queue is empty, pick a new cattle-economics question.
2. **Facts.** Use only numbers in `facts/beef.md`. If a topic needs a new number (carcass yield, feed cost, auction fees), find it on a primary source (USDA ERS/AMS, university extension), add it to the sheet with its link, then use it. Round honestly and say "about".
3. **Script (FORMAT, from Nov 13, based on the views data).** The target is **35–45 seconds of audio, about 500–650 characters.** From Nov 10–12, the 20–30 s Shorts got 0–3 views each, while the 40–50 s ones got 7–17. Almost all views came from YouTube search (73) and related videos (22). Shorts-feed traffic was 0.
   - Open with the surprising number in the first sentence, and show it on the first frame.
   - Then 3–4 beats that fully answer the question a searcher typed.
   - Then one payoff line, then "Follow The Cattle Ledger."
   - Write numbers as spoken words where TTS could misread them.
   - Cut every 2–3 s.
   - **Title = a plain search question** people type ("How Much Does It Cost to Raise a Cow?"), under about 60 characters, 1 emoji at the end, then #shorts. No number-only headlines (e.g., "Hay Just Jumped 20%" got 0 views). Repeat the question as the first line of the description.
   - **Schedule (from Nov 15, user's request):** both daily Shorts are made earlier (1:56 PM and 3:56 PM Central) and go live together at **6:00 PM Central**. upload.js uploads them private with `publishAt` set to the next 6 PM Central, and queues the question comment until the video is public. Set `"publishNow": true` in meta.json only to post immediately.
4. **Voice (from Nov 23): ElevenLabs, not vidIQ.** Use the user's ElevenLabs account and the same Brian voice, so nothing sounds different:
   1. `creative_create_flow` (or reuse flow 1pxNokNFrsmkCauCwihr), then `creative_generate_speech` with voice_id `nPczCjzI2devNBz1zQrb`, model_id `eleven_v4`, **generations_count 1**, and the script as the prompt (numbers written as spoken words). It costs about 1 ElevenLabs credit per character (≈1¢ per 100 characters) and 0 vidIQ credits. Never call it twice to retry; poll `creative_get_flow_run_status` until all_completed.
   2. The audio `url` is **signed and expires in about 2–3 h**, so pass it to `vidiq_compose` in the same run. If it has expired, call `creative_get_flow_run_status` again for a fresh link (no charge). The container CANNOT download from elevenlabsusercontent.com (the proxy blocks it); vidIQ can.
   3. Check the numbers with `creative_transcribe_audio` on the same flow (connect_from = the speech node_id, no upload needed; 0 credits). Save the `words` array from the result to `words.json` with the Write tool (the words_download_url can't be fetched from here). Use the word start times for the scene cuts AND the overlay timings, instead of silencedetect. Silence-based times drifted about 4 s behind in #26 and cost a 9-credit re-render.
   5. **Captions (required with ElevenLabs audio):** vidIQ only auto-captions its OWN voiceovers, so compose gives no captions. After compose, download the video from assets.vidiq.com and run `python3 farm/captions.py in.mp4 words.json out.mp4` (0 credits). It burns word-by-word captions in the lower third with the spoken word in yellow, the old look. Upload `out.mp4`. For a long video, caption each part before joining (or pass `--offset <earlier parts' length>`).
   4. Fallback only if ElevenLabs fails (connector error or out of credits): `vidiq_voiceover_generate`, Brian, 28 vidIQ credits per 1,000 characters. **Nov 27: the ElevenLabs free plan ran out (10,000 credits/month; 233 left, and a Short needs ~550).** Until it renews, or the user upgrades, use vidIQ voice. vidIQ captions its own voice. To check the numbers without ElevenLabs, read the vidIQ captions in frames at each number. They sit at about 76% of the frame height (crop y≈1380–1580). vidIQ hides any caption phrase whose number ALSO appears in a label anywhere in the video (seen in #33 and #35, even when the label shows later). So with vidIQ voice only the numbers that have no matching label can be checked from the captions. Write every number as plain words in the script, and say in the ledger which numbers were checked and which were not. ElevenLabs transcription only accepts audio (not mp4).
   End every script with the subscriber-plan line: "Subscribe. Next: <next topic>." (see Subscriber plan) Cost: 28 credits per 1,000 characters. Download the MP3 and transcribe it (`bin/transcribe.js`) to check every number is spoken correctly. If bin/transcribe.js or its Gemini key is missing (after a container reset), use ElevenLabs `creative_transcribe_audio` instead (attach the MP3 URL to a flow with `creative_attach_reference_file`, then transcribe). Avoid symbols such as ≠ and most emoji (📉 renders as a box; 😳 renders fine) in captions. Use `ffmpeg silencedetect` to get the beat timings.
5. **Stock footage note (Nov 11):** vidIQ renamed `vidiq_generate_broll` to `vidiq_find_broll`. Use whichever exists. If neither does, reuse the HD clip URLs from earlier packages in beef/ledger/.
5b. **AI shot (optional).** For a strong opening, `vidiq_generate_video` (minimax-h3, 768p, 9:16, 6 s) costs **80 credits**. Use at most one per Short, and only when the credit balance is over 800. Otherwise use only stock footage. When an AI shot is used, set `"synthetic": true` in meta.json so YouTube shows its AI-content label.
6. **Footage.** `vidiq_generate_broll` (portrait, 1 credit per search). Only use clips whose MP4 link is `hd_720_*` or `hd_1080_*`; the `360_640` links look blurry. Pexels is blocked from the container, so pass the URLs straight to compose.
7. **Compose.** (Nov 21) vidIQ now adds word-by-word captions from the voiceover automatically and drops any text overlay that repeats the narration, so make overlays numbers or labels, and check the contact sheet for an overlay left without its partner.
    `vidiq_compose` (vertical). Cut scenes on the voice pauses. Put the big number at the top (y≈0.14, about 80–110 px, heavy weight, black stroke), and keep a source footer for the whole video. Cost: 1 credit per 4 s.
8. **Check.** Download the render, make a contact sheet of frames, and look at it.
9. **Upload.** `node beef/upload.js <agentDir> short.mp4 meta.json`. Title: "<Search question> <emoji> #shorts" (see step 3). In the description, give the source numbers and credit the Pexels photographers. Tags must stay under 500 characters. upload.js automatically puts `#shorts #fyp #cattle #beef #ranching #thecattleledger` first in the description hashtags, and caps them at 12. The script posts a pinned-style question comment.
10. **Record.** Strike the item in the queue, with its video id.

A Short now uses about 10–15 vidIQ credits (compose ~10 + b-roll searches; the voice is on ElevenLabs, about 5¢ per Short), plus 80 if it has an AI shot.

9b. Also write a production package (script, scene table, captions, CapCut iPhone steps, title, description, hashtags) to `beef/ledger/NN-slug.md`, like `01-one-cow-worth.md`.

## What works in this niche (vidIQ outliers, Nov 10 2026)
- **Consumer price shock with a $ in the title.** "$219 for a ribeye?" got 1.1M views; "Is Costco's $120 Steak Worth It?" 735K; "Would you still buy Walmart beef⁉️" 740K.
- **Ranch money, told as curiosity.** Pirtle Farms (13K subs): "How farmers make money raising calves‼️🤯" got 62K; "How one bull can make CRAZY money 💰😱" 26K (96× its channel average); "Why so many ranchers don't eat their own beef 😳" 52K.
- **Cattle-market news.** Beef import and cattle-price news Shorts from Aug–Sep 2026 got 355K–1.5M views. Only cover news when a reputable source is cited.
- **Real people and real footage beat stock.** Most top Shorts are first-person farm footage. Use the user's own clips whenever they send them.
- **Titles:** a dollar amount or curiosity gap + a question + 1–2 emojis. Keep the title under about 60 characters, and put " | The Cattle Ledger" only if it still fits.

## Topic rule (Nov 21 views check)
"How much is/does <a specific thing> cost/weigh/sell for" Shorts got 1,270–1,500 views each: cow cost, raise a cow, heifer, beef from a cow, steak per lb. Trend questions got 63–227: "Are cattle prices going up or down?", "Are beef prices going up?", "How much do ranchers make?". Pick price-of-a-thing topics first, and use trend topics only once nothing else is queued.

## Weekly long video: now an original 6–8 min explainer (from Nov 23)
See beef/LONGFORM.md. It replaces the free compilation described below, which is kept only for reference.

## (old) Weekly compilation (from Nov 15, user's request)
Every Sunday at 4:26 PM Central, a scheduled task runs beef/weekly.js. It stitches that week's Shorts into one 16:9 "Cattle Ledger Weekly" video and uploads it scheduled for 6:00 PM Central. Each Short is centered on a blurred background with its chapter number and title beside it, and the video gets a 4 s intro card, YouTube chapters, a thumbnail and a sources list. It costs **0 vidIQ credits**. The user asked for a daily long video, but a 6–8 min original costs about 250–300 credits, far more than the plan allows, so they chose the free weekly compilation. Used Shorts are tracked in <agentDir>/state/weekly-used.json.

## SEO pass (every 2 days, from Nov 15, user's request)
A scheduled task at 7:41 PM Central (odd-numbered days) runs `beef/seo.js report`, writes a small plan and runs `beef/seo.js apply`. It uses only the free YouTube APIs. Built-in limits:
- at most 3 title changes per run, and never on a video with ≥300 views in 48 h
- question first lines are added above the description, never replacing the sourced facts
- personal and unlisted videos are never touched
Every change is logged to <agentDir>/state/seo-log.json, and plans are saved in beef/seo/.

## The Farm Ledger (from Nov 23, user's request)
On Nov 22 the channel briefly became "Fact Goblin" (brain rot facts). No Fact Goblin Short was ever made. On Nov 23 the user switched back after a competition scan showed brain rot facts are saturated (the typical top-25 Short has 700K–1.5M views), while farm-money questions have big demand and weak competition (see facts/farm.md). The channel becomes **The Farm Ledger**: the same format and rules as the cattle Shorts, with a wider topic list (goats, horses, chickens, eggs, bees, farmer income).
- Each day, make one cattle Short (facts/beef.md queue) and one new-animal Short (facts/farm.md).
- meta.json for every Short: `"coreTags": ["#shorts","#fyp","#farming","#homestead","#thefarmledger"]`, `"extraTags": ["#ranching","#agriculture"]`. Playlist PLLsReRoslZUY, now renamed "The Farm Ledger: Farm & Ranch Money, Explained", is the default.
- Subscribe ending: "Subscribe to The Farm Ledger. Next: <next topic>."
- Every number still comes from USDA or university extension data, recorded with its link before use.

## Titles get #fyp (Nov 23, user's request)
Every title ends with "#shorts #fyp" (long videos end with "#fyp"). upload.js adds it automatically. All existing public videos were retitled on Nov 23, and the changes are logged in <agentDir>/state/seo-log.json.

## Thumbnails (from Nov 23, user's request)
Every Short gets a branded custom thumbnail, made for 0 vidIQ credits:
`node farm/thumbs.js spec.json outDir`, where spec.json is `[{"id":"thumb","big":"$1,752","sub":"TO KEEP 1 COW FOR A YEAR","q":"<title question>","emoji":"🐄"}]`. Use the hook number from the first caption and the title question; for a negative number, add `"color":"#FF6B5B"`. Look at the image, then put `"thumbnail": "<outDir>/thumb.jpg"` in meta.json so upload.js sets it. The style is a dark-green field, a yellow "THE FARM LEDGER" tag, a huge yellow number with a black outline, a white label box, a big emoji and the question in white. The thumbnails for the existing Shorts are in farm/thumbs/.

## Sources reachable from this environment (Nov 25)
Only www.ers.usda.gov works (USDA AMS, MyMarketNews, ESMIS and university extension sites are blocked by the network proxy). For new topics, use ERS: Meat Price Spreads, Livestock & Meat Domestic Data, Commodity Costs and Returns, and the **Food Price Outlook** summary (eggs, beef, pork, poultry, dairy, farm-level prices; updated monthly). Fetch the page with curl and record each number with its link in facts/*.md before scripting. If a sentence on the page looks garbled (e.g. mismatched months), don't use it.

## Subscriber plan (from Nov 19, user's request: "do all the above")
About 10,000 views brought about 10 subscribers (about 1 per 1,000). Viewers get their answer and leave, so every Short now gives them a reason to come back:
1. **Ending = a promise.** Replace "Follow The Cattle Ledger for the truth behind the beef business." with "Subscribe. Next: <next topic as a question>." The next topic is the next "(next)" item in facts/beef.md NEXT UP, so the promise is kept by the next run. Show the same line as the last caption ("SUBSCRIBE / NEXT: ..."). If the next topic is blocked (no source yet), name the first item after it that isn't blocked.
2. **Series.** Each new Short continues a top performer. Put "Part N" in the first caption and the description (e.g. "Part 2 of How Much Does It Cost to Raise a Cow?"), and link the earlier part in the description as https://youtube.com/shorts/<id>. **The title stays a plain search question**, because search is where our views come from.
3. **Pinned question comment** on every Short (upload.js already does this).
4. **Comment replies** (vidIQ vidiq_reply_to_comment, 1 credit each): on each production run, check new viewer comments (vidiq_video_comments, channel, order=time, 5 credits, only if the balance is over 60). Reply to real questions or corrections in 1–2 friendly sentences that cite only facts/beef.md numbers. Never argue, and skip spam or insults. Log each reply in beef/comments.md. Needs vidIQ's comment permission; if canReply is false, skip and tell the user.
5. **Related video** (user does this in YouTube Studio): set each popular Short's "Related video" to the latest Sunday weekly video.
6. **Real footage:** if the user sends their own cattle or sale-barn clips, use them as the first shot.

## Change log
- **Nov 21:** Views check. 12,075 views and 21 subscribers. Daily views went 5,121 (Nov 13) → 2,415 → 2,126 → 521 → 241 → 69 (Nov 18), mostly from the Shorts feed (9,283 views Nov 13–15, 639 Nov 16–21) plus the 4-day upload gap. Retention is fine (66–121%). Added the topic rule above.
- **Nov 21:** YouTube login restored with a fresh sign-in (`node beef/signin.js <agentDir> url`, then `code <localhost URL>`). Shorts and SEO tasks turned back on. Posted the missed question comments on #21 and #22.
- **Nov 19:** Added the subscriber plan (promise endings, series parts, comment replies). Queue reordered as series follow-ups (Q → S → T).
- **Nov 17:** Views check. The 6 new-format Shorts from Nov 13–15 average about 1,200 views each (1,271–1,497, except "Are Cattle Prices Going Up or Down?" at 194). The Nov 10–12 short-format ones average about 350, and most are under 20. The channel is at 11.4K total views and 21 subscribers. No format change. Next check is Nov 21.
- **Nov 15:** First SEO pass. Channel keywords now use the questions people search; the description mentions 6 PM daily Shorts and the Sunday weekly video. Retitled #3 ("What Does It Really Cost to Raise Cattle?"), the old "Farmers Don't Keep All That Beef Money" ("How Much Do Ranchers Make From Beef?") and #4 ("Why Is Steak So Expensive? 🥩"). Added question first lines to 8 older Shorts.
- **Nov 15:** Added the weekly long video (beef/weekly.js). Weekly #1 compiles Shorts #4–#18 (#1, #2, #3 and #7 skipped as duplicate topics).
- **Nov 15:** All Shorts are scheduled to publish at 6:00 PM Central (upload.js publishAt). Production runs moved to 1:56 PM and 3:56 PM Central.
- **Nov 13:** Moved to 35–45 s, search-question titles and 2 Shorts a day. Retitled Shorts #7–#14 as search questions (beef/retitle.js). Views check moved to Nov 17.

## What the numbers say (views check, Nov 29)
Live views by Nov 29. Analytics runs through Nov 26: 14K of 15K views came from the Shorts feed, and average view % was mostly 50–77%.
- **Cattle "how much is / how much does" Shorts stay on top:** feeder calf worth 2,923 (11 subs), feed a cow per day 2,405, beef dollar to rancher 1,483, ground beef per lb 1,344, beef getting cheaper 1,249. Keep the 1:56 PM slot on cattle price/cost questions.
- **Non-cattle food-price Shorts work when the number moves a lot:** wheat (+38.5%) 1,045, vegetables (+40% in a month) 974 within a day, milk 609. Eggs (22) and farmer income (28) stalled near zero, so a non-cattle topic needs a big, recent price jump in the hook.
- **Long video #1** (5:11): 228 views, 37% average view. Long videos aren't drawing from the Shorts feed yet; keep them weekly but cheap.
- **Caption-check trick (Nov 30, #40):** vidIQ hides a caption phrase when its number also appears in a label. Say the number differently from the label (e.g. "four dollars and ten cents" vs "$4.10/LB", or "two forty-two" vs "$2.42/LB") and the captions stay visible, so every spoken number can be checked.
- **New source:** ERS Meat Price Spreads retail-price CSV (/media/5024/...csv) has BLS prices through Oct 2026 for chicken, pork, bacon, eggs (retail and wholesale), milk and cheese. Good for non-cattle Shorts.

## Views check (Dec 3)
56 subs, 30,435 views. Daily views fell from about 2,400 (Nov 23–25) to about 750–850 (Nov 29–30; Analytics lags). New Shorts since Nov 29 are slower in their first 1–3 days: cow weight 1,011 (the best), beef-vs-cattle gap 455, chicken 411, pork dollar 351, calf worth now 277, cost of gain 251, lamb 115 (first day), eggs retry 104. The older winners keep climbing slowly (feeder calf 2,937, beef dollar 1,497). There's no clear cause yet, so no rule change. Recheck on Dec 7: if "how much does X weigh/cost" questions keep leading, favor them over price-spread angles.

## Views check (Dec 7)
59 subs, 33,243 views. Analytics runs through Dec 4: daily views kept sliding (1,385 Dec 1 → 220 Dec 4); 15.0K of 16.3K views since Nov 22 came from the Shorts feed. Live counts on the newest Shorts:
- **Retail "how much is X per pound" Shorts lead:** cheese 1,070 in its first day (#52), chicken 433, bacon 412, hay cost 273, chuck roast 159.
- **Repeat cattle price-per-head Shorts have stalled:** calf worth now 225, 750-lb steer 116, cow worth per lb 71 (same 6 PM slot as cheese), heifer cost 78. Earlier versions of these questions (feeder calf 2,946, heifer worth 1,435) already rank, so new takes compete with our own videos.
- **Change:** the cattle slot should stop re-asking calf/steer/heifer/cow worth. Use cattle questions the channel hasn't covered yet (retail beef cuts per pound did fine; also weight, feed, butchering, yield). Keep the non-cattle slot on retail per-pound prices from the ERS CSV until the animal sources unblock.
- Both daily Shorts go live at the same 6 PM slot, so they split the first-hour push; not changed yet, recheck Dec 11.
- Long #3 (-dLXCkDCz58) had 2 views at check time (published today).

## Views check (Dec 11)
- 63 subs, ~35.5K lifetime views. Analytics runs to Dec 8: daily views 218 (Dec 4) → 661 / 1,289 / 1,625 (Dec 5–7) → 618 (Dec 8). Shorts feed ≈ 90% of views; YouTube search ≈ 5%.
- The Dec 7 change is working: new cattle angles beat the stalled worth re-asks (137–239 views). How Many Cows Are in the US? 981 views (73% avg viewed), What Does USDA Choice Beef Mean? 421 in its first day, Round Steak 411. Keep the cattle slot on new angles (grades, herd, cuts, weight, yield) and away from worth/price-per-head repeats.
- Retail per-pound Shorts are still the best non-cattle format (cheese 1,076, ham 891, pork chops 546). Day-one starts vary a lot (ice cream 93, eggs 25, steer gain 26), so judge after 3+ days.
- The two Shorts at 6 PM don't clearly split views (Dec 8: 981 + 891; Dec 9: 411 + 546), so keep both slots as they are.
- Production: since Dec 10, vidIQ compose sometimes returns no captions even with a vidIQ voiceover (the response has no "Captions will be drawn" note). Always check the contact sheet. If captions are missing, run farm/mkwords.py (align.py sentence starts + silencedetect) → farm/captions.py and upload out.mp4. 0 credits.

## Views check (Dec 15)
68 subs (+1/day), 39,425 views. Daily views Dec 1–12 ranged 218–1,623 (Analytics lags 3 days); 28-day traffic is 92% Shorts feed (24,943), 5% search (1,361).
- **Winners since the last check:** Does the US Import Beef? 1,092 in 2 days (77% viewed), USDA Choice 1,024, cheese 1,079, cows in US 985, ham 911. They still beat #24 ground beef (1,351) only slowly; nothing new has reached #23 (2,436) or the feeder calf (3,017).
- **Stop eggs:** four egg Shorts have stalled (23, 106, 56 after 4 days, plus the 22-view Nov retry). Don't make another egg Short unless the user asks.
- **Steer-growth angles are weak:** weight gain per day 31, time to raise a steer 207. Trade and grading questions (imports, Choice) do much better in the cattle slot.
- Long videos still get almost no views (long #4: 2 views in a day; long #3: 6). Keep making them weekly as planned, but the Shorts are where the channel grows.
- **Dec 16 source note:** the ERS Food Price Outlook CSV "Changes in consumer price indexes, 2024 through 2027" (https://www.ers.usda.gov/media/6460/changes-in-consumer-price-indexes-2024-through-2027.csv) has forecasts, 20-year averages and annual changes for every food category (seafood, fats and oils, cereals and bakery, poultry and more). Use it for non-cattle topics the summary page doesn't detail. Skip its "September 2025 to October 2026" row (mismatched months).
