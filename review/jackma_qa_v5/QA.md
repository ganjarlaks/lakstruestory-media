# QA Jack Ma v5 long + Shorts v4 + thumb v1 (29 Dec 2026, slot Sun 3 Jan 08:00 JKT)
Verdict: NOT READY. Long: 4 FAILs that need a re-render (burned source tags, third-party logos/watermark, 2.6 s chapter cards, early-life visual match). Short A: FAIL (not engaging, boxed shots, source tag). Short B: PASS with notes.
Method: ffprobe, loudnorm, full decode, 33 frame samples of long (incl. 482.8 s), 18 per Short, ledger read. Not human-listened.

## Technical
| Item | Result |
|---|---|
| Long v/a duration | PASS 482.933 / 482.933 s, 1920x1080, 30 fps, decodes clean |
| Long loudness | PASS -16.2 LUFS, TP -5.6 |
| Short A v/a | PASS 23.200 / 23.200, 1080x1920; -16.3 LUFS, TP -4.3 |
| Short B v/a | PASS 27.567 / 27.550 (0.017 s = half a frame); -16.1 LUFS, TP -4.7; <=30 s |
| Length 8-10 min | PASS 8:03 |
| Last frames | PASS: refs card holds to 482.8 s, no black/garbage |
| Opening card has warning; hook right after | PASS (card shows the "no graphic imagery" line; Bloomberg 2017 quote follows) |
| Chapters: 4 cards vs description | PASS timestamps match the ledger (0:41, 2:41, 4:11, 5:31, closing 7:47) |
| Description <=5000, order | PASS 4559 chars: disclaimer, chapters, sources, credits, tags |
| Real-sound moments >=4 | PASS 7 (HOOK, KFC, DBANK, SUMMIT, FIGHT, LIFE, SPOT) |
| Closing cards >=3.2 s | PASS close1 7.0 s + refs 9.0 s |
| Opening/chapter card hold (STANDARD, owner 28 Oct: 5.0 s each) | FAIL: opening 7.0 s, chapter cards only 2.6 s each (ledger) vs 5.0 s |
| Stills <=2 uses, each clip once | PASS by ledger (West Lake, SSE, Great Hall, pod88, hkx1, dk_prosp each 2x). Note: several "stills" are frames cut from clips that are also used as moving footage (pod88, ant frames), so those clips appear twice in effect; minor |
| Distinct sources | 9 moving + 10 docs + 18 Commons file names in DESCRIPTION (NOTES says 17) + 4 NASA = 41 (NOTES 40). NASA images not seen in my samples; unchecked |

## Rule checks
| Item | Result |
|---|---|
| On-screen source tags (STANDARD: no source/credit/place text at top of screen; 28 Oct: no source/place tags over photos in long videos; credits live in the description) | FAIL: nearly every shot carries a burned tag: top-left "Bloomberg News, 2017 interview...", "NOS (Dutch TV)...", "Reuters, file footage", "West Lake, Hangzhou", yellow "WSJ, mid-Nov. 2020...", plus bottom-left "Photo: ... CC BY" on every still and burned doc translations. Also all duplicated in the description. Only real-audio subtitles are permitted. (Yellow key-stamps are allowed by the stills SOP only if they are not source/date/place labels: "Last public appearance: 24 Oct 2020", "Where Hupan University stands", "Feb 2025: Xi Jinping meets..." read as top descriptive labels, so FAIL under the same rule.) |
| Third-party logos/captions/watermarks | FAIL: Bloomberg logo top-right plus red "CHINA & BIG TECH" lower-third, Bloomberg burned subtitles and cut-off "URCE: BUND SUMMIT" in the hook and S08 (frames 8, 14, 25, 190); Israel GPO logo bottom-left at ~121 s. The rule is no third-party burned-in marks. NOTES leaves them as-is. Must be cropped or covered, or replaced. |
| Placeholders | PASS none seen |
| Graphics | PASS 0 s motion graphics; only cards |
| CC credits in description | PASS |
| Visual match, chapter 1 "The Teacher" (0:41-~2:10) | FAIL: childhood, exams, teaching years and the 30 rejected jobs are shown by generic West Lake, exam-hall and desk photos, a Hangzhou university, and Davos 2017/2018 interview frames standing in for the early period (ledger S02, S03b, S17 admit "generic"/"weak"). Rule: no later interview standing in for early period. Only early material: BBC 2014 Alibaba.com page and the team photo. |
| Visual match, rest | Mostly PASS: Bund Summit, SSE/CSRC/SAMR/PBOC documents, 88 days, video message, 2023 reappearance are real and on point. Partial/flagged by the ledger: S07.1 (34 bn number), S11.2, S13.1, S15.2 (talent show), S16b.0, S17 (business school/Japan = place stand-ins), S18, S20.1; "NOS Ant mascot" B-roll under "handover 2019". Clip at 232 s is the Kyiv forum, "fighting with the government", acceptable but a different event |
| Ledger has visual-match column | PASS (per-sentence table, 59 rows, own honest "partial" flags). It lacks per-sentence timecodes in the table, minor |
| Honest numbers | Claimed: strict real moving footage 263.8 s = 54.6 % (122.7 s under narration + 141.1 s real-sound); stills/photos 135.7 s; document stills 50.0 s; graphics 0 s; cards 33.4 s. Sums to 482.9. Arithmetic checks (clips 141.1, cards 33.4). I accept them; caveat: moving share includes the Bloomberg hook with marks, and "stills" include frame grabs of footage |
| Chinese-language labels untranslated in footage | note only |
| Thumbnail | PASS technically (SOURCE.txt present, owner-supplied photo, credit in description). Rights unknown for the photo; owner-supplied. Not visually re-inspected beyond the metadata |

