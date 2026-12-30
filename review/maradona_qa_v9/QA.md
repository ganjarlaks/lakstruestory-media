# QA: Maradona long v9 and Short A v8, 30 Dec 2026 (commit a926dc0)
Files: review/maradona_long_v9/maradona_long_v9_1080p.mp4 and review/maradona_shorts_v8/maradona_SHORT_A_v8_1080x1920.mp4. Method: ffprobe, full decode, ebur128 + true peak, contact sheet every 3 s over the long (161 frames, all viewed), 1.5-2 fps sheets over every goal window, full-res frames of the watermark/bug frames, faster-whisper transcript of the long (+-0.2 s) matched against the ledger, ledger reproduced by script, Short at 2 fps. Not done: listening pass; no Content ID access, so claim risk is by picture and source, not verified. Frame samples deleted.

## VERDICT
- LONG v9: FIX FIRST (small, picture-only fixes, runtime unchanged). Real progress: goal footage is the hook, both goals are really shown, no data/quote/VAR/date cards, no stills, strict match about 63% (v8: about 30-35%). Blockers: (1) a website watermark plus ATC logo in two windows, (2) BBC score bug in four windows, (3) DESCRIPTION.txt is missing from review/maradona_long_v9/ and the v8 text is now false, (4) references card lists photographs that are no longer in the film. A PRIVATE claim-test upload of the current file is acceptable now: the fixes are crops/swaps with the same durations, so Studio claim timestamps in section E stay valid.
- SHORT A v8: FIX FIRST (one minor item): BBC score bug visible 0-9 s (small). Everything else PASS.

## A. Long v9 item table
| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Decode | PASS | zero errors; h264 1920x1080 30 fps + aac |
| 2 | Duration 8:00-9:00 | PASS | 481.9 s = 8:01.9 (1.9 s margin over 8:00; do not trim more than 1.9 s) |
| 3 | Loudness / TP | PASS | -16.0 LUFS, LRA 6.7, TP -5.2 dBFS (limit -1.5) |
| 4 | Cards 5.0 s | PASS | pixel-level edges: open 0-5, ch1 33.8-38.8, ch2 101.2-106.2, ch3 168.6-173.6, ch4 361.2-366.2, closing 458.9-463.9, refs 463.9-481.9 (2 x 9 s) |
| 5 | Chapters in DESCRIPTION match cards | CANNOT CHECK, FILE MISSING | no DESCRIPTION in v9 folder. v8 chapters (0:34, 1:41, 2:49, 6:01, 7:39) equal the v9 card edges, so they are right if reused |
| 6 | Graphics only open+warning, 4 chapter cards, closing, refs | PASS | no data/quote/date/VAR card in any frame. Opening card carries the warning line. Note: closing card is a text card ("A handball, and a masterpiece. Both are in the record.") as in v8 |
| 7 | Stills <= 10% | PASS | 0 stills (ledger has no G block); 0% |
| 8 | Third-party marks | FAIL | see C |
| 9 | Ledger accuracy | PASS | 84 rows reproduce 481.9 s; spot checks right: HOOK BBC_G1 33-39 shows the handball at film 6.0 and ball in net about 8.5; NLIFE 82+ jump at film 203.7 = src 90.4 and ball in net about 204.6 as NOTES says; NGOAL goal at about 275.5. Ledger has no card rows (fine) |
| 10 | Source count, honest numbers | PASS with correction | 20 source codes = 19 files, about 10 originators (BBC 6 files, NOS 4 files, FIFA 2, Víctor Hugo Morales/ATC 2, RTVE, Badia y Cia, Falklands films 3). Builder says "about 248 s of 482 match feed": that figure includes NOS Napoli/biography clips. By my count 1986 match picture = 182 s (157 s match-day/goal footage + 25 s final), BBC studio 50 s, BBC Archive Lineker 35 s, FIFA gala 7 s. Use these in reports |
| 11 | Strict visual match >= 70% | FAIL (waiver W1) | about 63%, see B |
| 12 | Opening card = description first line | CANNOT CHECK | description missing; card text is the Falklands/death warning as in v8 |
| 13 | Refs card truthful | FAIL | lists "Photographs: El Gráfico, Fumagalli, Chprintzer via Wikimedia Commons": no photo is in v9. Omits FIFA TV 1986 footage (M18) and the NOS 1986 match items (card says "NOS two reports, November 2020" only) and the Víctor Hugo Morales web-video source. Fix text, same two 9 s cards |

