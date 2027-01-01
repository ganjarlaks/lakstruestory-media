# QA: Apollo 13 package v2 (1 Jan 2027, read-only, producer QA)
Title under test: "Jim Lovell : Apollo 13 Survival Mission". Files: apollo13_long_v1/apollo13_long_v2_1080p.mp4 (500.17 s), four Shorts (A, B-new, C = shorts_v1/SHORT_B, D-new).
Method: ffprobe, ebur128/loudnorm, full decode, faster-whisper small.en over the whole long, medium.en over the new narration (84-210 s) and all Shorts, contact sheets (5 s grid whole long, 1 s grid at the 3 earlier-QA burned-caption windows and the chapter cards, 1 s grid for each Short), freezedetect for cards/stills, luminance ramp at chapter cards. Evidence images in evidence/.

## VERDICT: FIX FIRST (small). Long v2 PASSES. Shorts: 3 of 4 pass on picture/audio; text fixes needed on descriptions, one content fix on Short C.

## LONG v2
| Item | Result | Finding |
|---|---|---|
| Title exact in TITLE.txt | PASS | byte-identical to the brief |
| Title in DESCRIPTION.txt | PASS | description does not repeat the title line itself; it is in TITLE.txt (same as earlier packages) |
| Opening card, thumbnail | PASS WITH NOTE | words match; both are typographically split (card: "Jim Lovell" small italic over "Apollo 13 Survival Mission"; thumbnail: "Jim / Lovell / Apollo 13 / Survival Mission"), so the colon is not rendered. Owner asked for "exactly" the title: confirm the split design is fine or ask the builder to show the colon. |
| Genesis reading gone from 1:24-3:28 | PASS | ASR of 84-210 s: new narration only (Collins/Apollo 8 ... splashdown), then "By 1970..." at 201.9. No Genesis verses anywhere in the film. Line at 81-87 ("read from the Book of Genesis in a broadcast from lunar orbit") is narration, not audio |
| Borman sign-off 13 s at ~2:56-3:09 (ASR 176.3-189.9) | PASS (acceptable) | introduced by the narration ("Borman, who ended the broadcast with this message"), contains no Genesis text, 13 s not 2 min; picture is Earth footage. Nothing boring left |
| Runtime 8:00-9:00 | PASS | 500.17 s = 8:20.2 |
| Loudness / true peak | PASS | -16.07 LUFS, TP -4.52 dBFS (window 1:24-3:28 alone -15.9 LUFS, LRA 2.8). No silence gaps > 0.8 s, RMS trace across both splice points (87 s and 206-210 s) shows no drop-out |
| Decode | PASS | clean, 1920x1080 30 fps H.264 + AAC 48k, 90.6 MB (< 100 MB) |
| New narration pronunciation (ASR) | PASS | medium.en reproduces all lines incl. Collins, Anders, Earthrise, Saturn V; only digit-vs-word differences. Patuxent River, "Behind the Moon", Swigert/Haise fine on medium.en (small.en mis-hears Patuxent, Swigert, Haise, Cortright, "Behind": ASR weakness, same as earlier QA) |
| Facts of new narration | PASS | Collins cervical-disc operation July 1968 and Lovell replacing him as CMP: correct. NASA told Apollo 8 crew in Aug 1968 to prepare for lunar-orbit flight, official in Nov, before any crewed LM flight (Apollo 9, Mar 1969): correct. Launch 21 Dec 1968, Saturn V, Borman/Lovell/Anders roles: correct. TLI under 3 h after liftoff (about 2 h 50 m): correct. Lovell as navigator with sextant: correct. LOI on Christmas Eve, about 4 min burn behind the Moon: correct. 10 orbits in about 20 h: correct. Earthrise photographed by Anders on the 4th orbit: correct. TV broadcast on the 9th orbit, order Anders, Lovell, Borman, Borman's sign-off words: correct. Splashdown 27 Dec 1968 after 6 d 3 h: correct. "First humans to see the far side with their own eyes": correct. Rest of the script unchanged from the earlier QA (13 Apr 1970, 248,000 mi, 65 V/28 V, Cortright board, medals 18 Apr, d. 7 Aug 2025 aged 97) |
| Every shot real moving footage | PASS | window 1:24-3:28 is NASA JSC-500 and Apollo 8 film only (launch, Earth, lunar surface, Earthrise, star field, control room). Picture/line fit is good (sextant line on star field, Earthrise line on the horizon shot) |
| Stills <= 10% | PASS | stills: 2 NASA bio-sheet documents ~13 s (0:43-0:56), service-module photo ~4.5 s (~4:02), mailbox ~4 s, damage photo ~5 s (~7:30), Lovell portrait ~3 s + closing card backdrop. About 30-35 s = 6-7%; new block added none |
| No burned-in third-party marks/captions/logos | PASS | the 3 earlier problem windows (HQ "VOICE OF ASTRONAUT" supers at ~0:31, ~4:55; end-credit cards; Coca-Cola can) checked at 1 s: clean. 5 s grid over whole film: nothing. (Bio sheets are NASA documents, US government) |
| Chapter timecodes vs cards | PASS WITH NOTE | cards fully visible at 38.2 / 210.0 / 331.4 / 415.8 / closing 490.2, refs card 495.2-500.2 (5.0 s). Description 0:38, 3:30, 5:31, 6:55, 8:10. Chapter 4 is 0.8 s before its card (card fades in 415.7): optional change to 6:56. All others within 0.4 s. 4 chapter cards 5.0 s, refs 5.0 s |
| Description order and size | PASS | warning, summary, chapters, sources, credits, hashtags; 1,923 chars; 9 hashtags incl. #lakstruestory |
| Sources (10 accepted) | PASS | 13 distinct items listed (HQ-200; F.A.C.T.S. B, C, D; Kranz press conference; Gemini XII; JSC-790; JSC-500; 25 Years of Progress; Mission Report; Review Board; audio highlights). AI voice and CC BY 4.0 music credit present. Minor: refs card omits the Kranz press conference that the description lists, and the description omits "NASA photographs" that the refs card lists |
| Housekeeping | NOTE | folder still holds apollo13_long_v1_1080p.mp4 and thumbnail_v1_old_title.jpg next to the v2 files: upload the v2 file and thumbnail.jpg only |

