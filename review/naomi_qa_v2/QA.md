# QA v2: Naomi Campbell : The Blood Diamond (long v2 + Shorts A-D v2), 2 Jan 2027

Reviewer: producer QA agent. Nothing modified, nothing uploaded. Commits e10edcd (long) and 70e677a (Shorts). Method: long scanned at 1 fps (31 sheets of 16 frames, 480x270 tiles) plus full-size frames for every suspect; bottom-band strips at 1 fps over the three interview zones; each Short at 0.5 s (8x3 sheets); ebur128 (peak) on all five files; blackdetect; ledger recomputed by source; faster-whisper small.en on the long and all four Shorts; pixel-column test of the V10 picture edges; Wikipedia (Naomi Campbell) re-fetched. AP/Washington Times returned 403, and the Al Jazeera, NZ Herald and Global Witness URLs I tried returned 404 (I only had guessed addresses), so those are NOT re-verified here.

## VERDICT: NEARLY THERE, NOT YET SENDABLE. 17 of the 20 v1 items are fixed. Three must-fix defects remain, plus a tone decision for the owner.
Must fix (small recuts):
1. Long 2:26.5-2:28.7: burned-in third-party lower third "Maj-Gen. Vijay Kumar Jetley / UNAMSIL Commander" (new, not in v1 list; the Journeyman McKinley one was removed but this one from the same B7 block was missed). Crop or replace the shot.
2. Short D 21.8-23.7: about 2.0 s of pure black picture (caption "two thousand thirteen" over nothing) before the closing card. Dead black frames. Fill with mining/Taylor footage or trim.
3. Long 6:27 (D10b, first ~1 s): the yellow "SECURITY / FINAL CHECK" sign from V10 is still in the film, although NOTES says security shots were removed. The envelope is gone and it now sits over "moved to British custody", so it no longer implies a payment, but it is the exact shot the v1 list named and NOTES is wrong. Swap it (one line) or correct NOTES.
Also fix if cheap: the black hairline stripes at the V10 picture edges are NOT fixed (see A/D); Short D 20.5-21.5 still puts named-delegate Kimberley meeting footage under the appeals-chamber line.
Owner decision: Naomi's expressions (laughing, smirking, eye-roll) under testimony lines (see J).

