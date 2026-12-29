# QA: Sully package v4 (29 Dec 2026)
Title checked: "Chesley Sullenberger : The Hudson River Landing"
Files: review/sully_long_v4/ (mp4, DESCRIPTION, NOTES, SHOT_LEDGER, TITLE), review/sully_shorts_v4/ (A, B), review/sully_thumb_v1/. Nothing modified. Frames viewed: 4 contact sheets across the whole long (every 12.5 s), plus the Newsweek span at 1 s steps, chapter cards, last frames, stills, splice points, and 12-frame sheets plus tails of both Shorts.

## Verdict
NOT ready for the owner's approval list as-is. The technical encode is clean (durations, loudness, decode, chapters, description). It fails on owner rules about on-screen text (source tags on almost every real clip, in the long and both Shorts), chapter card holds, the 70% / 20-source standards, and Short A is still mostly graphics. Short B is a real improvement and passes conditionally.

LIMITATION: STANDARD-VISUAL-MATCH-2026-12-29 and STANDARD-STILLS-OVER-GRAPHICS-AND-FOOTAGE-RULES-2026-12-29 are project docs. I have no project_read tool and neither file exists on disk here. I audited against their gist as given in the brief (visual match sentence by sentence, stills when footage is short) plus STANDARD.md and SHORTS_TEMPLATE_v5_LOCKED.md. Re-check the two items marked (STD?) against the real text.

## A. Technical (ffprobe / ebur128 / full decode)
| Item | Result | Evidence |
|---|---|---|
| Long A/V duration | PASS | v 499.867 s / a 499.866 s, 1920x1080, 30 fps, 14,996 frames. Length 8:19.9 is inside 8:00-10:00 |
| Short A A/V | PASS | v 26.300 / a 26.310 s, 1080x1920, <=30.0 s |
| Short B A/V | PASS | v 23.300 / a 23.290 s, 1080x1920, <=30.0 s |
| Long loudness | PASS | -16.0 LUFS, TP -4.3 dBFS, LRA 4.4 |
| Short A loudness | PASS | -16.3 LUFS, TP -4.7 |
| Short B loudness | PASS | -16.2 LUFS, TP -4.7 |
| musicB preview | FAIL (packaging) | Not in sully_long_v4/. Only review/sully_long_v3/musicB_preview_40s.mp4 exists (a/v 40.0 s, -16.1 LUFS, TP -1.5 dBFS = exactly at the limit). Copy or regenerate into v4 so the owner can open it |
| Full decode, 3 mp4 | PASS | zero errors |
| Long audio vs v3 | PASS | audio stream bit-identical to v3 (as NOTES claims) |
| Frame samples incl. last frames | PASS | last frames = research-references card, clean; no black or placeholder frame anywhere; no PICTURE PENDING |
| Thumbnail | PASS | 1920x1080 jpg, 496 KB, title text matches (rights: see G) |

## B. Cards and chapters
| Item | Result | Evidence |
|---|---|---|
| Closing cards >=3 s (long) | PASS | closing 7.0 s + references 9.0 s, ends on references |
| Closing cards >=3 s (Shorts) | PASS | A card from 22.9 s = 3.4 s; B from 19.9 s = 3.4 s |
| Chapter cards vs description | PASS | cards: Birds 0:40.07, Unable 2:46.80, Brace 4:15.13, What The Record Shows 5:40.27 vs description 0:40 / 2:47 / 4:15 / 5:40 plus 0:00 Introduction. Names identical |
| Chapter and opening card hold (28 Oct rule: each exactly 5.0 s incl. fades) | FAIL | chapter cards 2.6 s each, opening 7.0 s. Fix: make the four chapter cards 5.0 s (+9.6 s, film becomes about 8:29, still in range); opening to 5.0 s. Audio and caption times must shift together |
| Opening warning card (std 19/19a) | PASS | "contains no graphic imagery", warning also first line of description |
| Shorts closing line level (v5 item 6, 6 Nov level rule) | WARN | last 3.5 s RMS per 0.5 s: A -20.6, -17.0, -18.4, -22.3; B -20.1, -16.3, -17.4, -21.5. Last word about 5 dB under the peak; rule says within about 1 dB. Likely not the flattened take (vo_fraser_flat_closing.wav). Voice identity not verifiable by me |
| Closing card title wrap (Shorts) | FAIL (cosmetic) | breaks as "Chesley Sullenberger / : The Hudson River Landing" with the colon starting line 2, 3 lines. Fix: force the break after the colon or shrink the font |

