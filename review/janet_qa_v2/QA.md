# QA v2: Janet Jackson : Super Bowl Controversy (slot Sat 9 Jan)

Reviewed: `review/janet_prep_v2/` (long v2, thumbnail, TITLE, DESCRIPTION, BUILD_REPORT_V2, ledger.json, Shorts A-D + descriptions).
Method: whole long scanned at 1 frame/s at full frame (54 sheets) plus native-scale corner crops of all four corners every 2 s (35 sheets); each Short scanned every 0.5 s; ffmpeg ebur128/loudnorm/blackdetect/silencedetect; faster-whisper (small.en) transcripts of the long and all Shorts. Videos not modified.

## VERDICT: NOT YET READY, 2 small fixes then PASS
v1's blocking defects (all burned-in third-party marks, black frames, card lengths, ledger, licence, thumbnail) are fixed. Two defects remain, both cheap: (1) burned-in documentary caption "Houston, Texas" at long 2:12.5-2:15; (2) Short D has a 3.9 s text quote card (rule: stills <= 3 s) and its voiced closing line transcribes as "her channel", not "our channel". Listen-checks for names/tense are still open (see section 5). Nothing is scheduled; owner yes still required.

## 1. v1 failure list, re-verified
| v1 item | v2 result |
|---|---|
| Burned-in marks (Hey Hey, ARTE credits, mytalkshowheroes, CBS bug, Rol-Topspeed, Univision U, ET/abc, NBC, Recording Academy, C-SPAN bug and lower-thirds, Tito/Abrams/Light lower-thirds) | FIXED. None seen anywhere in the long or the Shorts (full frame + corner crops). Exception: see D1 |
| Black frame long 0:17.5 | FIXED (Capitol exterior 0:16-0:19) |
| Short A black 3.4-5.0 s | FIXED (no black) |
| Short C black 1.2-2.4 s | FIXED (no black) |
| Chapter cards 5.5 s, refs card 9.0 s | FIXED: opening 0:00-0:05, chapters 0:25, 2:00, 3:19, 4:17 (5.0 each), closing 7:56-8:01, refs 8:01-8:06.4 (5.0) |
| Thumbnail text had "The" | FIXED: "Janet Jackson / Super Bowl Controversy", 1920x1080 |
| Ledger 491.7 s vs 482.7 s file | FIXED: categories sum 486.433 s = file 486.433 s |
| Real moving 75 % | FIXED: 81.2 % |
| Short C ~60 % graphics, 5.3 s still | FIXED: no graphic, longest still 1.5 s |
| Music CC BY 3.0 vs page 4.0 | FIXED: CC BY 4.0 in long and all Shorts |
| ARTE share 28 % | REDUCED to 16.7 %, disclosed |
| Halftime upload attribution | FIXED wording ("CBS broadcast, fan re-upload on the Internet Archive, excerpts from before the incident") |
| Powell 11 Feb caption mismatch | FIXED/disclosed: 2014 quote over 2004 Powell footage stated in ABOUT THE PICTURES |
| Doughnut clip, Clear Channel headline, supermarket scene claims | REMOVED from narration and Shorts |
| Listen-checks "Damita Jo", "Reliant", Viacom "owned" | STILL OPEN (section 5) |

