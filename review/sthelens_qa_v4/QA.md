# QA v4 - "Harry Truman : Mount St. Helens Eruption" (long v4 + Shorts v5)

Checked: review/sthelens_long_v4 (mp4, DESCRIPTION, SHOT_LEDGER, NOTES, TITLE, before_after), review/sthelens_shorts_v5 (shortA, shortB, NOTES). Previous: review/sthelens_qa_v3/QA.md.
Method: ffprobe, full decode, ebur128 with true peak, 10 fps luma scan for card edges, contact sheets of the long every 3 s (162 frames, tiles of 480x270, so tiny corner marks could be missed; no third-party mark was seen), Shorts every 1.5 s, 20 fps caption-strip scan, faster-whisper word timestamps (works this time via ffmpeg-decoded audio), source-window overlap check on the build plan. Frame samples deleted. Nothing uploaded or scheduled.
Limit: picture-to-narration match is judged by me at 3 s resolution against ASR sentences, so +-5 points.

## VERDICT
- Long v4: PASS (with 3 recommended picture fixes, not blocking, and the waivers in section 7).
- Short A v5: PASS.
- Short B v5: PASS (TP -2.1 dBFS, owner waived).

## 1. Owner feedback (1): graphics
PASS. No data card, fact card, map, schematic or name card anywhere in the 162 sampled frames. Only: opening card with warning (0-5 s), 4 chapter cards, closing card ("He said the mountain would never hurt him." + icon) and references card. Stills: the owner Truman photo only, 15.6 s = 3.2% (limit 10%).
Card durations (measured, dark edge to edge): opening ~4.8-5.0 s, chapter cards 4.7 s dark + fades (about 5.0 s), closing 471.5-476.5 = 5.0 s. **References card is 9.1 s (476.5-485.6)**, not 5.0; it is readable text, so I read it as a reading-time exception. Note for the owner: if "cards 5.0 s" is strict, trim to 5.0 (runtime then 8:01.5, still in window).

## 2. Owner feedback (2): picture quality / colourisation
- Quality: PARTIAL, honest. v3 vs v4 before/after (ba_417: brown smear replaced with a real, sharp Spirit Lake and mountain shot; ba_188: graphic replaced by footage) are clear wins. The USFS film is visibly cleaner and sharper. Still weak: the KIMA-TV shots (hook, deputy, porch, Truman interview) are a 320x240 capture, soft and blocky at 1080p; several USFS shots keep strong colour casts that look like faded 1980 film dye (cyan/teal at 0:15-0:21, 2:42-2:57, 4:24-4:45; pink/magenta at 1:48-1:54 and 3:03). Not distracting, but not neutral.
- Colourisation: nothing black-and-white seen in any frame; all moving footage is colour. The builder's statement is true. No honest colourisation route is needed. PASS.
- Description discloses enhancement honestly: PASS. CREDITS says footage was deinterlaced, colour-corrected, denoised, sharpened and upscaled, and that nothing was colourised. It does not claim restoration beyond that.

## 3. Technical
| Item | Long | Short A | Short B |
|---|---|---|---|
| Duration | 485.57 s video / 485.60 audio = 8:05.6 (window 8:00-9:00) PASS | 24.70 s PASS | 26.93 s PASS |
| Size / fps | 1920x1080, 30 | 1080x1920, 30 | 1080x1920, 30 |
| Decode | 0 errors | 0 errors | 0 errors |
| Loudness | -16.0 LUFS, LRA 5.2 | -16.0 LUFS | -16.2 LUFS |
| True peak | -5.9 dBFS (<= -1.5) PASS | -2.4 (<= -2.0) PASS | -2.1 (<= -2.0) PASS, 0.1 dB margin |

## 4. Description and title (long)
- Title TITLE.txt = "Harry Truman : Mount St. Helens Eruption": exact. PASS
- 1,898 characters (<= 5,000). 8 hashtags incl. #lakstruestory (<= 10). Warning first, "not the U.S. president" present, CC BY 4.0 music credit with link. PASS
- Chapters vs measured card edges: 0:39 (38.8), 1:43 (103.1), 4:20 (259.7), 5:58 (358.3), 7:51 (471.5). All within 0.3 s. PASS
- References card (8 lines + AI voice and portrait line) matches the DESCRIPTION SOURCES list and the sources in the plan (USFS 13504/13364, KIMA, Keeper of the Fire, KSPS, Huber/Colfax, USGS/HistoryLink/Wikipedia, CBS/Scientific American). Natural Earth removed on both. PASS. Minor: Kevin MacLeod is credited in the description but not on the card (card says narration AI voice only); fine, description carries the CC BY credit.

## 5. Picture vs narration, repeats, marks (long)
- Hook man = Truman: PASS. 5-15 s shows the clean-shaven green John Deere cap man (porch interview), then the smiling at-home take; the same man in Short A 0-5.4 s. Not lip-synced to the hook words (disclosed waiver).
- Burned-in third-party logos/captions/watermarks/tickers: none seen. In-scene signs only (ROAD CLOSED/STOP, MOTO, porch sign). A pink lens-flare disc at 5:36 and a double-exposure dissolve are film artefacts.
- Repeats (source-window check: no source window reused; but the eye sees these):
  1. The summit aerial with a small ash plume: 1:57, 2:15-2:39 (about 24 s, near static, under the Johnston voice-over) and 4:15-4:18. Looks like one shot used three times. RECOMMENDED FIX: shorten the 2:15-2:39 stretch or cover part of it with other real USFS footage.
  2. Cats at the window: 1:30 and 1:39 (same shot, two cuts). Minor.
  3. Lodge aerial with road: 3:27 and 4:09. Minor.
  4. 4:24-4:45 (C1/C2) and the radio-clip picture 4:57-5:18 show a similar eruption progression from two different films. Not a repeat, but it feels repetitive.
  5. Owner Truman portrait still used four times (0:27-0:33, 0:57, 5:54, plus H3), 15.6 s total.
