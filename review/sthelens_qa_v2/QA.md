# QA v2 - "Harry Truman : Mount St. Helens Eruption" (re-QA of long v2 + Shorts v2, after QA v1 7d4d2ff)

Checked: review/sthelens_long_v2 (1080p mp4, TITLE, DESCRIPTION, SHOT_LEDGER, NOTES, thumbnail, music B preview), review/sthelens_shorts_v2 (shortA, shortB, NOTES, mkshort2.py).
Method: ffprobe, full decode, ebur128 + true peak, per-frame luma scan at 4 fps for card edges, contact sheets every 4 s (long) and 1 s (Shorts), full-res frames for the references card and caption geometry, faster-whisper small.en word timestamps of the final mixes (long and both Shorts) for sentence-to-picture and caption-to-voice timing, silence/volume probes on the Short title cards. Long sampled every 4 s, not frame by frame. Frame samples deleted after.

## VERDICT: FIX FIRST, but only one item (hook picture). Everything else PASS or waivable
v1's five blockers are fixed. One new blocking finding: the hook man (red cap) is NOT Truman by his face (see 3). Fix = swap 11 s of picture in the long (4.9-15.7 s) and the first 5 s of Short A. Audio stays. Re-measure nothing else; ~15 min of editing.

## 1. v1 fix verification
| v1 item | Result |
|---|---|
| Chapter timestamps vs cards | PASS. Measured card edges: ch1 38.75 s, ch2 103.0 s, ch3 259.75 s, ch4 358.25 s, closing 471.5 s, references ~476.5 s. Description 0:39 / 1:43 / 4:20 / 5:58 / 7:51 lands within 0.5 s of each card. 0:00 Opening present |
| LoC burned-in tag stills removed | PASS. No LoC stills, no burned tags, no station bugs or watermarks seen. Replaced by own timeline cards and maps |
| B2 Johnston on camera when named | PASS. "David Johnston" spoken 128-130 s, beanie man on screen from 2:08. Residual (low): 136-160 s Johnston's own audio runs over a slow aerial of the summit plume for ~24 s (moving, but repetitive), his face returns 164-180 s |
| Photographers (D3) | PASS as judged: helicopter search footage, then name cards for Reid Blackburn (396 s) and Robert Landsburg (403 s) timed to the spoken names. No photo of either exists in reachable PD sources; cards carry no invented picture |
| C1 north-face slide | PASS. NARA arc.13364: mountain intact at 4:24, slide visible 4:32-4:40 exactly on "the entire north face began to slide" (270-272 s) |
| C4 Coldwater | PASS with waiver. Schematic (6 s) at 5:28 on "Coldwater 2", real trailer/dish station at 5:32 on "David Johnston was on watch". Station not verified as Coldwater II (see 4) |
| Cats timing | PASS. Cats on screen 1:36-1:44 for "his cats, by one count sixteen" (97.5-102 s) |
| Red zone real footage | PASS. Real ROAD CLOSED / STOP sign at 3:00 (spoken "On April 30th" 182 s), card 3:04-3:12 (~5 s), then lodge and deputies |
| Maps <= 6.8 s | PASS (map_a0 5.5, map_a1 5, map_b 6; longest graphic 6.8) |
| References card: used sources only, readable, 9 s | PASS. Full-res frame: 8 lines at about 30 px on 1080p, all listed sources are on screen or cited for facts; arc.13364 is now used; 476.5-485.6 s |
| Facts: debris wording | PASS. "well over a hundred feet", ranger on site says "about 300 feet": consistent (well over 100) but not explicit. Optional polish: "more than a hundred feet; a ranger later said about three hundred" |
| Facts: ham radio wording | PASS. "A ham radio operator described it as it happened." (290-295 s) before the real radio audio |
| Facts: niece quote | PASS. "that's my mountain and my lake" over Truman's face 7:04-7:08 |
| Dropped Shirley Rosen helicopter quote; niece quote kept | PASS (niece is cited via "said"; not independently found in this QA, taken from builder research: producer to keep the source in the ledger) |