## Shorts
| Item | Short A (23.2 s) | Short B (27.6 s) |
|---|---|---|
| Strongest line on frame 0 | PASS (2017 "step ahead of the regulators" quote, voiced) | PASS ("The biggest IPO in history never happened", yellow IPO/never) |
| Fast cuts | FAIL: first 7 s is one static Bloomberg close crop; 7-16 s is one NOS clip with captions only; about 4 picture changes in 19 s | PASS: cut every 1.5-3 s (Ant HQ, doc, Bund, notices, SSE, "88 days" stamp, Jan 2021 message) |
| Yellow key words | PASS (few) | PASS |
| Framing (picture full-width crop-to-fill) | FAIL: 7-16 s shows the summit as a small 16:9 box on blurred fill; doc frame at 17 s also boxed on blur | Partial FAIL: 3-8 s and 9-12 s boxed on blur; documents on blur; rest cover-crop |
| Clean (no third-party marks / source tags) | FAIL: burned "Bloomberg News, 2017 interview" top tag and a credit line under captions; Bloomberg crop is tight but tag stays | FAIL on tags only: "NOS (Dutch TV)..." top tag on every shot; no logos seen |
| Template v5: opening card 2.0 s at frame 0 | Deviates: none (strongest line on frame 0 instead). Needs owner OK (v5 lock says card; owner 29 Dec asks hook on frame 0) | same |
| Closing card >=3.0 s, spoken closing line | PASS 3.4 s, title + icon + caption, voiced line (caption text reads "Watch the full video at our channel", v5 says "Full video at our channel": minor) | same, PASS |
| Footer "A TRUE STORY" + title burned on every frame | Not in v5 (only credit line allowed under captions): minor FAIL | same |
| Max 30 s | PASS | PASS |
| Engaging? | NO. Hook is good, then 9 s of the same podium; no real-sound payoff | YES, acceptable. Best improvement over v3; B is the stronger Short |

## Prioritized fix list (re-render; slot is 3 Jan, 5 days)
1. Long: strip ALL burned source/credit/place tags and "Photo: ... CC" labels (keep real-audio subtitles; keep only non-descriptive key-stamps or move them to the bottom as part of the picture); description already carries credits.
2. Long: remove third-party marks: crop/zoom the Bloomberg logo, red lower-third, burned captions and "SOURCE:" text in hook and S08; crop or cover Israel GPO logo (or replace the Netanyahu clip with the Reuters Canada one only).
3. Long: chapter cards 5.0 s each (and opening 5.0 s) per owner rule, which adds ~11 s; shift chapter timestamps in the description.
4. Long, chapter 1: replace the Davos 2017/2018 interview frames used for the job-hunt/teaching years with early material (BBC 2014 page, early Alibaba team photo, Hangzhou/teachers' institute documents) or shorten those lines; keep honest "no early footage" wording. Reduce S17 place-stand-ins.
5. Short A: rebuild like B (cut every 2-3 s, cover-crop, no boxed summit shot, add the 88 days/Jan 2021 clip), drop top source tag; fix framing in B for the boxed shots (3-12 s) and remove tags.
6. Both Shorts: remove the "A TRUE STORY" footer unless the owner keeps it; closing caption "Full video at our channel"; owner to confirm no opening card.
7. Optional: reconcile source count (41 vs 40) and recheck NASA stills appear.
Nothing scheduled. Needs owner yes on title, hashtags, time.
