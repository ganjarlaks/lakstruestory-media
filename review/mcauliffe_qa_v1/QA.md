# McAuliffe package QA v1 (1 Jan 2027)
Files measured: review/mcauliffe_long_v1/mcauliffe_long_v1_1080p.mp4 and review/mcauliffe_shorts_v1/mcauliffe_SHORT_{A,B,C,D}_new_v1_1080x1920.mp4. Nothing changed.
Method: ffprobe, ffmpeg ebur128 (true peak), full decode, faster-whisper (small and medium) ASR, 1 frame per 5 s contact sheets of the long, 1 frame per s sheets of each Short, pixel scan of the caption band at 10 fps. No shot ledger shipped with the package, so visual-match % is a reviewer estimate.

## VERDICT: NOT READY. 2 hard fails (burned-in source caption in the long and in Short D), 1 strict-match shortfall, 2 owner waivers needed.

## LONG
| Item | Result | Finding |
|---|---|---|
| Runtime 8:00-9:00 | PASS | 530.03 s = 8:50.0 |
| -16 +/-0.5 LUFS | PASS | -16.2 LUFS integrated |
| True peak <= -1.5 | PASS | -3.0 dBFS |
| Decode clean | PASS | no errors. 1920x1080, 30 fps, AAC 48 kHz stereo. 0.73 s of black at 452.0-452.7 s (7:32) inside footage, minor |
| Narration / ASR | PASS with listen-check | Script reads as written, no dropped words. ASR renders "Morton Thiokol" as "Morton Tiokal" and "Joe Acaba" as "Joe Acapa": cannot judge by ASR, owner should listen at 3:24 (204 s) and 8:14 (494 s). Christa / Krista rendering is correct |
| Facts | PASS | Launch 28 Jan 1986 (narration "came at 1138" over the real NASA audio, EST not spoken), 73 s, 46,000 ft, nearly twice speed of sound, 36 F pad, smoke <1 s, flame at 59 s, crew names (Scobee, Smith, Onizuka, Resnik, McNair, Jarvis, McAuliffe), born 1948, Concord High from 1982, Reagan announced 27 Aug 1984, ~11,000 applied, Bush announced 19 Jul 1985, Morgan backup, reported to JSC 9 Sep 1985, launch slips from 22 Jan, Thiokol teleconference 27 Jan, 53 F recommendation, management reversal, Rockwell ice warning, Rogers members (Armstrong, Ride, Yeager, Feynman), Feynman 11 Feb hearing, joint ~28 F, report 6 Jun 1986, crew cabin fall 2 min 45 s, 2 y 8 m grounding, Discovery 29 Sep 1988, Morgan astronaut 1998 and Endeavour Aug 2007, Challenger Center 1986, Arnold and Acaba 2018, age 37. No error found |
| Moving real footage >= 70% strict match | FAIL (estimate ~60-65%) | Good match: 0:20-1:00 launch, 2:20-3:10 training, 4:10-5:30 close-out and disaster, 5:33-6:28 Reagan, 8:00-8:40 ISS lesson. Weak/loose: 1:13-2:20 (72 s; birth, college, Concord, Reagan announcement, selection told over 1953 classroom film and generic training footage), 3:22-4:10 (48 s; Thiokol teleconference over booster hardware), 6:32-7:25 (53 s; Rogers Commission and Feynman over debris and hardware), 7:25-8:00 (Morgan, Challenger Center over STS-26/STS-118 launch footage). Short of 70% on strict reading. Owner judgement or waiver needed, or builder supplies a shot ledger |
| Stills <= 10% | PASS | 0 stills; only cards |
| No unnecessary data graphics | PASS | none added. Shuttle debris-map frames at 6:40 and 7:15 are inside NASA source footage |
| No burned-in third-party marks | FAIL | Source caption "TOTAL TIME ELAPSED 32 SECONDS / 40 SECONDS" from the Challenger Center clip is visible at about 507.2-508.3 s (8:27-8:28), with the split-screen cropped mid-frame. No network logos, end credits or NASA bugs seen elsewhere. The STS-118 countdown clock at 7:45 is in the scene, fine |
| Real-sound moments | PASS | NASA PAO launch audio (0:20-0:58, 4:10-4:45), flight-director audio, Reagan address (5:40-6:28), McAuliffe / Arnold lesson audio (2:11-2:19, 8:14-8:35), all NASA or NARA originals; narration returns cleanly |
| Opening warning card | PASS | frame 0, "includes real footage of the Challenger disaster. No human remains are shown. Viewer discretion is advised." Matches description |
| Chapter cards | PASS | at 68.4 s, 140.0 s, 202.1 s, 391.2 s (1:08, 2:20, 3:22, 6:31), each about 5 s |
| Closing card | PASS | 8:40-8:45, "She went to space to teach. The lesson came from the ground." plus logo. Wording is a little opaque ("from the ground"), editorial choice |
| References card 5.0 s, STANDARD layout | PASS | 525-530 s, single centred column, 11 lines, logo and RESEARCH REFERENCES heading as in Cosby v4, no grey note paragraph |
| Chapter timecodes in DESCRIPTION | PASS | 0:00, 1:08, 2:20, 3:22, 6:31, 8:40 match |
| Description order and limits | PASS | warning, summary, chapters, sources, (About the pictures), credits, hashtags. 3,287 chars. 10 hashtags incl #lakstruestory. AI voice and Zabriskie CC BY 4.0 credited |
| Disclosures | PASS | 1953 Prelinger film standing in for school years, and no Feynman demo film (booster and O-ring NASA footage shown) both stated |
| 14 distinct sources vs 20 | WAIVER NEEDED | Description lists 12 items (10 film/video items incl. two NARA training films, plus Rogers report and Teacher in Space history); references card shows 11. NOTES says ~14 but the lists do not show 14. Gap to 20 is 8. Builder says public domain pool is exhausted; I did not verify the reachable pool |
| Thumbnail 1920x1080 custom | PASS | 1920x1080 JPEG. Shows "The First Teacher In Space" (capital In) while TITLE.txt and all cards use lowercase "in". Make consistent |