## 2. Technical
| Item | Result |
|---|---|
| Long duration 485.6 s = 8:05.6, 1920x1080 30 fps, video and audio equal (485.600 / 485.600) | PASS (inside 8:00-9:00; owner window 8:00-10:00) |
| Decode, long / A / B | PASS, 0 errors |
| Long loudness | PASS: -16.0 LUFS, LRA 5.2, true peak -5.9 dBFS |
| Short A | PASS: 26.67 s, 1080x1920 30 fps, -16.3 LUFS, TP -2.4 dBFS (limit -2.0; LUFS within 0.5 of -16: 0.3 off) |
| Short B | PASS: 28.93 s, -16.5 LUFS (exactly at the +-0.5 edge, round up to -16.4 or lift 0.1 dB if rebuilding), TP -2.4 dBFS |
| Real-sound moments (>=4) | PASS, 6: Truman hook, Johnston briefing (135-181 s), Truman porch (~219-245 s), ham radio (296-325 s), Carter (410-421 s), ranger (445-457 s). Porch speech did not transcribe cleanly (ASR gap 219-245), listen once by ear |
| Description rules | PASS. Order warning, summary, CHAPTERS, SOURCES, CREDITS, hashtags; 8 hashtags incl. #lakstruestory; 1.7 k chars; "not the U.S. president" line; music credit with CC BY 4.0 link; archive footage "no licence is claimed"; portrait honestly "photographer and licence unknown". Title unchanged, exact "Name : Subtitle". Thumbnail unchanged from v1 (PASS then) |

## 3. Re-measured percentages (ledger arithmetic checked against frames)
- Cards 39 s (8.0%): opening 4.9, 4 chapter cards 5.0 each, closing 5, references 9.
- Photo still: portrait 11 s = **2.3%** PASS (<=10%), no document stills.
- Own graphics: 57.3 s = 11.8% (maps 16.5, birth/army/prohibition/red-zone/Coldwater cards 28, photographer cards 13.3). Judged against "graphics only where nothing real exists": **PASS with a note**. Nothing real exists for 1896, 1907, WWI, Prohibition, 1926 (33 s, longest 6.5 s) and for two dead photographers. Weaker: red-zone card repeats the fine while real roadblock footage already exists (could drop to 3 s), Coldwater schematic 6 s (reasonable, USGS photo not reachable), birth map + birth card 10 s on an empty US map. Real concern is rhythm: 44-77 s is 33 s of near-black text cards in a row (also fade-in leaves ~2 s of near-black at each). Optional: shorten the A-block graphics by ~6-8 s. Not blocking.
- Real moving: 378.3 s = 77.9% of runtime (84.7% of non-card time), matches builder.
- **Strict real footage, my measure: ~70-71%** of runtime (343 s). I subtracted ~35 s where the real picture is generic or not the thing said: hook wrong man ~11 s, B&W hands 4 s and piano 4 s (A5), canyon/cave at "rafts of floating logs" 4 s (7:20), helicopter hoist at "shipping channel" 4 s (6:28), generic flank 8 s (5:36-5:44, "blast overran his ridge", acceptable-ish). PASS the 70% target but with no margin. After the hook swap (real footage that matches) it rises to ~73-74%.
- Distinct moving originators: **5** (USFS film in two NARA transfers, KIMA via Blackhawk, Keeper of the Fire, KSPS, Huber 8 mm). Judge: accept, do not pad. v1 found NARA 13364 as one more reachable item and it is now used (it is the same originator as the USFS film; arc.13504 and arc.13364 are separate NARA items, so counting them as 2 is defensible: 6). Tapeset 9.2 GB too big, KOMO/KCPQ/Obremski are 1981 retrospectives. 20 does not exist for this story.

## 4. Open items, judged
1. **Hook man in red cap: SWAP (blocking).** Full-res frames: the hook man has a dark moustache/heavy beard shadow, full face, red cap; Truman in the porch footage, the lodge-front shots and the portrait is clean-shaven, thin-faced, green John Deere style cap. Different person (a bystander the camera finds while the audio plays). The audio is probably Truman ("I've lived there 50 years") but the picture says otherwise and the rule is that the named person must be on screen. Fix: keep the 11-s Truman audio; lay it over a Truman picture (the green-cap porch/lodge KIMA footage at 3:36-4:04 or the portrait with slow push-in) or over Spirit Lake/lodge footage with a caption-free hold. Apply to the long (4.9-15.7 s) and Short A (0-5.4 s, where the red-cap face is also a pixelated tight crop). Short B does not use this hook.
2. **Johnston ID from USFS narration only: ACCEPT, named waiver.** Narration is the source; the film itself says some scenes are re-created. His voice briefing (hazards, glacier on the north side) matches his known statements, so the risk is the face. Keep wording "among the people watching was David Johnston"; add the USFS timestamp to the ledger.
3. **C4 instrument station unverified as Coldwater II: ACCEPT, named waiver.** Picture is a manned trailer with dish and antenna on a ridge, narrated as the observation post; plausible and the schematic precedes it. Do not enlarge the claim.
4. Real mismatches to polish if the hook is reopened anyway: 7:20 canyon on "rafts of floating logs" (use the 7:36 or 5:48 log-raft lake shot, which is already available), 6:28 helicopter on the "shipping channel" line (use dredge/river shot), 1:16 hands and 1:32 piano (generic).