## 2. Long (janet_long_v2_1080p.mp4)
| Item | Result |
|---|---|
| Format | PASS 1920x1080, 30 fps, h264/AAC 48 kHz |
| Length >= 8:00, no padding | PASS 486.4 s = 8:06.4; script runs to 8:01 voiced, cards fill the rest |
| Loudness -16 +/-0.5 | PASS -16.1 LUFS (LRA 3.7) |
| True peak <= -1.5 | PASS measured -4.3 dBTP (ebur128 and loudnorm agree). BUILD_REPORT says -1.6; the report figure is wrong (file is safer than reported). Fix the report text |
| Dead black under narration | PASS. Black runs are only card fades (25.3-30.2, 119.9-124.7, 199.2-204.0, 257.0-261.8, 465.0-465.3) and real black-background graphics: fine maths 363.8-366.0, timeline 412.5-415.5 and 439.9-442.8 |
| Card lengths 5.0 s | PASS all 7 cards |
| Refs card | PASS 20 lines, single column |
| Ledger vs file | PASS sums exact. Moving 81.2 %, photo 4.7 %, doc 3.0 % (stills 7.7 % <= 15), graphics 3.8 % (<= 5). Strict-match 69.2 % as reported; related b-roll 12.0 % |
| Burned-in third-party marks | FAIL (minor), D1 |
| Exposure moment | PASS never shown |