## 1. v1 failure list, item by item
| # | v1 item | Result | Evidence |
|---|---|---|---|
| 1 | Wrong person over the Ractliffe lines (long 3:56-4:09, 5:12, Short B) | PASS | 3:51-3:59 and 4:00-4:09 are Naomi on INA (smiling, see J). 4:10-4:14 testimony card. 5:12-5:13 is mining texture (V10), then Naomi 5:14-5:34. Short B is Naomi for the whole body. The beige-shirt official does not appear anywhere. |
| 2 | "Ractliffe" spelling and audio re-voiced | PASS | Wikipedia (re-fetched today) spells "Jeremy Ractliffe", matching. Script V3, captions (Short B 0:13-0:15 "Ractliffe"), refs card line "Campbell and Ractliffe reports", DESCRIPTION, SHORT_B.txt all use it. lines.json diff shows C5, D5, D6 (plus C3, C6, C7, D3b, D4) regenerated. ASR hears "Ratcliffe" in both versions, so pronunciation cannot be checked by machine: owner should listen once to C5 (4:04) and D5/D6 (5:38, 5:45). |
| 3 | Shorts hook on Naomi at frame 0 | PASS | A, B, C, D all open on Naomi (INA) at 0.0 s. Naomi in the body: A (0-8.5 s), B (whole), C and D only in the first 4 s and 3.5 s. Rule is frame 0, so pass. |
| 4 | Yellow key-word captions | PASS | Yellow words on every Short (testified, stones, accused, defendant, war, eleven years, 400 million, Taylor, fifty years, verdict...). |
| 5 | Journeyman lower third (McKinley) | PASS for McKinley (2:51-3:11 clean) but see new FAIL, Jetley, 2:26.5-2:28.7. |
| 6 | Reused Freetown crowd | PASS | The January 1999 crowd appears once, 2:16-2:21 (B6). D1 (4:48) is now Taylor footage then river boats. |
| 7 | Envelope / SECURITY / gems shots implying bribery | PARTIAL | Envelope, diamond ring, loupe and green-stone shots are gone (checked every second of 6:15-6:40 and Shorts). SECURITY/FINAL CHECK sign remains at 6:27 (see must-fix 3). |
| 8 | Black edge stripes | FAIL | V10 frames still show a 2 px black line at x=238-239 (left edge of the 4:3 picture) and a 4 px dark band at x=1676-1679 on the right, e.g. at 1:49, 2:00, 2:32, 6:40. The 5 px crop was not enough. Visible at full size as a hairline. Cosmetic. |
| 9 | Refs card margin | PASS | Card 7:58-8:03: text spans y=92-990 of 1080 (8.5% top, 8.3% bottom), single centred column, 20 lines, 5.0 s. |
| 10 | Description sentence 1 in testimony form | PASS | "Naomi Campbell testified that, after a charity dinner in Pretoria in September 1997, two men gave her a pouch..." |
| 11 | Per-item rights log | PASS | RIGHTS_LOG.txt lists owner, use, claim risk and action for INA, Journeyman, Cry Freetown, EuropeAid V10 (owner now identified), Global Report, photo, music, narration. Global Report owner is "not identified" (MEDIUM): acceptable. |
| 12 | Script innuendo D9 | PASS | D9 removed from script, audio and picture. Note: Global Witness still appears in the description SOURCES, refs card and Shorts "Facts" although nothing in the film now rests on it. |
| 13 | Stale NOTES | PASS with corrections | Peak -4.2 matches. But NOTES is wrong on: "envelope and SECURITY shots removed"; "no graphic cards in any Short" (true); "Naomi in body of all four" (C, D first seconds only); strict % (see C). |
| 14 | White "hotel room" | PASS (script) | Now "guesthouse", attributed to White. Source (NZ Herald) NOT re-fetched by me. |
| 15 | Farrow "very large diamond" | PASS (script) | Now "a single, large diamond... came from Taylor". NOT re-fetched by me. |
| 16 | Ractliffe June 2011 verdict | PASS (unverified by me) | "found not guilty in June 2011" matches Irish Times 16 Jun 2011 as cited; I could not re-fetch it. |
| 17 | "Feared for her family's safety" | PASS | Cut (script, audio; D4 is now one sentence). |