## C. Description (long)
| Item | Result | Evidence |
|---|---|---|
| Length <=5000 | PASS | 4,378 characters |
| Order | PASS | warning, summary, CHAPTERS, SOURCES, CREDITS, hashtags |
| Hashtags <=10, related | PASS | 8 (long); 6 on each Short |
| Title exact + capitalised words | PASS | TITLE.txt (long and Shorts) = "Chesley Sullenberger : The Hudson River Landing" |
| Credits | PASS | CC BY line for "Heart of Nowhere", AI narration, NTSB photo credit, partial-match disclosure |
| Thumbnail credit line | WARN | description publicly says the photographer and licence are "not known". Remove or replace once resolved (see G) |

## D. Burned-in logos and on-screen text
| Item | Result | Evidence |
|---|---|---|
| Newsweek bug fixed | PASS | whole Newsweek span 2:12-2:20 sampled at 1 s: no N bug or logo. Quality caveat: the crop is a heavy zoom of a 4:3 SD clip, motion-blurred and soft in 4 of 7 seconds (picture barely legible, see F) |
| Other third-party burned-in logos | PASS | no ABC, Smithsonian or Newsweek burned marks. Coast Guard camera's own "CONTINUOUS" and timestamp OSD is government on-camera data (our tag box partly overlaps "CONTINUOUS" on some frames) |
| Standing rule 14 Oct / 28 Oct: NO source, date or credit tag on screen, top or elsewhere | FAIL (high) | nearly every real clip and still carries a grey top-left tag ("Smithsonian STEM in 30: passenger Beth McHugh", "U.S. Coast Guard camera, 15 January 2009 (clock not synchronized)", "House Aviation Subcommittee hearing, 24 February 2009", "Photo: NTSB accident report, Figure 2", "Newsweek: ..."). Cards carry bottom tags too. About 30 spans, about 210 s. Both Shorts carry the same top tags over the picture (v5: "Nothing on top"). Unless the new VISUAL-MATCH standard explicitly overrides the 14 Oct rule (STD?), remove every tag and keep credits and the partial-match disclosures in the description. Keep only caption-style labels where honesty requires one (the "Audio: ABC News Radio, 2009" disclosure could be moved to the first caption line) |

## E. Reuse, stills, real sound
| Item | Result | Evidence |
|---|---|---|
| Stills <=2 uses | PASS (at limit) | NTSB Fig. 2 used exactly twice (5:00 for 4.3 s, 6:33 for 9.2 s). No other still. The same photo is also Short B's hook (own long, allowed). The picture is identical both times, only zoom and banner change |
| Each clip once | PASS | Coast Guard camera spans (52, 200, 5, 205, 240, 300, 229.5, 250, 335+ s) do not overlap; museum, snarge and McHugh excerpts are distinct offsets. Ledger-based, I did not hash frames. House video is cited "from 2.0 s" for three witnesses, assumed different clips or segments per witness; the editor should confirm |
| Cross-video reuse | PASS / note | nothing about this story in ASSET_REGISTRY.md. The registry was not updated for Sully: add the assets |
| >=4 real-sound moments | PASS | Beth McHugh sync-sound x6 (61.8 s), FAA ATC radio x4 (hook, ATC2-4, 43 s of audio), ABC News Radio audio (35 s) |
| Waveform card still in v4 | NOTE | 7:04.3-7:09.0 (4.7 s) waveform graphic "Audio only. The picture is a graphic." remains, but NOTES says all three waveform cards were replaced. Either swap or correct the note |