- Picture mismatches (strict):
  - 0:43-0:47 "Truman was born in West Virginia": shows a sheriff's deputy (moustache, Skamania County patch), not Truman. RECOMMENDED FIX: viewers may take him for Truman; swap that 3.8 s.
  - 0:47-1:15 birth, army, prohibition, lake: lodge interior, window, canoe, ferns, hikers: mood footage only (disclosed in NOTES; no footage exists of 1896-1926).
  - 2:15-2:39 generic summit aerial; 3:00 ash cloud under "red zone" lead-in (1.5 s); 4:03-4:09 unidentified older man in a floral shirt under the helicopter/National Geographic line; 4:15-4:20 summit aerial under the "last plea" line.
  - 6:30-6:45 helicopter window, soldier, masked officer, two men on logs under the photographers/deaths lines (generic rescue footage, disclosed); 7:42 pilot under "path of the blast".
  - Matches well: eruption sequence, blast flattening, logs on Columbia and ship, Carter flyover, ranger clip, red zone road closure, deputies on the porch, Johnston scenes.
  - Total mismatch/generic about 70 s. Non-card runtime 446.6 s: **strict match about 84% of non-card time, about 77% of the whole 485.6 s runtime** (target >= 70%): PASS. Builder's 88.8% "real moving" is real footage, not strict match.

## 6. Shorts v5
| Item | A | B |
|---|---|---|
| Opening card | none, hook frame 0 (Truman, caption "THAT'S MY LIFE.") PASS | none, frame 0 eruption aerial + "FIFTY-SEVEN PEOPLE DIED." PASS |
| Footer | "A TRUE STORY" + title on every picture frame PASS | same PASS |
| Closing card | one combined card 21.3-24.7 = 3.4 s: title, rule, LTS icon, "Watch the full video at our channel", nothing else; layout matches the owner template (title top, icon and caption lower) PASS | 23.55-26.93 = 3.38 s, same PASS |
| Spoken closing line | "Watch the full video at our channel" 21.9-23.4 s | 23.3-25.6 s |
| Captions vs words (ASR) | cue edges within about 0.25 s ("Spirit Lake and Mount St. Helens..." 1.4, "I've lived" 3.45 vs 3.5, "It's a part of me" 4.95 vs 4.7, "Harry Truman did not" 10.5 vs 10.6, "within 20 seconds" 17.5) PASS | cues 0, 2.2, 4.5, 6.0, 8.9, 10.4, 13.0, 14.2, 17.2, 19.6, 21.3 against ASR; aligned within about 0.3 s; blank gap 12.4-13.0 PASS |
| Length | 24.70 s | 26.93 s |
| Picture | Truman, barricade, deputy, Truman, eruption: matches. KIMA hook face is soft (320x240 source) | eruption, Truman and deputy (told to leave), Johnston (identified by narration only), eruption: matches |
Note: A's opening 0-5.4 s, B's 9-12.4 s and B's Johnston are as in v3; no new issues. Audio untouched from v4 (copied).

## 7. Waivers carried (owner yes needed before scheduling)
1. Hook picture not lip-synced; 2. Johnston identified by USFS narration only; 3. C4 instrument post not verified as Coldwater II; 4. A1-A3 and D3 are mood/generic footage; 5. B Short TP -2.1 (waived); 6. Niece quote (Shirley Rosen) source stays in the ledger; 7. references card 9.1 s; 8. the repeated summit aerial if not fixed.

## 8. Content ID exposure map (third-party footage, estimated from the build plan)
| Source | Windows (long) | Seconds | Risk |
|---|---|---|---|
| KIMA-TV via Blackhawk Films (commercial distributor, known claimant) | hook 5-15 s; 3:25-4:12 area porch/deputy takes (B5-B7); PORCH clip about 3:40-4:04; the KIMA Truman lines | about 66 s (13.6%) | HIGHEST. Truman's own words exist only here. Mitigate: private upload test first; dispute as news/commentary; can trim hook if claimed |
| Keeper of the Fire 1980 documentary (Internet Archive) | B2 (about 1:55), B7 (about 4:05) | about 9 s | Medium-low, short, no substitute |
| KSPS Life With St. Helens | D2 about 6:20 | 2 s | Low |
| Huber 8 mm Colfax | D1 about 6:10 | 3 s | Low (home film) |
| USFS films, National Archives (arc.13504/13364) | all other footage | about 270 s | Low: US government work; ensure the 29 Dec archive waiver names this title |
| CBS News / ham radio audio, Carter audio | RADIO clip 4:56-5:26 (USFS audio), Carter 6:52-7:05 (USFS/KIMA picture, real audio) | about 43 s audio | Low-medium; audio from the USFS film |
| Owner Truman photo | 15.6 s | n/a | Photographer unknown; disclosed in credits; low |
| Music "Heart of Nowhere" | whole bed | n/a | CC BY 4.0, attributed; Content ID can still flag, keep the licence link |
Shorts: A has about 6 s KIMA (hook face, 0-5.4 s plus 10.5-11.4 s Truman), B about 4 s KIMA (9-12.4 s) plus USFS. Same claimant risk, smaller. Recommendation: private upload of the long, check claims 24 h before scheduling.

## 9. For the producer
Not approved/scheduled: title, hashtags, time need the owner's explicit yes. Optional polish before scheduling: replace the 0:43-0:47 deputy shot, reduce the repeated summit aerial (2:15-2:39), decide on the 9.1 s references card. None of these blocks a PASS.