## 2. SOP checks, long
| Check | Result | Detail |
|---|---|---|
| Length | PASS | 483.47 s = 8:03 (8:00-9:00). |
| Format | PASS | 1920x1080, 30 fps, H.264 + AAC. |
| Loudness / peak | PASS | -16.1 LUFS, LRA 3.9, peak -4.2 dBFS (limit -1.5). |
| Cards 5.0 s | PASS | Opening 0:00-0:05, chapters 0:30.6, 1:09.2, 3:28.0, 4:34.0, closing 7:53.5, refs 7:58.5-8:03.5, each 5.0 s per ledger and blackdetect. Closing before refs, as in the Apollo v2/Clinton precedent; SOP section 3 lists refs then closing. Still an owner confirmation, unchanged. |
| Dead black frames | PASS | blackdetect hits are all text cards (chapters, dateline, testimony, verdict, sentence, closing). No dead black. |
| Hook | PASS | Naomi on frame at 0:05. |
| Burned-in marks (1 fps full scan) | FAIL | Jetley lower third 2:26.5-2:28.7 (first visible in the dissolve at 2:26). INA bug, Journeyman logo, Cry Freetown subtitles: none visible. Other on-screen text: shop sign "OM Enterprises, 24 Wilberforce St" (4:42, 5:05), newspaper headlines (CF), Global Report host with a "CHARLES TAYLOR / CIA" graphic at 3:18 and 4:50 (1 s each; the second sits over "flown into exile in Nigeria", the CIA seal is unrelated to the line: trim). These are part of the footage, not overlay marks. Name plates "GILFILLAN Corinna, Global Witness" and "VAN BOCKSTAEL Mark, World Diamond Council" at 6:57 and 7:01 are inside the Kimberley clip whose own audio is about the Kimberley Process: matched, acceptable. |
| Ledger sums to file | PASS | Recomputed by source: moving 418.3 s, photo stills 13.6, graphics 16.9, cards 35.0 = 483.8 vs file 483.47 (0.3 s rounding). |
| Real mix vs ledger | PASS | Moving 86.5%, stills 2.8% (<=15), graphics 3.5% (<=5). Graphic positions in the file match (1:01, 4:10, 5:34, 5:53, 6:15). Photo stills in the file at 1:05, 3:33, 3:43 match. Moving is above the ~80% target (fine). |
| Strict narration-to-picture match | FAIL (claim overstated) | Builder claims 50.3% strict. That counts all 117 s of the INA chat-show footage, but about 77 s of it sits under testimony/trial lines (C1-C8, D3-D6; 3:33-4:32 and 5:14-5:50) and shows a 1990s interview unrelated to the events, which the description itself says. Excluding it, narration-exact footage is about 166 s = 34%. Relabel as "same subject" (50%) or report 34% strict. Not a defect in the film. |
| Identity: named persons | PASS | Naomi shots are Naomi (INA, plus owner photo). Taylor shots (3:12, 4:48, 5:57) are Taylor (Global Report graphic names him at 3:18). Jetley shot is Jetley (caption). No named person is cast as someone else. Low risk: the older woman beside Naomi in the wide shot at 3:49-3:50 lands on the guest list (Quincy Jones/Taylor); she is not named, but viewers may guess. |
| "Related" footage honesty | PASS | Description ABOUT THE PICTURES now discloses Kono mining, Freetown, Kimberley meeting rooms, certificate, airport, 2003-2005 footage, and that nobody shown is the person named. Repeated imagery (children, man in beanie, looters carrying TV boxes at 4:39 and 5:02, miner with bucket at 1:52, 6:00, 6:09) is visible but not misleading. |
| Clip claims | NOTE | The RUF clip (1:53-2:12) says the rebels "earned as much as $400 million"; the film never attributes it on screen (Short C does). Add "according to the documentary" in the description. |

## 3. Description (DESCRIPTION.txt), title, thumbnail
| Item | Result | Detail |
|---|---|---|
| Length | PASS | 3,658 characters (<= 5,000). |
| Order | PASS | warning, summary, chapters, sources, about pictures, credits, hashtags. |
| Chapters match cards | PASS | 0:31, 1:09, 3:28, 4:34, 7:53 match. |
| 20 sources | PASS | 19 source lines, Wikipedia line holds 4 articles: 22 items, same list as the refs card. Global Witness and AP/Al Jazeera are listed but I could not confirm them (see 5). |
| Hashtags | PASS | 6, #lakstruestory first. |
| Title | PASS | "Naomi Campbell : The Blood Diamond" (TITLE.txt, cards, Shorts). |
| Thumbnail | PASS | 1920x1080 portrait with title (unchanged from v1). |
| Music / narration / photo credits | PASS | CC BY 4.0 per artist page, recorded in RIGHTS_LOG; AI voice disclosed. |

