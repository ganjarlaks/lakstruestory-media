# QA v3 - "Harry Truman : Mount St. Helens Eruption" (narrow re-QA of long v3 + Shorts v3, after QA v2 465f8b0)

Checked: review/sthelens_long_v3 (mp4, DESCRIPTION, SHOT_LEDGER, NOTES), review/sthelens_shorts_v3 (shortA, shortB, NOTES, mkshort3.py).
Method: ffprobe, full decode, ebur128 + true peak, 4 fps luma scan for card edges, full-resolution frames at the swapped spots (long 5-15 s, 75-100 s, 380-412 s, 428-462 s, 181-194 s, opening/closing/references; Shorts A 0.5/2/3.5/5 s, title and closing cards of A and B), per-0.1 s luma and RMS on both Shorts. Frame samples deleted after.
Limit of this QA: the ASR tool (faster-whisper) is broken in this sandbox (PyAV error), so narration-to-picture timing for the swaps is judged from the v2 measured times (narration audio is unchanged since v2), the ledger and frames, not from new word timestamps. Long sampled every 2-4 s around each swap, not frame by frame.

## VERDICT: PASS
The v2 blocker is fixed. No new mismatch, burned tag or third-party mark found. Waivers below need the owner's yes before scheduling. Nothing was uploaded or scheduled.

## 1. Hook man (the v2 blocker): FIXED
- Long 4.9-15.7 s: full-res frames at 5, 7, 9, 11, 13 s show the same man throughout: clean-shaven, thin face, green John Deere cap, checked collar under a green sweater (porch footage, then the smiling at-home take at 13 s). The moustached red-cap man is gone. 15 s is the snowed-in lodge, then the 1:43... chapter flow is unaffected.
- Short A 0-5.4 s: frames at 0.5, 2, 3.5, 5 s show the same clean-shaven green-cap man (KIMA interview face), captions "THAT'S MY LIFE." / "SPIRIT LAKE AND MOUNT ST. HELENS IS MY LIFE, FOLKS." / "I'VE LIVED THERE 50 YEARS." / "IT'S A PART OF ME." The face is soft and enlarged (VHS source) but legible.
- Honest note: the picture is other takes of Truman, not lip-synced to the hook words (disclosed in NOTES). Several long frames are motion-blurred in the source (7 s). Acceptable.

## 2. Polish swaps (long)
| Spot | What is on screen now | Verdict |
|---|---|---|
| 1:16 (A4 start) | Snow-capped Mount St. Helens over Spirit Lake, then lodge porch, lodge in snow, boats-on-lake shore | PASS, matches "leased ... built the lodge" (generic hands gone) |
| 1:32 (A5) | Truman smiling at home (same sweater as porch footage), then two shots of him, cats at 1:38-1:40 | PASS, matches the Edna/boats/cats sentence; cats still on the "sixteen" line |
| 3:04-3:12 red zone | Real ROAD CLOSED / STOP sign, barricade, sheriff car, then card "RED ZONE - No entry without a pass" 187.25-190.0 s (3.0 s with fades), then mountain, lodge porch | PASS. Card is 3 s, reads clearly |
| 6:28 (D2) | Log-choked river, Columbia bridge over log-covered water (380-388 s), ship trapped in logs (392 s) | PASS. Shipping-channel sentence now shows the Columbia and the trapped ship; helicopter-like shot gone |
| helicopter / D3 | Helicopter window search shot, then Reid Blackburn card, Robert Landsburg card | unchanged from v2, PASS |
| 7:20 (D6) | Spirit Lake with a mat of logs along the shore (428-440 s and 436-440 s frames) | PASS. Matches "rafts of floating logs still drift on Spirit Lake"; canyon gone |
| D7 opening | Blowdown plain flattened forest toward the mountain at 461-466 s | PASS for "in the path of the blast". Start time of D7 not re-measured by ASR (see limit) |
No burned-in tags, station bugs, watermarks or logos on any sampled frame (the red/white "ROAD CLOSED" sign and "NO ... NORS" porch sign are in the scene). Opening card, closing line card and references card unchanged and readable (8 lines + narration/portrait credit).

