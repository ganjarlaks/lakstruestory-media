# QA: Apollo 13 and FDR packages (31 Dec 2026, read-only)
Method: ffprobe/ebur128, shot-by-shot contact sheets (scene cuts plus 8-9 s grid), full-frame checks on suspect frames, ASR (faster-whisper small.en) on all four Shorts and on the Apollo long 0:38-3:48. Not done: full-length ASR of both longs (pronunciation was checked by the builder, not re-run), music-bed gap measurement.

## VERDICTS
| Item | Verdict |
|---|---|
| Apollo 13 long | FIX FIRST |
| Apollo Short A | FIX FIRST |
| Apollo Short B | PASS |
| FDR long | FIX FIRST |
| FDR Short A | PASS (owner call on film-native map/"December 7" title art, see below) |
| FDR Short B | PASS |

## Apollo 13 long ("Jim Lovell : Apollo 13 Mission", 8:28.6)
Pass: length, 1920x1080, -16.0 LUFS, TP -4.5; title format; description order and hashtags (9, #lakstruestory in), chars well under 5000; thumbnail 1920x1080; opening card with warning; chapter cards at 38.2, 218.4, 339.9, 424.3 s (about 4.8-5.0 s) match description chapters (0:38, 3:38, 5:39/5:40, 7:04); refs card 5.0 s; stills about 35 s (7%) with no movie clips; real moving footage well above 70%.
Facts: script checked against public record, no errors found (Mattingly/Duke measles, 248,655 mi, PC+2 burn, 65 V/28 V heaters, Cortright board, Nixon medals 18 Apr, Apollo 14 Jan 1971, Lovell d. 7 Aug 2025). Only quibble: Gemini 7 "more than thirteen days" is right (13 d 18 h); NOTES says about 14.
FIX FIRST:
1. Burned-in captions remain (builder only removed the Swigert one): NASA film super "VOICE OF ASTRONAUT FRED HAISE" at about 30.6-33 s; "VOICE OF ASTRONAUT JIM LOVELL" at about 297.6-301 s. Re-window or crop those shots (same HQ-200 film; also do not use these shots in any Short).
2. The film's own end-credit cards are in the cut at about 470.5-478.5 s ("Production Manager William W. Robbins ... Production Coordinator, NASA", "Produced by A-V Corporation, Houston, Texas for NASA" over an Earth icon). Third-party title cards: cut that window (shot starts at 469.9 s, resumes at about 478.5 s).
3. Source count: 12 families vs the 20 target. Shortfall NOT adequately justified. NOTES blames watermarked/commercial copies, but SOURCES.md lists further clean NASA PD items that were not used (Apollo 12/13 onboard 16mm, Apollo 13 Views of the Moon, Home Safe, HD Resource Reel, Part E/F, Kranz press conference, NARA apollo-pv_1). Use at least some, or the owner must waive with this reason in view.
4. Visual match (minor): Gemini 7 / Gemini 12 lines (about 1:00-1:12) play over Apollo-era Houston control room and launch footage; the Genesis block (2:03 of real audio, 24% of runtime) is on-topic but long. Acceptable if owner agrees, else swap in Gemini XII film for 1:00-1:20.
5. Incidental: a Coca-Cola can is visible in the typewriter shot at about 33 s (product brand in frame). Ideally trim.
Content-ID/real sound: NASA air-ground audio, Genesis and F.A.C.T.S. press conference are US government works; claims in NOTES/DESCRIPTION are consistent. Low risk. Note HQ-200 contains ABC/network windows (421-446 s of source) which the builder says were avoided; the cut shows none.
Music: Floating Cities, CC BY 4.0 credit present and correct.

## Apollo Shorts (24.81 s and 27.30 s, 1080x1920)
Both: no opening card, hook on frame 0 with real audio, footer A TRUE STORY + title, one voiced 3.4 s closing card matching the owner template layout (title, LTS icon, "Watch the full video at our channel"), spoken closing line present (ASR), -16.2 LUFS, TP -4.6/-4.8, title identical to long, hashtags fine, captions aligned (spot-checked against ASR).
- A: FIX FIRST. The Haise "VOICE OF ASTRONAUT FRED HAISE" super is visible at about 9.5-11 s (caption "and the Moon"). Replace that shot. Everything else passes (4 days splashdown correct).
- B: PASS. Lovell press-conference hook, no supers seen.
Note: the 4-Shorts rule (C, D) is not built, as the builder states.

## FDR long ("Franklin D. Roosevelt : The Pearl Harbor Story", 8:52.3)
Pass: length, 1080p, -16.1 LUFS, TP -4.2; 84 shots, no stills (stills 0%), 21 source families (meets 20+); opening card with warning; chapter cards at 49.7, 170.2, 260.9, 408.5 (4.9 s) match description (0:50, 2:50, 4:20/4:21, 6:48); closing 8:38, refs card 9.0 s (standard says 5.0 s; owner call); thumbnail 1920x1080; title correct; description order, 8 hashtags, under 5000 chars; no Castle Films/Universal logos or cards found in the shot-by-shot pass.
Facts: 7 Dec attack, 353 aircraft, Arizona 1,177, 2,403 dead (2,335 military + 68 civilians), 8 Dec address about six minutes, Executive Order 9066, death April 1945: all correct.
FIX FIRST:
1. Newsreel burned-in headline "...JAPANESE ATTACK..." (glowing animated text) at about 335.3-339.9 s: third-party caption, trim.
2. Film-native Japanese-language map intertitle at about 196-205 s and the Oahu / Pearl Harbor map title card at about 6.6-17 s (Castle Films News Parade graphic). Builder flagged these. No logo, but they are burned-in text graphics; I recommend replacing them with live footage if available; owner can accept the Oahu map (it is informative and logo-free).
3. Visual match: 8 Dec speech audio (hook, regret, war declaration) runs over illustrative footage (Capitol-like crowd, 1945 San Francisco UN conference shot at the declaration clip, Yalta close-ups for dictation). The 1945 San Francisco shot is anachronistic under a 1941 audio line: replace. Narration over the Panay/China sequences (about 190-240 s) is plausible.
4. Music bed quiet in B4-B7 (builder says K gap 16-20 dB). Not measured by me; owner/voice-editor should listen to 4:20-6:48.
5. Provenance: Castle Films "News Parade" is a commercial 1942 release, not a US government work; PD status must be confirmed (copyright renewal) and "US government or public-domain" wording in DESCRIPTION should say so. Universal Newsreel is held by NARA (PD). The 8 Dec address audio is a federal-government work; source note should name NARA/FDR Library rather than only "Internet Archive". Content-ID risk: low to moderate for the newsreels, low for the address.
Music: Zabriskie "There's a Special Place for Some People" credited CC BY 3.0; confirm licence version on the track page (many Zabriskie tracks are CC BY 4.0).

## FDR Shorts (27.47 s and 23.24 s)
Both: structure as above (no opening card, hook on frame 0, footer, 3.4 s voiced closing card, spoken closing line), -16.2/-16.1 LUFS, TP -4.8/-4.6, same title as long, captions aligned with ASR.
- A: PASS. Note the first 5 s are the film's Hawaiian Islands / Oahu map and the "December 7" title art from News Parade (no logo). Acceptable; optional swap to live footage. Real audio "a date which will live in infamy" and "a state of war has existed ..." are verbatim; ASR confirms.
- B: PASS. "I regret to tell you that very many American lives have been lost" is verbatim from the 8 Dec address; figures correct.
Not built: Shorts C and D (4-Shorts rule).


# Round 2 (1 Jan 2027)

Method: contact sheets every 2 s of both whole longs (255 and 264 frames), plus 1 fps OCR of both longs outside the cards, blackdetect/ebur128/ffprobe, faster-whisper small.en on both longs and on the five new or rebuilt Shorts (medium.en re-check of FDR 308-344 s), 1.5 s sheets of every new Short. Nothing modified, uploaded or posted.

## Verdicts
| Item | Verdict |
|---|---|
| Apollo 13 long (rev 2, 525ce98) | PASS (two minor notes: Genesis black, description source line) |
| Apollo Short A (rebuilt 512eff0) | PASS |
| Apollo Short B old (= C, unchanged) | PASS |
| Apollo Short B new | PASS |
| Apollo Short D new | PASS |
| FDR long (rev 2, fab1018) | FIX FIRST (one burned-in Castle Films title, one fact) |
| FDR Short A (unchanged) | FIX FIRST (still has the map, December 7 title art and the 1945 shot that the long dropped) |
| FDR Short B old (unchanged) | PASS |
| FDR Short B new | PASS |
| FDR Short D new | PASS |

## Apollo 13 long (8:28.6)
Earlier fixes verified by frames and OCR: Haise and Lovell "VOICE OF ASTRONAUT" supers gone (0:30 now a press conference with no super, 4:55-5:01 control-room shots); end-credit cards gone (7:50-7:58 is cabin and equipment footage); no Coca-Cola can (0:33 is the Moon); Swigert super still gone; no ABC or network windows; no burned-in NASA text anywhere except the NASA biographical-data document, which is a deliberate still (0:43-0:56). OCR on all non-card frames found no other lettering.
Measures: -16.0 LUFS, TP -4.5 dBFS, 508.6 s, 1920x1080. Chapter cards at 38.2, 218.4, 339.9, 424.3 s match the description (0:38, 3:38, 5:39, 7:04); closing 8:18.6 matches "8:18"; refs card 503.6-508.6 = 5.0 s. Description 1,949 chars.
Gemini lines: Gemini 7 line (60.8-67.7 s) now plays over Gemini capsule footage in orbit; Gemini 12 line (67.7-73.4 s) over a Titan launch and the spacewalk; Apollo 8 line over a Saturn V liftoff, then lunar orbit. Match is good. The ASR text matches the script (names Swigert, Haise, Cortright are only ASR mishears; builder's TTS check covers them). Facts unchanged and correct.
Genesis block (87-210 s, 2:03): real Apollo 8 audio with on-topic Apollo 8 lunar footage. It carries black picture from source: 87.4-90.4 s (3.0 s, while "We are now approaching lunar sunrise" plays, which suits it), 116.0-117.9 s (1.9 s mid-reading) and 206.2-210.0 s (3.9 s, of which about 6 s from 203.5 to 209.5 is silent, so it is dead air over black). Total about 9 s black, not 12. Judgement: acceptable in the long, but trimming the tail (203.5 to about 208 s) is a cheap polish; not a blocker. No Short uses the Genesis picture (Short B new only uses the narration line).
Source count (10 film sources vs the 20 target): partly justified, not fully. The real constraint is that the public-domain film record of Apollo 13 is a small pool: HQ-200, F.A.C.T.S. B/C/D, the Kranz press conference, Gemini XII, Apollo 8 Genesis, Go for TLI, crew departure and 25 Years of Progress are used, and the picture varies well (control room, launch, lunar surface, Earth, recovery, press conferences, documents). The unused items are marginal: Part E is 320x240, "Views of the Moon" is computer-generated, the Apollo 12/13 onboard 16 mm is dark and ambiguous between missions. The Mercury-Gemini-Apollo HD resource reel parts 5/11/12 are scouted as clean and could add three more families, so 13 is reachable but 20 is not without watermarked or commercial copies. Suggested wording for the owner: "Apollo 13 has about 10 clean public-domain films; we used all of them that are usable; asking you to waive the 20 target for this video." Owner decision.
Minor: DESCRIPTION SOURCES lists "PBS American Experience; Nixon Presidential Library", which are not footage sources in SOURCES.md or on the references card; remove or reword as background facts. Rights wording is honest: all NASA works and archive copies; no commercial material in the cut.
Music: Floating Cities, CC BY 4.0 credit correct.

## FDR long (8:48.3)
Earlier fixes verified: headline "JAPANESE ATTACK" gone (5:35-5:40 now Roosevelt at the desk); Japanese-language map intertitle and Nanking card gone (3:00-3:20 live ships and Panay footage); Oahu map gone (0:04 opens on the harbor shoreline); no Castle, Universal or United News logos or end credits; no 1945 San Francisco shot (the 8 Dec clips at 6:04-6:26 are Congress and Roosevelt at the podium); no stills.
FIX FIRST 1: Castle Films title graphic still in the cut at the start of the Infamy chapter. The chapter card dissolves out of the film's own "PEARL HARBOR" lettering (265.5 s) and then the animated "DECEMBER 7" with the bugler (about 266-268 s) is on screen. It is a burned-in newsreel title graphic of the kind you asked to be removed. Fix: start that shot about 2.5 s later (smoke and burning ships follow immediately); audio unaffected.
FIX FIRST 2 (fact): the narration says "The Navy counts five battleships sunk" (script C3). Standard accounts say four battleships were sunk (Arizona, Oklahoma, West Virginia, California) and four damaged; five only if the target ship Utah is counted. Change to "four battleships sunk" (or "five ships, counting the old battleship Utah"). The audio is a regeneration of one line; flag to voice-editor. All other figures check (2,403 dead, 1,178 wounded, 188 aircraft, 29 Japanese planes, 353 aircraft, Arizona 1,177, six minutes, EO 9066, 12 April 1945).
Measures: -16.1 LUFS, TP -4.8 dBFS, 528.3 s, 1920x1080. Chapter cards 49.7, 170.2, 260.9, 408.5 s vs description 0:50, 2:50, 4:20, 6:48 (4:20 card starts at 4:20.9, fine); closing 518.3 s = 8:38; refs card 523.3-528.3 = 5.0 s. Description 2,820 chars, 8 hashtags.
Music bed 4:20-6:48: measured on 3 s short-term and 400 ms momentary loudness. In the narration-only stretch 4:26-5:28 the bed floor (10th percentile momentary) is -28 LU against -28 in chapter 1 and -26 in chapters 2 and 4, so it is not quieter than elsewhere; short-term means are -16.8 to -17.8 against -16.4 to -16.9. The lower minima in 5:28-6:48 come from deliberate ducking around the real address clips. PASS. The bed is still faint in places (voice-to-bed gap 12-15 dB per the builder); a listen at 6:30-6:48 is worthwhile but not required.
Zabriskie credit: matches the artist's own "How to credit" block at chriszabriskie.com/use (title; From the album Thoughtless; Licensed under Creative Commons Attribution 4.0; creativecommons.org/licenses/by/4.0/; chriszabriskie.com), with https:// prefixes. PASS. The old FDR Shorts A and B descriptions still say "By Attribution 3.0" in the old format: FIX (text only), the new B and D descriptions are right.
Rights notes: honest. Description says the US government films and the FDR Library, National Archives and Navy material are federal works, names NARA/FDR Library as the origin of the 8 Dec address audio, and says Castle Films News Parade and Universal and United News were commercial releases that the Internet Archive lists as public domain, with no claim of our own. What remains true: the public-domain status of the Castle and Universal reels rests on the Internet Archive's labels and has not been verified against renewal records, so Content ID or claim risk is low to moderate for the Pearl Harbor chapter; the offer to remove on request is in the description. Nazi flags appear in the Reichstag declaration footage (6:54-7:02) in a historical context; fine, but expect nothing worse than age-neutral review.
Visual match: the 8 Dec audio clips sit on Congress and podium footage; the 1941 audio no longer meets a 1945 shot. The long holds on single shots in places (the inauguration eagle shot 1:24-1:42, 18 s) but that is acceptable.
ASR spot checks (small.en, with a medium.en re-check of 308-344 s because small.en looped): narration matches the script; the real "I regret to tell you" and "state of war has existed" lines are verbatim; the loop at 318-331 s in small.en was a decoder artifact, not a duplicate in the audio.

## New and rebuilt Shorts
All five measured: 1080x1920, 30 fps, -16.0 LUFS, TP between -5.5 and -4.8 dBFS (limit -2.0), one 3.4 s voiced closing card (title, LTS icon, "Watch the full video at our channel"), spoken closing line present in ASR, no opening card, hook on frame 0, footer A TRUE STORY + title, titles identical to the long, captions aligned with ASR (spot-checked every phrase), no third-party marks on any 1.5 s frame, no stills (the service-module shot in Apollo D 7.0-10.8 s is moving film, frame difference 13-21), no real audio other than Apollo A's NASA calls (public domain).
- Apollo A (27.8 s, rebuilt): Haise caption shot gone. Hook "Okay, Houston, we've had a problem here" over a control-room close-up, then narration, flight-director line, splashdown. PASS.
- Apollo B new (29.2 s, Gemini 12 and Apollo 8 to Apollo 13 as his fourth mission): facts correct (Gemini 12 November 1966, Apollo 8 first crew to leave Earth orbit, Genesis on Christmas Eve, three missions by 1970). Hook is narration, not real sound, but frame 0 has voice and a launch. PASS.
- Apollo D new (25.2 s, cause of the explosion): matches the review board (wiring in tank 2, 65 V heaters through 28 V switches). ASR heard "20" for 28; caption reads 28. PASS.
- FDR B new (27.3 s, writing "infamy"): facts correct (Tully dictation, "world history" crossed out for "infamy", 12:30 on 8 December, James Roosevelt in uniform, about six minutes). Hook ("His aide Harry Hopkins could not believe it") assumes the viewer knows the attack, softer than ideal but the title and footer carry it. PASS.
- FDR D new (27.3 s, did he know): nine inquiries, no decoded message named Pearl Harbor, warnings did not say where. Correct as the mainstream finding. PASS.
- Angles differ from the existing Shorts (Apollo A explosion hook, old B CO2 adapter; FDR A infamy plus declaration, old B casualties).
- FDR Short A (old, unchanged): FIX FIRST for consistency. It still opens on the Hawaiian Islands / Oahu map (0-3.5 s) and the animated "December 7" title art (4-5.5 s), and its "a state of war has existed" clip is over the 1945 San Francisco conference shot (19.5-22.5 s). These are the three defects removed from the long. Re-cut from the fixed long.
- FDR Short B old and Apollo Short B old: no change from Round 1, PASS (Apollo B frames re-checked: no supers).

## Minimum fixes before the owner sees them
1. FDR long: trim the start of the Infamy shot by about 2.5 s (Castle Films PEARL HARBOR and DECEMBER 7 lettering).
2. FDR long: "five battleships sunk" to "four battleships sunk" (regenerate that line, re-mix).
3. FDR Short A: re-cut from the fixed long.
4. FDR Short A and B old descriptions: switch Zabriskie credit to the 4.0 block.
5. Optional: Apollo long trim of the silent black tail of the Genesis block (about 203.5-208 s); remove "PBS American Experience; Nixon Presidential Library" from the Apollo SOURCES line.


# Round 3 (1 Jan 2027)

Read-only check of fdr_long_v1 (d43d752) and fdr_shorts_v1 (Short A rebuilt, descriptions A and B). Method: frames every 0.5 s over 259-274 s of the long, 2 fps contact sheet of Short A, ffprobe, full-file decode, ebur128, faster-whisper small.en, sample-level click check at the splices.

| Item | Verdict |
|---|---|
| 1. Long, Infamy chapter and file technicals | PASS |
| 2. "Four battleships sunk" narration | PASS |
| 3. FDR Short A | PASS |
| 4. Short A and B descriptions | PASS |

1. PASS. Frames 259-274 s: aircraft close-up, Infamy chapter card (about 261-265.5 s), dissolve into smoke over the harbor, then ship and hangar wreckage. No Castle Films "PEARL HARBOR" lettering, no "DECEMBER 7" art or bugler anywhere in the window. Splices at 265.4 s and 270.5 s: no picture glitch; audio max sample step 0.033 at 265.4 (quiet) and 0.084 at 270.5 (mid-speech, below the 0.098 p99.9 of the surrounding 12 s), no click. Whole file decodes with no errors; 528.30 s, 1920x1080, 30 fps; -16.1 LUFS, TP -4.8 dBFS. Duration unchanged, Infamy card still at about 4:21, so description chapters (0:50, 2:50, 4:20, 6:48, closing 8:38) still match.
2. PASS. ASR at 316-323 s: "The Navy counts four battleships sunk and 188 aircraft destroyed." Sentence follows "1,178 were wounded" and precedes "Japan lost 29 planes" with no gap. Waveform around 318-322 s is continuous (largest steps 0.22-0.24, same as normal speech peaks in that stretch), level steady 0.15-0.18 RMS against 0.15-0.20 around it, so no click or level jump. The line was regenerated as a whole sentence with the same locked narrator, so voice matches; a listen is still the final word on prosody, but nothing measurable is off.
3. PASS. 27.03 s, 1080x1920, 30 fps, -16.0 LUFS, TP -5.2 dBFS (limit -2.0), decodes clean. Frame 0 is the hook ("A date which will live in infamy", real address) over harbor footage, no opening card. Footer "A TRUE STORY" + title on every content frame. No Oahu map, no "December 7" title art, no 1945 San Francisco shot: shots are harbor shoreline, smoke and burning ships, Congress chamber, Roosevelt at the podium. All shots are moving film; none is a still held over 3 s. One voiced closing card from about 23.6 s (3.4 s): title, LTS icon, "Watch the full video at our channel"; ASR confirms the spoken line at 24-27 s. Captions match ASR in all five phrases ("AT 12:30 THE NEXT DAY, DECEMBER 8," etc.) and change with the words. No logos or third-party marks seen. Short B unchanged: 23.24 s, -16.1 LUFS, TP -4.6.
4. PASS. Both descriptions carry the exact block: title, "From the album Thoughtless", "Licensed under Creative Commons Attribution 4.0", https://creativecommons.org/licenses/by/4.0/, https://chriszabriskie.com. Both name "US National Archives and the Franklin D. Roosevelt Presidential Library" as the source of the 8 Dec address. Title line and hashtags consistent with the long.

Remaining before the owner sees it: nothing blocking. Standing note only: the Castle/Universal public-domain status rests on Internet Archive labels (low to moderate Content ID risk), unchanged from Round 2.
