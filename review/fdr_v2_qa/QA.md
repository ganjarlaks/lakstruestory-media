# QA: Roosevelt v2 package (1 Jan 2027)
Method: 211 long-video frames at 2.5 s intervals in 9 contact sheets (all viewed), cut detection (62 hard cuts), per-second saturation trace, full-size frames of cards and the weakest shots, ebur128 true-peak and LUFS on every file, full decode of every file, 2.5 s frame sheets of each Short, audio MD5 v1 vs v2. Videos not changed. Not every shot start was individually inspected (dissolves and blurred pillar-box backgrounds hide many cuts); timecodes are from the 2.5 s grid, so +/- 2 s.

## VERDICT: FAIL for release. Do not send to owner as "fixed".
The picture is clearly better than a 320x240 source, but the owner's two asks are only partly met: a number of shots are still poor, several are still effectively black and white, and the colourisation has visible instability (blue or orange faces, colour that changes inside one shot). Shorts also fail on description text. Fixes are listed at the end.

## LONG (fdr_long_v2_1080p.mp4)
| Item | Result | Evidence |
|---|---|---|
| Runtime 8:00-9:00 | PASS | 528.3 s = 8:48.3 |
| Loudness -16 +/-0.5 LUFS | PASS | measured -16.1 LUFS, LRA 4.1 |
| True peak <= -1.5 dBFS | PASS | -4.8 dBFS |
| Decode clean | PASS | 0 errors, h264 1920x1080 30 fps, aac |
| Opening and 8 Dec speech unchanged | PASS | audio MD5 identical to v1 (104e811...); timeline identical. Opening picture 0:05-0:50 is the same Pearl Harbor shots, now colourised |
| Opening warning card | PASS | 0:00-0:05, warning line present. Text is very small (about 10 px high at 1080p); legible only on a large screen. Note only |
| 4 chapter cards 5.0 s | PASS | 0:50, 2:50, 4:20, 6:47.5 to 6:52.5, each 5 s |
| Closing card / references card 5.0 s | PASS | closing 8:38-8:43, references 8:43-8:48 |
| References card: STANDARD single centred column, no grey note paragraph | PASS | full-size frame checked: logo, title, 10 centred lines, no note |
| Chapters in DESCRIPTION match cards | PASS (minor) | 0:50 / 2:50 / 4:20 / 6:48 / 8:38 all match (chapter four card actually starts 6:47.5, rounds to 6:48) |
| No burned-in third-party marks/captions | PASS with one watch item | none seen on 2.5 s grid. Watch: 6:27-6:37 (FDR at desk) shows a "...BANK" microphone-stand plate, part of the original scene, not an overlay. 3:15 map text ("TIENTSIN, SHANGHAI") is part of the source film graphic |
| Source count 24 vs list | PASS | card lists exactly 24 items; description list agrees (description adds Executive Order 9066 and the 1946 committee as background facts, not footage) |
| Moving footage >= 70% strict visual match | NOT VERIFIED / LIKELY PASS | no stills or graphics (claimed and confirmed visually: no still photos). Narration-to-picture match not audited line by line. NOTES admit illustrative footage for B5-B7 and for the hook/regret/war-declaration audio (roughly 2:50-4:20 Japan passage and 0:05-0:50 opening). Opening uses 45 s of Pearl Harbor footage reused later at 4:25-5:20 and 7:25-7:40. Please treat the match figure as unconfirmed |
| Stills <= 10% | PASS | 0% |
| Description order / <= 5000 chars / hashtags | PASS | warning, summary, chapters, sources, credits (AI voice, Zabriskie CC BY 4.0, colourisation line), 8 hashtags incl #lakstruestory, 2987 chars |
| Rights status honesty | PARTIAL FAIL | see below |
| Thumbnail custom 1920x1080 | PASS (size) | 1920x1080 jpg |
| Thumbnail colour | FAIL | portrait is black and white, only the text is yellow. Owner asked for ALL video colour; if the thumbnail counts, recolour or swap the portrait |
| ALL shots colour | FAIL | see list below |
| Colourisation plausible, no flicker | FAIL | see list below |
| No poor shots | FAIL | see list below |