### Defects (long)
- D1 (FAIL, fix): 2:12.5-2:15.0 burned-in documentary location caption "Houston, Texas" over the ARTE skyline (faint 2:13, solid 2:14). Crop/mask it or cut to 2:12.5 / swap for the adjacent aerial.
- D2 (minor): third-party C-SPAN caption cards clipped at frame edge: 6:18-6:20 (judges' names cut off at the bottom), 6:36-6:38 and 7:02-7:07 (right edge truncated "CBS v. FCC Indecency ("). These are court-case broadcast graphics, not network bugs; acceptable but looks cropped. Optional re-crop.
- D3 (cosmetic): thin black vertical line at left edge of cropped 4:3 hearing shots, 0:35-0:38, 4:22-4:29, 4:39-4:47, 5:06-5:26, 7:30-7:38.
- D4 (cosmetic): small pixelated patch on a dancer top right near 2:51.
- D5 (picture match, judged strictly): 1:08-1:14 talk-show shot over "In 1977 she joined Good Times / Different Strokes" and 1:15-1:20 interview over the DeBarge marriage are related-only. 6:24-6:26 Berman (House hearing, 2004) over the CBS appeal line; 7:08-7:19 hearing/Berman over the 2011 Third Circuit material; court oral-argument audio (COURT1, 2007/2010) sits under 2004 hearing picture and C-SPAN caption cards (disclosed in the description as cutaway). Builder's strict 69.2 % is honest and consistent with my reading; there is no mismatch that contradicts the text, only generic picture. Good matches: 0:43 Janet with Michael, 1:26-1:50 Control/Rhythm Nation footage, 3:44 Timberlake at Grammys, 3:51-4:06 newspaper clips under the Grammy and Damita Jo sales lines, 6:04 fine graphic under the fine arithmetic.

## 3. Description and metadata
| Item | Result |
|---|---|
| Title | PASS "Janet Jackson : Super Bowl Controversy" |
| Thumbnail text = title | PASS |
| Order (warning, summary, chapters, sources, credits, hashtags) | PASS |
| Length <= 5000 | PASS 3,657 bytes |
| 20 sources | PASS 20 lines, card also 20 |
| Chapters | PASS 0:00, 0:25, 1:59, 3:19, 4:17, 7:56 (Halftime card actually starts 2:00; 1 s early is harmless) |
| Music CC BY 4.0 with artist page link | PASS |
| ARTE / "Malfunction" disclosure | PASS (about 80 s, embedded clips from other broadcasters, picture only) |
| COURT1 cutaway and 2014 Powell quote disclosure | PASS |
| Halftime upload disclosure | PASS |
| Hashtags | PASS (9 incl. #lakstruestory) |
Risk flag (not a fail): ARTE 16.7 % and halftime re-upload 14 % of runtime are the two biggest third-party claim exposures; both are excerpt-length, picture-only, disclosed.

## 4. Shorts (all 1080x1920, 30 fps, footer "A TRUE STORY" + title, yellow key words, no marks, no dead black)
| Short | Length | LUFS | TP | Hook f0 | Voiced close 3.4 s card | Result |
|---|---|---|---|---|---|---|
| A | 25.8 s | -16.2 | -4.6 | Upton + "9 sixteenths of one second" | "Watch the full video at our channel." card 22.4-25.8 | PASS (S1) |
| B | 28.2 s | -16.2 | -4.7 | halftime, "CBS had a five-second delay" | "our channel", card 24.8-28.2 | PASS (S1) |
| C | 16.87 s | -16.3 | -4.6 | "It lasted nine-sixteenths..." | "our channel", card 13.4-16.87 | PASS with S2 |
| D | 18.94 s | -16.2 | -4.7 | Timberlake Grammys, "10 percent of the blame" | transcribes "her channel" | FAIL S3, S4 |
- S1: caption band empty for about 0.3-0.4 s immediately before the closing card (A about 22.0-22.4, B about 24.5-24.8, C about 13.0-13.4, D about 15.0-15.4). Trivial gap while the closing line is spoken; optionally hold the last caption.
- S2 (C): 6.5-10.4 2004 hearing witness and a 2007 court card under "Supreme Court declined to hear the appeal 29 June 2012"; 10.5-13.3 Berman under "The fine of $550,000 was gone". Related-only pictures (court/hearing), none contradicts the words. C still card 1.5 s OK.
- S3 (D, FAIL): 5.5-9.4 (about 3.9 s) black text card with the Timberlake apology quote. Rule: stills <= 3 s. Cut the card to <= 3.0 s or cover with footage. Also black runs at 5.6-6.0 and 7.0-9.3 are this card, not dead frames.
- S4 (D, verify): ASR of the voiced close reads "Watch the full video at her channel." A, B, C read "our". Likely a mishear or a TTS slip; listen and re-voice if it is "her".
- D 9.5-15.4 Janet interview under the Oprah/accident lines is related b-roll only.
- All descriptions: contain "Sources are credited in this description.", music CC BY 4.0, end with "#Shorts #lakstruestory": PASS. All four use the same sources paragraph; B/C/D list the whole long's sources, fine.
- Short lengths: all <= 30 s. C (16.9) and D (18.9) are short but within rule.

## 5. Facts and audio checks (transcript vs FACTS/SCRIPT)
- Dates/numbers match the sources in FACTS.md: 1 Feb 2004, 9/16 s, 542,000 complaints, 391-22, $500,000 House bill, 22 Sep 2004, $550,000 = 20 x $27,500, Mar 2006, $325,000 law signed 15 Jun 2006, Sep 2007, 21 Jul 2008, 2009 remand, Feb 2010/Nov 2011 2-1, 29 Jun 2012, Powell 2014, Feb 2021 apology, Oprah 2006. PASS.
- Voiced text differs from SCRIPT-V1.md in several lines (for example "Months before the game", no "September 2003"); SCRIPT-V1.md is stale, update it so the record matches the audio.
- Open listen-checks (ASR cannot settle proper nouns): transcript rendered "Reliance Stadium" (should be Reliant), "Demita Joe" (should be Damita Jo), and "Viacom, which owns CBS and MTV" at 3:56-4:02 (script says "owned"; "owns" is wrong in present tense). A human listen at 2:17, 4:04 and 3:56 is needed; if "owns", re-voice that sentence.
- Tone: halftime line "bare right breast exposed ... according to the court record" is sourced and the moment is never pictured. PASS.

## 6. Fix list before the owner sees it
1. Mask or cut "Houston, Texas" caption, long 2:12.5-2:15.
2. Short D: shorten quote card to <= 3.0 s; confirm/re-voice closing line "our channel".
3. Listen-check "Reliant", "Damita Jo", Viacom "owned"; re-voice if wrong.
4. Correct true-peak figure in BUILD_REPORT (-4.3, not -1.6); refresh SCRIPT-V1.md to the voiced text.
5. Optional: re-crop clipped court cards (D2), edge line (D3), hold last caption before closing cards (S1).