## 3. Chapters vs cards: PASS
Measured dark-card edges: ch1 38.75, ch2 103.0, ch3 259.75, ch4 358.25, closing 471.5 s. DESCRIPTION: 0:39 / 1:43 / 4:20 / 5:58 / 7:51 = 39 / 103 / 260 / 358 / 471 s. All within 0.5 s. Duration 485.600 s video and audio, 1920x1080 30 fps, decode 0 errors, -16.0 LUFS, LRA 5.2, sample peak -5.9 dBFS (the long is inside the 8:00-10:00 window at 8:05.6). Description order and content unchanged and still compliant (warning, summary, chapters, sources, credits with CC BY 4.0 link, 8 hashtags incl. #lakstruestory, "not the U.S. president").

## 4. Shorts: PASS
| Item | A | B |
|---|---|---|
| Duration, size | 26.667 s, 1080x1920, 30 fps (audio 26.664) | 28.933 s, 1080x1920 (audio 28.932) |
| Decode | 0 errors | 0 errors |
| Loudness | -16.1 LUFS, LRA 5.8 | -16.2 LUFS, LRA 3.8 |
| True peak (limit <= -2.0) | -2.4 dBFS | -2.1 dBFS (0.1 dB margin, passes) |
| Title card | 2.0 s (21.3-23.3 s), then 3.4 s closing card | 2.0 s (23.5-25.5 s), then 3.4 s closing card |
| Closing card | LTS icon + "Full video at our channel" only, title on the card before | same |
| Music bed on title card | Fades from -25 dB at 21.0 s to digital silence 21.7-23.0 s (no voice, no music), returns under the closing card at 23.0-23.3 s | Faded at 23.5 s, silent 24.0-25.4 s, returns at 25.5 s |
| Caption "It's a part of me." | Present 4.95-5.8 s, Poppins Bold, last of 4 hook cues; voice for that line ends about 5.4 s (energy drops there), so the cue starts about 0.2 s late and lingers 0.4 s. Aligned within tolerance | n/a |
| Framing | Picture 0-1344 px, black below, captions on black, footer A TRUE STORY + title | unchanged |
B is picture-identical to v2 (level lifted 0.25 dB). Spoken closing line "Watch the full video at our channel" is the locked Chatterbox clip per NOTES (voice energy present from about 23.3 s in A and 25.8 s in B); not re-listened by ear.

## 5. Real moving footage, strict (>= 70% of runtime)
v2 strict count was ~343 s (70-71%) after subtracting ~35 s of generic or wrong picture: hook 11 s, hands 4, piano 4, canyon 4, helicopter 4, generic flank 8. v3 replaces the first five with matching real footage (about 27 s regained). Remaining deductions: generic flank 8 s (5:36-5:44), ~2 s KIMA @1314-1316 s used twice in B6, and the slow summit aerial repeated under Johnston (136-160 s, partly generic). **Strict estimate: ~370 s, about 75-76% of 485.6 s**. The builder's 77.8% (378 s) is a lenient count and is about 2 points high; both pass 70% with margin now. Cards 39 s (8.0%), own graphics ~55 s (11.3%), photo 11 s (2.3%).

## 6. Waivers the owner needs to accept (unchanged from v2 except where noted)
1. Johnston identified by the USFS narration only (re-created scenes possible); keep wording "among the people watching".
2. C4 instrument station not verified as Coldwater II.
3. Hook picture is Truman from other takes, not lip-synced to the hook audio (new, disclosed).
4. Own graphics 55 s (11.3%), incl. the unshortened 33 s run of text cards at 0:44-1:17 (rhythm only; offered earlier, not done).
5. Five moving originators; ~88 s third-party footage, KIMA/Blackhawk ~74 s the most exposed. Recommend a private upload Content ID test before scheduling. Confirm the 29 Dec archive waiver names this title.
6. Short B true peak -2.1 dBFS (passes, thin margin).
7. Niece quote (Shirley Rosen) taken from builder research, source to stay in the ledger.

## 7. Open for the producer
Slot proposal Thu 14 Jan 2027 08:00 JKT is not approved. Nothing is scheduled; title, hashtags and time need the owner's explicit yes. Optional, not blocking: shorten the 44-77 s card run by 6-8 s; fix the B6 KIMA double use.