## B. Visual match (shot by shot against the transcript)
Picture time excluding cards = 433.9 s. Strict MATCH (picture shows what the line says at that moment) = 273.9 s = 63.1%. Partial/generic = about 128 s (29.5%). Clear mismatch = about 32 s (7.3%). Builder did not measure; v8 was about 30-35%. Still below 70%, so waiver W1 is needed, but this is a real improvement.
Matches worth naming: HOOK 0:05-0:11 handball + goal; S01 pregame in the Azteca; S02 Villa Fiorito street; S06/S06b war footage; S12 first goal (build-up 3:18-3:23, jump 3:23.7 under "Maradona and Shilton went up for the ball together" 3:23-3:26, ball in net 3:24.6, replay 3:26); S14 reporters/Maradona interview; S15-G2LIVE second goal run 4:16-4:38 under the defender names; LINEK, ROBSON, KEEGAN, TROPHY, S23 Napoli.
Mismatches (timestamps are film time):
| Film time | Line | Picture | Grade |
|---|---|---|---|
| 2:19-2:29 (S07c) | defeat brought down junta, Alfonsín, democracy | British artillery, Union flag, dissolve | mismatch |
| 6:06-6:13 (S16b) | VAR first used 2018 | Maradona raising arm 1986 + Argentine TV referee shot (watermarked) | mismatch |
| 6:51-6:57 (S19b) | August 2005 own TV show | Badia y Cia 1987 interview | mismatch (wrong year) |
| 6:57-7:00 (S20n) | Peter Shilton called the apology too little | England staff, shorts number 13 (not Shilton, who wore 1) | mismatch, misleading |
| 7:16-7:21 (S22) | Maradona died, age 60 | young Maradona in Boca shirt | generic |
Partial/timing (not defects, for honesty): 2:07-2:19 Belgrano/surrender lines over generic war film; 2:53-3:15 referee/Shilton/"won its group" lines over pre-match crowds and line-up graphics; 3:52-4:01 linesman/FIFA-instruction lines over referee-argument and Argentine celebration; 5:26-5:36 Lineker goal: the header only appears at about 5:35.5, about 5 s after the line "headed in a cross"; 5:49-5:56 "passed to Burruchaga" over trophy ceremony (no goal exists in the source set); second goal lands about 2.5 s after the word "scored" (4:35.5 vs 4:32.9). Hook radio-call audio: captions translate the Spanish and the picture is the goal itself, so W4 of the v8 QA (radio over interview pictures) is resolved for the hook; CALL1 radio is now over the actual celebration/replays.