## SHORTS (all four: 1080x1920 30 fps, decode clean)
| Short | Len | LUFS / TP | Card | Result |
|---|---|---|---|---|
| A (08:00 YT+TikTok) | 27.80 s | -16.04 / -5.49 | 3.4 s from 24.4 | PASS on video; description FAIL (see below) |
| B-new (Gemini 12 / Apollo 8 road) | 29.20 s | -16.03 / -5.00 | 3.4 s from 25.8 | PASS on video; description has internal label |
| C (shorts_v1 SHORT_B, Aquarius/CO2) | 25.45 s | -16.07 / -4.87 | 3.4 s from 22.03 | FIX: content |
| D-new (cause of explosion) | 25.20 s | -16.00 / -4.89 | 3.4 s from 21.8 | PASS on video; description has internal label |
All: no opening card, hook on frame 0 (A: real call "Okay, Houston, we've had a problem here"; B, C, D: captioned and voiced from 0.0), <= 30 s, footer "A TRUE STORY" + exact title on every content frame, single 3.4 s voiced closing card (title on 2 lines "Jim Lovell : Apollo 13 / Survival Mission", LTS icon, "Watch the full video at our channel"), spoken line "Watch the full video at our channel" confirmed by ASR in all four, captions aligned to speech (spot-checked every 2-3 s against ASR word times), TP <= -2.0, no burned-in third-party marks, no stills > 3 s (Short D: damage photo ~2.2 s; no stills in A/B/C), title identical to the long in footer, card and TITLE.txt. Short D spoken "28" confirmed with medium.en (small.en hears "20").

Findings:
1. **Short C reads unnaturally (FIX, content).** It jumps from Lovell's real "...one absolutely zero and the other one going down" (cut mid-thought, 0-5.3 s) straight to "Aquarius was built to carry two men..." with no bridge, and ends with "They talked the crew through building it, and the carbon dioxide level fell." The sentence that names the adapter ("On the ground, engineers built an adapter from ... plastic bags, cardboard, a hose ... and tape", long 396.5-405.1) was dropped, so "it" has no antecedent and the visual (square filter) is unexplained. Fix: insert that sentence (adds ~8 s, 25.5 s -> ~33 s, too long: so drop "Now it had to keep three men alive for about four days" or the "square filters" sentence instead) or change the last line to one that stands alone. Hook itself is strong.
2. **Descriptions for Short A and Short C (apollo13_shorts_v1/SHORT_A_DESCRIPTION.txt, SHORT_B_DESCRIPTION.txt) lack "Sources are credited in this description."** (B-new and D-new have it). FAIL until added.
3. **B-new and D-new descriptions start with internal planning text** ("SHORT B (new, 08:00 JKT). Angle: ..." / "SHORT D (new, 01:00 JKT next day, YouTube only). Angle: ..."). Must be removed before anything is pasted. The slot "01:00 JKT next day" for D also differs from the standing slot line (A 08:00 with the long, B 23:00); slot for C and D is an owner decision under the four-Shorts standard.
4. Hashtags: all four end "... #history #Shorts" with #lakstruestory as the first tag. Both required tags are present; if the rule means #lakstruestory must be the very last tag, move it after #Shorts (owner/producer call).
5. Short D starts "On the 13th, Houston asked the crew..." with no month or year on screen or in the voice (description gives 13 April 1970). Acceptable hook, minor context weakness; optional: a date in the first caption.
6. Short B-new: narration splice "...a broadcast from lunar orbit. By 1970..." is clean; it says "read from the Book of Genesis" as narration only, no Genesis audio. Fine.
7. Closing card caption is "Watch the full video at our channel" (matches STANDARD_SHORTS_CLOSING_CARD.md, owner 30 Dec). The 4 Nov lock text quoted "Full video at our channel"; the later owner-supplied card governs.
8. Picture note, Short A 6-8 s: the "Moon landing was gone" line plays over a press-briefing shot of two men; no mark, just a loose visual match.

## Must fix before the owner sees the package
- Short C: add the adapter sentence or rewrite the last line (finding 1).
- Short A and C descriptions: add "Sources are credited in this description." (finding 2).
- B-new and D-new descriptions: delete the internal first line (finding 3).
## Optional
- Chapter 4 to 6:56; make refs card and description source lists identical; decide on rendering the colon on the opening card and thumbnail; remove v1 long and old thumbnail from the upload folder.
Nothing uploaded or scheduled. No video file was changed by this QA.