## 5. Content ID exposure (~88 s third party)
KIMA ~76 s (Blackhawk Films VHS, commercial distributor, known claimant), Keeper of the Fire ~9 s, KSPS ~3 s, rest USFS/NARA (CC0 label, low risk), Huber 3.3 s (home film). Down from ~200 s in v1: good. Recommendation: **acceptable; ship after a private upload Content ID test, not before.** KIMA is used only where Truman speaks or the lodge is shown (no substitute exists) and sits under narration or as short quotes. If a claim lands, the cheapest answer is a dispute (news/commentary) or trimming the 12 s hook, which is already being swapped. Owner waiver for archive material was given 29 Dec; confirm in the record that it names this title.

## 6. Shorts v2 (A 26.67 s, B 28.93 s)
| Item | A | B |
|---|---|---|
| <=30 s, 1080x1920, decode | PASS | PASS |
| No opening card, hook at frame 0 | PASS ("THAT'S MY LIFE." on frame 0) | PASS ("FIFTY-SEVEN PEOPLE DIED." on frame 0) |
| Footer "A TRUE STORY" (yellow) + title | PASS | PASS |
| Framing: picture y0-1344, black below | PASS (pixel check: rows 1344-1380 black; captions in black bed from y 1402) | PASS (same code and sheet) |
| Captions Poppins Bold 95.3, no outline, max 2 lines | PASS (ASS style Poppins,95.3,Bold,Outline 0; every cue is 1-2 lines; full-res frame confirms) | PASS |
| Captions aligned to spoken words (ASR word times) | PASS. Every cue starts within ~0.2 s of the word: "At 8:32" 12.1, "magnitude 5.1" 13.8, "Within 20 seconds" 17.5, "north face" 19.1. Gap: "It's a part of me" (4.76-5.4 s) has no caption (low) | PASS. "Fifty-seven" 0.0, "On a Sunday" 2.3, "Coldwater" 15.8, "David Johnston" 17.3, "Vancouver" 21.4. "this is it" caption drops about 0.1 s before the last word ends (negligible) |
| Order: content, 2.0 s title card, voiced closing 3.4 s | PASS: title card 21.0-23.0, closing 23.0-26.67 with "Watch the full video at our channel" starting 23.5 | PASS: title 23.5-25.5, closing 25.5-28.9, voice from ~25.8 |
| Title card "silent" | PASS with note: no voice; the music bed continues at about -25 dB (not digital silence). If the owner means no sound at all, mute the bed there; I read it as no narration | same |
| Closing card: title/icon/"Full video at our channel" | PASS (icon + caption; title is on the preceding card per owner decision 29-30 Dec) | PASS |
| Loudness / TP | -16.3 LUFS, TP -2.4: PASS | -16.5 LUFS (edge), TP -2.4: PASS |
| Visual match | **FAIL 0-5 s: wrong man** (item 4.1). 5.9-11 s Spirit Lake, roadblock, deputy, Truman "Harry Truman did not" over Truman's face: PASS. 16-21 s north-face slide visible: PASS (was the waving man in v1) | PASS: eruption on "57 died", old man then deputy on "told to leave", Johnston on camera from 13 s, blast under "Vancouver" (v1 fix confirmed) |
| Closing voice is Chatterbox B Fraser clone | Uses assets/shorts_v5/vo_locked_closing.wav (the locked file per the script); same level as the rest; PASS | same |

## FIX LIST
1. (Blocking) Hook picture, long 4.9-15.7 s and Short A 0-5.4 s: replace the red-cap bystander with Truman on camera (green cap) or Spirit Lake/lodge footage; keep the audio. Re-run loudness on A after the rebuild (A is -16.3).
2. (Optional) Short A: add a caption for "It's a part of me" or trim the line.
3. (Optional) Long polish: 7:20 canyon and 6:28 helicopter replaced by matching shots; trim red-zone card to ~3 s and A-block cards by 6-8 s.
4. (Producer) Ledger: note USFS narration timestamp for Johnston; keep niece-quote source; confirm waiver covers this title; private upload Content ID test before scheduling.
5. (Producer) Slot: builder proposes Thu 14 Jan 2027 08:00 JKT; not approved. Nothing scheduled; title, hashtags, time need the owner's explicit yes.

## Waivers the owner would be asked to accept (if shipped without the optional items)
- Johnston identified by USFS narration only (re-created scenes possible).
- C4 instrument station not verified as Coldwater II.
- Own graphics 57 s (11.8%) incl. 33 s of text cards in the 0:44-1:17 block.
- 5 moving originators (6 counting the two NARA items), 88 s third-party footage, Content ID unresolved until the private test.