## C. Goal footage and rules
2. Goal footage: PASS. First goal at the HOOK (0:05-0:11: 0-0 build-up, handball jump 0:06, ball in net, 1-0) and again at 3:18-3:27 on the narration line with a replay angle at 3:26. Second goal: 22.6 s continuous run from the centre circle (4:16.1) to the net (about 4:35.5), a 5.1 s FIFA replay (4:38.7) and the Argentine TV replay (4:43.8-4:51.5). Lineker goal 5:26.5-5:36.
4. Third-party burned-in marks:
- DEFINITE VIOLATION: Víctor Hugo Morales web watermark "www.victorhugomorales.com.ar" (translucent, lower third) plus ATC channel logo (top right) in VHM2 windows 4:43.8-4:51.5 (7.7 s, S16c) and 6:09.6-6:13.1 (3.5 s, S16b). The VHM1 windows (3:39-3:48, 3:55-4:04) were delogo'd and show no mark. Fix: apply the same crop/delogo as VHM1, or swap S16c for NGOAL/M18 replay already in the film (4:38 M18 is clean), and S16b for the NOS/BBC clip.
- SCORE BUG "ARG 1-0 ENG" etc. (modern flat style, top-left of the 4:3 picture, about 7% from the top edge, 120 px wide) in BBC_G1 and BBC_LIN: HOOK 0:05-0:11; CALL1 3:27.6-3:39 (BBG1 49-61); S17 5:26.5-5:36.2 (BBLIN, reads 2-1); S20bn 7:00.5-7:07.5 (BBG1 44-51, faint at 7:06). Total 34.2 s. Judgement: it is a burned-in third-party ticker, so it violates our rule; it is small, at the edge, and covers no action. Recommend crop-zoom 1.13 anchored to the bottom of the source picture (loses the top 11%: stands only; the handball at 0:06 sits about 40% down and survives), applied to those four windows and the same BBG1 frames in the Short. Blur is the fallback, worse looking. Not a reason to hold the private claim test.
- Minor: small hatched broadcaster mark top right of BBC_FIN 5:39-5:57 (about 25 px, one corner). Include in the same crop treatment (BBFIN crop top-right 3%).
- Minor glitches: ghost panel/wipe fragments from the NOS source at 6:06-6:07 (blue 3D panel at right of frame) and a half-transparent rectangle during a crossfade at 5:28.5. In-picture broadcaster line-up graphics at 2:54-2:58 and 3:12 (INGLATERRA/ARGENTINA name lists with portraits) are part of the BBC pre-match picture, not ours; acceptable but they are third-party captions, so a crop or a swap of those two 3 s shots is cleaner. Stadium boards (Bata, Seiko, Canon, Coca-Cola, Opel, JVC, Philips, Camel, Gillette) are in-scene, same as v8.
- Colour: childhood footage at 0:39-0:44 and 1:03 carries a strong purple/magenta cast (0:42 and 1:03 especially). Not a rule item; consider neutralising on the next pass.

## D. DESCRIPTION and notes
review/maradona_long_v9/DESCRIPTION.txt does not exist (only NOTES.md, SHOT_LEDGER.tsv, gen_plan_v9.py, the mp4). Needed before any upload. If v8's text is reused it is wrong: it says match pictures are limited to about 35 s from NOS and BBC match material is audio only (v9: 182 s of 1986 match picture incl. BBC live and FIFA TV pictures), lists six Commons photographs not in the film, and says "cards made by the channel show facts for which no footage was found" (no such cards now). Credits must name BBC live broadcast pictures, FIFA TV, NOS 1986 footage, Víctor Hugo Morales (Argentine TV) video. Title must stay exactly "Diego Maradona : The Hand Of God"; chapters 0:34, 1:41, 2:49, 6:01, 7:39 (card edges above).

## E. Claim-risk map for Studio matching (film time of the v9 file)
HIGH = 1986 world-feed pictures that FIFA claims against compilations; MED = BBC live/studio and FIFA gala; LOW = Falklands, RTVE, Badia, NOS 2020 Napoli.
| Film window | Length | What | Source | Risk |
|---|---|---|---|---|
| 0:05-0:24.1 | 19.1 s | hook goal + pregame walk-out | BBC_G1 + BBC_PRE | HIGH (0:05-0:11), MED rest |
| 0:27.5-0:30.8 | 3.3 s | pregame | BBC_PRE | MED |
| 1:36.4-1:41.2 | 4.8 s | players walk out | BBC_PRE | MED |
| 2:53.6-4:04.4 | 70.8 s | pre-match, first goal + replays, celebration, referee, Argentine TV | BBC_PRE, NOS_LIFE 82-96, BBC_G1 49-61, VHM1, NOS_HAND | HIGH for 3:18-3:45 (about 27 s: first goal and replays) and 3:48-3:52, 3:55-4:04; MED rest |
| 4:16.1-4:51.5 | 35.4 s | second goal run 22.6 s (4:16.1-4:38.7), FIFA replay 5.1 s (4:38.7-4:43.8), Argentine TV replay 7.7 s | NOS_GOAL, M201808 (FIFA TV), VHM2 | HIGH, the one most likely to be claimed |
| 5:26.5-5:36.2 | 9.7 s | Lineker goal | BBC_LIN | HIGH-MED |
| 5:36.2-6:01.2 | 25.0 s | final: cup lift, ceremony | BBC_FIN | MED |
| 6:06.2-6:13.1 | 6.9 s | Maradona + referee replay | NOS_HAND, VHM2 | MED |
| 7:00.5-7:07.5 | 7.0 s | referee, celebration | BBC_G1 44-51 (re-use of the hook source, overlaps CALL1 celebration 49-51) | HIGH-MED |
| 4:51.5-5:26.5 | 35.0 s | Lineker interview | BBC Archive | LOW-MED |
| 6:13.1-6:43.7; 6:57.3-7:00.5; 7:07.5-7:11.5; 7:26.3-7:38.9 | 30.6 + 3.2 + 4.0 + 12.6 = 50.4 s | Robson, Keegan studio, England staff | BBC_END | MED |
| 6:43.7-6:50.7 | 7.0 s | Maradona at the gala | FIFA Player of the Century 2000 | MED |
Sum of 1986 match picture = 182 s (157 + 25). Audio claims to expect: BBC commentary under G2LIVE (4:32.9-4:38.9) and TROPHY (5:43-5:49), radio call under HOOK/CALL1, Lineker audio 4:51-5:26. If Studio claims the 4:16-4:51 block, trim in Studio; the story still works because NGOAL 4:16-4:38 can be shortened to the 10 s run.