## 4. Shorts
| Check | A | B | C | D |
|---|---|---|---|---|
| Length <= 30 s | PASS 22.37 | PASS 23.07 | PASS 25.87 | PASS 27.13 |
| Loudness -16 | PASS -16.2 | PASS -16.2 | PASS -16.2 | PASS -16.1 |
| True peak <= -2.0 | PASS -4.8 | PASS -4.7 | PASS -4.9 | PASS -4.6 |
| Frame 0 = Naomi | PASS | PASS | PASS | PASS |
| Closing card 3.4 s, voiced "our channel" | PASS 19.0-22.37, voice 19.5 | PASS about 19.6-23.07, voice 20.3 | PASS 22.5-25.87, voice 23.0 | PASS 23.73-27.13, voice 24.3 |
| Footer "A TRUE STORY" + title | PASS | PASS | PASS | PASS |
| Yellow key words | PASS | PASS | PASS | PASS |
| Stills <= 3 s | PASS (none) | PASS | PASS | PASS |
| Third-party marks (0.5 s scan) | PASS | PASS | PASS (unnamed interviewees only) | PASS |
| Dead black / empty caption band | minor: caption band empty 7.5 s and 18.5 s (0.5 s sentence gaps) | PASS | minor: band empty 21.5-22.5 s (1.0 s) | FAIL: black picture 21.8-23.7 s (1.97 s), also 0.5 s empty band at 3.0 s and 17.5 s |
| Picture matches words | PASS | PASS | PASS | FAIL (minor): Kimberley meeting room (identifiable delegates) over "appeals chamber upheld... 26 September" 20.5-21.5 s |
| Caption = audio | PASS | PASS | minor: caption ends "from diamonds" but the documentary voice continues "in a decade of illegal smuggling of rough diamonds" | PASS |
| Short descriptions | PASS (title first, "Full story on the channel", credits, "Sources are credited in this description.", ends #Shorts #lakstruestory). Facts line still cites Global Witness and AP although not used. |

## 5. Facts vs sources
- Re-fetched: Wikipedia "Naomi Campbell": spelling Ractliffe confirmed; stones given to Ractliffe; he handed them to police "in August 2010, shortly after Campbell's testimony" (matches D5). CONFLICT to check: the current Wikipedia text places the 1997 gift "in Cape Town"; the script and dateline card say Pretoria, 26 September 1997 (Mandela's residence dinner), which is what AP/LRB-type reporting gives. The dinner location is well reported as Pretoria, but the owner should know Wikipedia differs.
- NOT re-fetched (unreachable or unknown URLs): AP via Washington Times (403), Al Jazeera, NZ Herald, Global Witness, Irish Times, Daily Maverick. Items resting on them: White and Farrow wording (C6, C7, D3b), "sent to be authenticated" (D5, carried over from an earlier reading), Ractliffe acquitted June 2011 (D6). The Global Witness briefing no longer supports any sentence (D9 cut), so it can be dropped from the source lists or kept as background.
- The film attributes contested claims ("testified", "said", "accounts differed") well. Campbell is stated as a witness, not a defendant (C8, description, Shorts A-C).

## 6. J. Tone: Naomi smiling in the late frames of C6/D3b
Judgement: FAIL as it stands (soft fail, owner's call).
- 4:32-4:33 (end of C8/start of the next block, "No one in the courtroom was trying her"): eyes rolled up, mouth wide open. Reads as mugging over a war-crimes sentence. Replace.
- 3:52-4:09 (C3-C5): repeated smiles and a side-eye smirk (4:00-4:03, 4:05-4:06) while the narration says she "did not know they were diamonds" and "gave the stones to Ractliffe". A viewer can read it as "knowing smile", which risks the implication the channel wants to avoid.
- Short B 13.5-14.5 (broad smile over "Jeremy Ractliffe") and Short C 2.0-3.5 (eye-roll over "No one in the courtroom was trying her") have the same problem.
- Late D3b frames (5:14-5:34, extreme close-ups, speaking seriously) are fine, as are 5:36-5:41 and 5:50-5:52 (neutral).
Fix: choose INA segments where she is neutral or listening (for example 4:14-4:22 style frames or 5:14-5:34 close-ups) for every testimony line, and use a neutral cut in Shorts B and C. The hook (0:05-0:14, 0:25-0:28) also shows laughing, milder.

## 7. Fix list, ordered
1. Long 2:26.5-2:28.7: remove the Jetley lower third (crop or cut shot).
2. Short D: replace the 1.97 s black stretch (21.8-23.7 s) with footage and re-time captions; avoid the Kimberley meeting under the appeals line.
3. Long 6:27: swap the SECURITY/FINAL CHECK shot (or fix NOTES and accept).
4. Tone: swap the smiling/eye-roll Naomi segments under C3-C8 (3:52-4:09, 4:32-4:33) and in Shorts B, C.
5. V10 edge stripes: crop 8 px per side before the pillar blur.
6. NOTES: correct "security shots removed", the strict percentage (34% narration-exact or relabel), "Naomi in body" for C/D.
7. Trim the CIA-graphic second at 4:50; add "according to the documentary" to the $400 million clip in the description.
8. Owner to confirm closing-then-refs order; optional re-check of AP, Al Jazeera, NZ Herald, Irish Times on a reachable machine; decide whether to keep Global Witness in sources.