### Shots that are still black and white, grey or effectively uncoloured
- 1:57-2:00 harbour with two soldiers (grey, B&W)
- 2:12-2:14 sailors on battleship deck (pure B&W)
- 3:20-3:24 aircraft and portrait posters, and 3:22-3:24 officer in doorway (near grey)
- 5:47-5:49 Congress seen from above (near grey while 5:45 of the same footage is blue)
- 5:17-5:19 burning ship (grey), 5:35-5:41 man on roof (grey), 3:32-3:36 white-uniform rank and crowd (bleached yellow-white, not real colour)
- 7:55-8:02 Doolittle carrier deck (grey), 8:25-8:35 funeral crowd and cortege (pale, barely coloured)
- 0:05-0:12 first opening shot and 0:30-0:35 smoke (mostly grey, plausible but reads B&W)
- The NOTES already admit ~114 s, ~135 s (1:54 and 2:15, grey).

### Colour problems (garish, wrong, unstable)
- 2:35-2:40 FDR: face turns strong blue with dark eye sockets and red mouth after an orange 2:17-2:32 version of the same broadcast shot: colour jumps inside one shot. Worst single frame in the film (see 2:37). FAIL, plastic/corpse-like face
- 2:42-2:47 purple/blue wash, figure barely visible
- 2:07-2:10 ghosted double-exposure of a man's face (2:07), then Churchill with blue cast
- 1:20-1:25 violet cast, 1:22 second image ghosted through the first
- 1:27-1:42 the same inauguration frame is held about 15 s with orange-pink balustrade and blue-grey faces; low motion, reads as a near-still. Repetitive and dull
- 3:10 sailor with pink/salmon skin and unreal jersey, 3:17-3:18 barrels OK, 3:35 yellow crowd
- 5:42-5:47 Congress: blue/red shift between consecutive shots
- 5:50 FDR face orange-saturated; 6:00 yellow/purple Congress floor
- 6:45-6:47 three men with violet hands; 7:17-7:20 the same trio blue-violet then brown between cuts
- 8:02-8:05 red/orange scaffold against white ground looks wrong; 7:22 skin strongly orange/red
- Flags and uniforms: US star roundel 4:15 correct; Soviet/Allied group 8:15 plausible; Japanese officers 3:52 acceptable. 3:15 map flags correct. No wrong flags spotted, but the lower-saturation "tempered" look makes many shots read as tinted monochrome (median saturation is about 6/255; long stretches 6:57-8:02 near 3/255)

### Shots still poor at 1080p (blur, noise, overexposure, smear)
- 0:25-0:28, 4:25-4:28 (and reused 0:12-0:15): vertical, narrow crop of burning Arizona inside large blurred side bars; tiny, soft, unwatchable as a full frame
- 1:42-1:46 harbour aerial: very soft, greyish haze
- 2:07-2:10 ghosted double exposure
- 6:27-6:40 FDR speech (6:30-6:37 and 6:40): washed out, highlights blown, pale yellow-white, nearly no detail
- 6:52-7:03 Hitler-rally footage: near-blank pale frame at 6:52, overexposed fog through 7:03, faint swastika; effectively unwatchable
- 5:00-5:10 Hawaii civilians: pale, low contrast, noisy (acceptable historically but weak)
- 7:40-7:43 shoreline debris: heavy smeared upscale, mushy texture
- 7:05-7:08 damaged ship in dim brown smear
- 8:20-8:23 (about 3 s): a pure smeared, abstract, damaged-film frame, not readable (see 8:20)
- 6:30-6:35 and 3:55-4:02 dim, crushed shadows
- 1:00-1:03 bench couple: low resolution, smeared
- Overall: the 4:3 footage sits in a small pillar-boxed window with heavy blurred fill; only the 1080p-native items (3:15 map, 7:10-7:17 seaplane, 4:02-4:18) look properly sharp. Most others are soft 640x480 upscaled

Count of shots judged poor or unwatchable: about 12 of 86 (roughly 70 s); another 15 or so are weak but usable. The v1 complaint ("too many unwatchable shots") is reduced, not resolved.

### Rights honesty (description and references)
- FDR Library, NARA, US Navy, OWI, Kaneohe: described as US federal works. PASS
- The Battle of China (1944) and Know Your Enemy: Japan (1945): the source list correctly names them "US War Department films", but the rights note lists only "FDR Library, National Archives, US Navy, Office of War Information" and does not name the War Department. They are US Army productions and generally public domain, but The Battle of China contains captured Japanese and Chinese newsreel material that may not be a federal work. The note should name the War Department and avoid saying every shot is a federal work. PARTIAL
- Castle Films "News Parade": correctly described as a commercial release with a public-domain label from the Internet Archive. A label is not proof; copyright renewal status is unchecked. Honest wording, residual risk
- Universal newsreels: same wording. Universal newsreels are in the National Archives public-domain collection, so lower risk
- The statement is honest; the weak point is the missing War Department name and the unverified Castle Films status