## F. Short A v8 (25.14 s, 1080x1920)
| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Decode | PASS | zero errors; h264 1080x1920 30 fps + aac |
| 2 | Length <= 30 s | PASS | 25.14 s |
| 3 | Loudness / TP | PASS | -16.1 LUFS, TP -4.8 dBFS (limit -2.0), LRA 3.7 |
| 4 | Hook = goal footage | PASS | frame 0 is the 0-0 build-up; handball jump about 1.0 s; ball in net about 3.5 s; 1-0 at 3.5 s (BBC_G1 33-38) |
| 5 | First caption at 0.00 s | PASS | "The goal was with" visible at 0.00 s (translation of the radio call); narration "The goal was allowed" starts about 5.3 s with its own captions at 5.5 s, aligned within 0.2 s on spot checks |
| 6 | No opening card | PASS | none |
| 7 | Footer | PASS | gold "A TRUE STORY" and "Diego Maradona : The Hand Of God" on every narrated frame |
| 8 | Single combined closing card | PASS | 21.75-25.14 = 3.39 s, title + LTS icon + "Watch the full video at our channel", nothing else; matches assets/templates/SHORTS_CLOSING_CARD_TEMPLATE_OWNER_2026-12-30.png layout (title top, icon, caption below) |
| 9 | Spoken closing line | PASS | whisper hears "Watch the full video at our channel" at 22.4-23.8, inside the card (card begins 21.75) |
| 10 | Same title as long | PASS | "Diego Maradona : The Hand Of God" |
| 11 | Third-party marks | FAIL (minor) | BBC score bug visible 0-9 s inside the small picture window (0-0/1-0 ENG), no ATC/web watermark. Fix with the same crop as the long; the picture window is small so crop-zoom 1.13 is safe |
| 12 | Picture/narration | PASS | 5.5-9 s referee/England player vs "allowed, remembered as the Hand of God" (BBC_G1 44-51, also bug); 9-13 s walk-out vs "when Argentina met England"; Falklands film vs invasion lines |
Short claim map (same sources as the long): 0-9 s BBC live world-feed (HIGH-MED, 9 s), 9-13.4 s BBC pre-match walk-out (MED, 4.4 s). Falklands film 13.4-21.75 LOW. About 13 s of match feed in total.

## G. Waivers and items needing the owner
- W1 strict visual match about 63% (below 70%); the rest is generic war/period/interview footage and 5 labelled mismatch lines. Own yes needed (the SD-footage waiver does not cover it).
- W2 claim risk accepted by the owner at 14:37 (goal footage is the hook): about 182 s of 1986 match picture; test via private upload and match Studio claims to section E.
- W3 BBC score bug: ask owner to accept a crop-zoom (loses top 11% of the BBC picture) rather than blur.
- Not a waiver, producer action: rebuild with VHM2 watermark windows removed, BBC bug cropped, refs card text corrected, DESCRIPTION written; no runtime change.
- Reused-element note: S20bn replays BBG1 44-51 (also in the Short and overlapping CALL1 49-51); not wrong but repeats footage the viewer has seen at 0:05.