## F. Sentence-by-sentence visual match (long; from SHOT_LEDGER, spot-checked on frames)
Totals computed from the ledger (sum to 499.9 s):
| Kind | Seconds | Share |
|---|---|---|
| REAL, matching picture | 140.2 | 28.0% |
| REAL, labelled partial match | 57.9 | 11.6% |
| Real moving footage (two rows above) | 198.1 | 39.6% (NOTES says 200.0 s / 40.0%, within 2 s) |
| STILL (NTSB photo) | 13.6 | 2.7% |
| Real picture total | 211.7 | 42.4% |
| GFX (maps, charts, gauges, grids) | 127.0 | 25.4% |
| CLIP-AUDIO (real radio over map graphic) | 43.4 | 8.7% |
| DOC (document and quote cards) | 84.4 | 16.9% |
| Title cards | 33.4 | 6.7% |
| Non-live picture, all graphics and cards | 288.2 | 57.7% |

Honest statement: strict real footage that matches its sentence is 28.0% (140 s); counting partial matches 39.6%; 42.4% including stills. Graphics seconds: 170.4 s motion graphics and audio-over-graphic (34.1%), 84.4 s document and quote cards (16.9%), 33.4 s title cards (6.7%). Standard is 70% real footage: FAIL, not padded, and the NOTES are honest about it.

Flags (generic, weak or unrelated pictures):
1. 2:12-2:20 S06 "Feathers, blood, and bone ... Feather Identification Laboratory": Newsweek paperwork, blurred and out of focus; shows neither feathers nor the laboratory. Weak. Replace with the sharp Smithsonian "What Is Snarge" trays, which the next sentence already uses (but each clip once: use a different span) or a still of a bird-strike sample.
2. 7:09-7:44 (35.4 s): ABC radio interview and narrator over Coast Guard rescue footage. Label is honest, but 35 s of unrelated-to-speech picture is the largest partial match. A cheaper match: Sullenberger at the House hearing (silent) with captions, or the NTSB photo and the museum aircraft.
3. 1:15 S04a "winter afternoon": Coast Guard camera shows skyline and snow but with a 3:30 PM post-landing timestamp (the camera clock is not synchronised, and the label says so). Acceptable partial.
4. 0:42 S02 "Airbus A320 bound for Charlotte": museum airframe, not a route. Acceptable partial; an A320 or US Airways photo still fits.
5. 7:55 S20 "recovered from the river": shows the museum hull, not the recovery. Partial, labelled.
6. 7:44 S19 "The controller asked him to say it again": Harten testifying (2.3 s), not the radio exchange. Partial.
7. 4:35 and 4:39 S12: museum rear fuselage and slide rafts match. 0:27-0:40 S01 and 4:56-5:36 rescue footage match well.
8. Graphics that a still or footage could replace under the STILLS-OVER-GRAPHICS directive (STD?): S03b flight-hours bar chart 11.6 s (the House footage of Skiles exists; use a still plus captions); S05b N1 gauges 11 s (use the snarge/bird-strike footage or a photo of the engine); S13 ferry timeline 5 s inserted between two rescue clips (look unnecessary: just keep the footage); S09 altitude chart 14 s (Sullenberger House footage or NTSB photo under the three sentences); quote cards S17, S17b, S19 (about 24 s) where a real House-hearing shot of the speaker exists. Maps, simulator grid, touchdown side-view and QRH card are explanatory and fit the "no photo can show it" test.
9. DOC cards: pages (NTSB report sections) are real documents and match their sentences exactly.

## G. Sources and rights
| Item | Result | Evidence |
|---|---|---|
| True source count | FAIL vs 20-source standard | description lists 14, but items 1 and 3 are the same PDF: 13 distinct URLs, 7 publishers (NTSB, FAA, House/GPO, Coast Guard, Smithsonian, Newsweek, ABC). Actually used on screen or audio: about 10-11 distinct assets. Closing card lists 7 lines. NOTES says about 11-12; I agree. Below 20 and not padded |
| NTSB Figure 2 rights | RISK | no photographer credit printed; a government report can reproduce a third-party photograph, so "public domain" is not confirmed. It is the long's only photo, the thumbnail-adjacent hook of Short B and appears three times in the package. Find the photographer or swap |
| Thumbnail photo | RISK (owner decision) | photographer and licence unknown. It looks like an agency portrait; an unlicensed press photo on a thumbnail risks a claim or takedown. Get the licence or use a Commons portrait (blocked by HTTP 429 earlier) |
| Music | PASS | "Heart of Nowhere" CC BY 4.0 credited. Not verified by human listening (NOTES); my loudness check only |