## SHORTS
| Item | A | B | C | D |
|---|---|---|---|---|
| Length <= 30 s | PASS 26.5 | PASS 26.6 | PASS 29.4 | PASS 23.8 |
| 1080x1920 | PASS | PASS | PASS | PASS |
| LUFS (-16) | PASS -16.0 | PASS -16.0 | PASS -16.1 | PASS -16.0 |
| True peak <= -2.0 | PASS -5.6 | PASS -5.3 | PASS -5.6 | PASS -5.5 |
| No opening card, hook at frame 0 | PASS | PASS | PASS | PASS |
| Footer A TRUE STORY + title | PASS | PASS | PASS | PASS |
| One 3.4 s voiced closing card | PASS (3.4 s, "Watch the full video at our channel" heard) | PASS (heard) | PASS (heard) | PASS (heard) |
| Stills <= 3 s | PASS none | PASS none | PASS none | PASS none |
| Third-party burned-in marks | PASS | PASS | PASS | FAIL: source "TOTAL TIME ELAPSED 32 / 40 SECONDS" visible about 8.8-9.8 s |
| Captions vs speech | WARN | WARN | WARN | WARN |
Caption gap detail (caption band empty 0.4-0.7 s at phrase joins, from pixel scan): A 3.1-3.6, 8.2-8.8, 14.3-14.7, 16.8-17.2. The reported gap at ~17 s is 0.4 s, between "it was over" and "This is the story", a crossfade not a hole. B 2.3-2.7, 8.7-9.0, 14.2-14.6, 16.2-16.7, 18.5-18.9. C 2.9-3.6 (blank while "Thiokol" is spoken, 0.7 s), 10.6-11.2, 13.3-13.8 (blank over "boosters might"), 18.7-19.0, 20.6-21.0, 25.7-26.0. D 3.4-3.7 (blank over "Acaba"), 8.7-9.5, 14.5-15.2 (astronaut's real speech, no narration), 17.8-18.3 (blank over "Christa McAuliffe"). Worth tightening for C and D.
Other Shorts items:
- Title identical to long ("Christa McAuliffe : The First Teacher in Space"): PASS (TITLE.txt and footers).
- Description has "Sources are credited in this description.", ends with #lakstruestory ... #Shorts (7 tags), no planning text: PASS for A-D.
- Four different hooks: PASS (A "On the morning of January 28, 1986...", B "At a public hearing on February 11, Feynman...", C "On the night of the 27th, engineers at Morton Thiokol...", D "In 2018, astronauts Ricky Arnold and Joe Acaba..."). B and C start mid-story with no Challenger context in the first seconds (B: Feynman unintroduced), so they are weaker as cold hooks.
- Short B shows booster hardware and a glowing engine-test frame, not the Feynman demo. The Short B description does not disclose this (the long does). Suggest one line: "No film of the demonstration is used; pictures show booster hardware."
- Short A description says Prelinger 1953 film "where used" though no Short uses it. Harmless; could be trimmed.
- Short D: the middle 9 s is the astronaut's real ISS audio (legit NASA / Challenger Center), not narration.

## Required before owner review
1. Long: remove or crop the source caption at 507.2-508.3 s (trim that shot or crop the half-frame).
2. Short D: same clip, remove or crop at 8.8-9.8 s.
## Owner decisions
3. Strict visual match about 60-65% vs 70% target: accept or ask for a ledger and replacement of 1:13-2:20, 3:22-4:10 and 6:32-7:25.
4. Source count 12 listed (11 on card) vs 20: waiver needed.
5. Title case "in" vs thumbnail "In".
6. Optional: caption gaps in C and D, Short B disclosure line, and a listen-check of "Thiokol" and "Acaba".