## SHORTS (A B C D)
| Item | A | B | C | D |
|---|---|---|---|---|
| Length <= 30 s | PASS 27.0 | PASS 27.3 | PASS 23.2 | PASS 27.3 |
| 1080x1920, decode clean | PASS | PASS | PASS | PASS |
| No opening card, hook at frame 0 | PASS (caption "A date which will live in infamy" at 0:00) | PASS | PASS | PASS |
| Loudness -16 LUFS | PASS -16.0 | PASS -16.0 | PASS -16.1 | PASS -16.0 |
| True peak <= -2.0 | PASS -5.2 | PASS -4.9 | PASS -4.6 | PASS -5.1 |
| Footer A TRUE STORY + title | PASS | PASS | PASS | PASS |
| 3.4 s voiced closing card | PASS, audio present in final 3.4 s | PASS | PASS | PASS |
| Captions aligned | PASS with gaps: A blank caption at about 6.0 s; B blank at 3.0 s, 7.5 s, 9.0 s, 18.0 s; D blank at 7.5 s and 15.0 s (short pauses in the voice) | see A | PASS | see A |
| Same title as long | PASS | PASS | PASS | PASS |
| Stills <= 3 s | PASS (no stills) | PASS | PASS | PASS |
| All colour | PARTIAL FAIL: 0:00-0:06 near-grey Pearl Harbor; 0:15-0:22 washed pale-yellow FDR | PARTIAL: 0:04-0:06 Congress near grey | PARTIAL: 0:00-0:03 pale bleached civilians | PASS (blue-ish but coloured) |
| Watchable | FAIL: 0:04-0:08 narrow vertical Arizona crop, 0:15-0:22 blown highlights | PASS, dark 0:00-0:03 | PASS, but 0:00-0:03 pale | PASS; 0:09-0:15 and 0:15-0:22 soft |
| No burned-in marks | PASS | PASS | PASS | PASS |
| Description has "Sources are credited in this description." | FAIL | PASS | FAIL | PASS |
| Colourisation line | PASS | PASS | PASS | PASS |
| Ends #Shorts + #lakstruestory | PARTIAL: #lakstruestory is the first tag, #Shorts last. Decide whether order matters | same | same | same |
| No internal planning text | PASS | FAIL: begins "SHORT B (new, 08:00 JKT). Angle: ..." | PASS | FAIL: begins "SHORT D (new, 01:00 JKT next day). Angle: ..." |

Other Shorts notes
- Caption style in C (plain white, no yellow keywords, larger gap above) differs from A, B and D (yellow highlighted keywords). Make consistent.
- Footage window is about 1080x610 in the centre with blurred fill above and below; fine per the Lennon framing, but soft sources look weaker here.
- Short B: "Hopkins / Grace Tully dictation / James at his side" is the only new claim block; text matches the long script as far as the captions show. Not fact-checked against the script beyond captions.
- NOTES.txt schedule (A 05:00, B 08:00, C 23:00, D 01:00 next day) differs from the locked slots in the owner lock (A 08:00 JKT YT + TikTok, B 23:00 YT only). The four-Shorts standard (STANDARD-FOUR-SHORTS-PER-LONG-2026-12-31.md) governs; I could not read it here, so Producer must reconcile before proposing times. Nothing may be scheduled without the owner's yes.
- NOTES.txt quoted true peaks (A -2.5, B -2.1, D -2.3) do not match measurement (-5.2, -4.9, -5.1). The real values pass; the notes are wrong.

## Required fixes before the owner sees it
1. Re-grade or replace: 2:35-2:40 (blue face), 2:42-2:47, 2:07-2:10, 6:27-6:40, 6:52-7:03, 8:20-8:23, 4:25-4:28, 7:40-7:43, 7:05-7:08, 1:42-1:46.
2. Colour the remaining B&W shots (1:57, 2:12, 3:20-3:24, 5:17, 5:35-5:41, 5:47, 7:55-8:02) or swap them for colour footage; stabilise colour between 2:17-2:40 and 5:42-5:49.
3. Thumbnail: recolour the portrait or state that a B&W portrait is accepted.
4. Rights note: name the War Department and Army films, and soften "all government films are federal works" for The Battle of China.
5. Shorts: remove the planning lines from B and D descriptions; add "Sources are credited in this description." to A and C; reorder hashtags if required; fix A 0:04-0:08 and 0:15-0:22; unify C captions; correct NOTES.
6. Fix the NOTES.md statement "Colours are tempered... 91% colourised" honestly: several of those shots remain near-monochrome.