## H. Shorts
Short A (26.3 s, "unchanged from v3"):
- Hook on frame 0: PASS (caption and radio audio on frame 0).
- Footage mix: FAIL against the owner's "no unnecessary motion graphics" feedback: 0-7.3 s NTSB-data map and 14.7-18.5 s altitude chart plus 18.5-22.9 s CVR quote card; real moving footage is only 7.4 s (about 32% of the 22.9 s before the closing card). Rebuild with stills and footage (House hearing, McHugh, NTSB photo), keeping the radio audio.
- Tags over picture: FAIL (see D). No opening card (see below).
Short B (23.3 s, redesigned):
- Hook on frame 0: PASS. Real FAA audio "We're gonna be in the Hudson" plays from 0.0 s (mean -16.2 dB in the first second), caption and picture on frame 0, no opening card.
- Footer "A TRUE STORY" + title on every pre-card frame: PASS. Closing card 3.4 s with voiced line: PASS.
- Engagement judgement (from frames, ledger and silence map; I cannot listen): CONDITIONAL PASS, clearly better than v3. Strengths: radio-call hook, a withheld two-word answer ("The answer is two words") and a payoff with yellow "ACTUALLY NOT." on a boom at 15.7 s (after 0.37 s of silence), fast word-pop captions, 23 s with no fat. Weaknesses: (1) the first 2.7 s is a static still with the label on top, and the hook audio is only 2.7 s long; (2) 7.4-13.9 s is 6.5 s of flat narration over silent hearing talking heads, the slowest stretch; (3) after the hook there is no further real sound, only synthetic ticks (disclosed); (4) the payoff is a text card, no motion; (5) it shares the "75 seconds" sentence, the Coast Guard camera and the "155 survived" ending with A, so the angle is only partly different.
- Framing: WARN. 16:9 sources sit as a small strip (about 1080x608) over blurred fill instead of crop-to-fill over the 1080x1344 picture area (v5 item 7), so the picture is under half of the screen; the hook photo and the Coast Guard clip look small. Crop to fill (the NTSB photo and the House shots crop well).
- Tags over picture: FAIL (D), including a tag box over the transcript text at 13.9 s.
- No opening card (A and B): the locked v5 template requires a 2.0 s opening card at frame 0. The brief calls for no opening card on B; confirm with the owner that the footer design replaces the card on both.
- Real footage seconds in B: about 12.5 s of the 19.9 s before the card, 2 stills (NTSB photo, CVR page); synthetic sound design not verified by ear.

## Prioritized fix list
1. Remove all on-screen source tags (long, A, B) unless the new standard overrides the 14 Oct rule; move credits to the description. Re-render the long (about 30 spans) and both Shorts. [high, owner rule]
2. Rebuild Short A without the map, chart and quote card; use real footage and stills, keep the FAA radio hook. [high, owner feedback]
3. Chapter cards 5.0 s each (opening 5.0 s); shift audio, captions and chapters by +9.6 s; update the description chapter times (recompute all five chapter times from the new card positions). [high, standing rule]
4. Short B: crop to fill the 1080x1344 area, drop the tag, cut the 6.5 s mid-stretch to about 4.5 s, give the opening still a motion or cut at 1.5 s, make the payoff a short real shot. [medium]
5. Replace the weak real shots: Newsweek S06 (blurred), the 35 s ABC interview over rescue footage, and the graphics listed in F-8 with real footage, stills or hearing footage. Report the new real-footage % (target 70%: unattainable with the held material, say so to the owner with 42.4% as the honest number). [medium]
6. Closing voice on both Shorts: use the level-flattened take; fix the closing-card colon break. [medium]
7. Resolve rights: the NTSB Figure 2 photographer and the thumbnail photo licence; delete the "not known" line from the public description. [medium, risk]
8. Put musicB preview into sully_long_v4/, fix the NOTES (4.7 s waveform card remains), add the Sully assets to ASSET_REGISTRY.md. [low]
9. Re-run this QA after the re-render, and read the two new STANDARD files (STD? items) before the owner sees it.
