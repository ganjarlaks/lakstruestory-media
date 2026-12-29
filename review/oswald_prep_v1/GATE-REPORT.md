# GATE REPORT: Lee Harvey Oswald : Shot On Live TV (long film, planned Wed 20 Jan 2027)

**Result: GATE FAILED on the strict-footage standard. Nothing was rendered.** Delivered: thumbnail, script v1, source list, this report.
Checked Tue 29 Dec 2026, only on hosts reachable from the cloud workspace (archive.org downloads and HTTP range reads, no 401s, no blocks circumvented).

## Numbers (honest, estimates marked)
| Test | Standard | Result |
|---|---|---|
| Strict real footage, matched to the sentence it sits under, at 480p or better, each clip once | >= 70% | **about 45-55% realistic; about 65% theoretical ceiling** (estimate on a ~8:30 cut of ~510 s) |
| Distinct sources | >= 20 | **10 confirmed reachable** (6 footage families + 4 document sets); about 14 if every document set tested reachable. Not padded. |
| Footage that matches the first half of the story (Marines, USSR, Mexico City, motorcade, Dealey Plaza, Tippit, Texas Theatre, Parkland, Ruby up close, funeral, Warren hearings) | visual-match SOP | **none found at 480p+ on reachable hosts** |

## What passed (usable, 480p or better, no third-party overlay)
| Item | Host | Format | Useful seconds | Matches |
|---|---|---|---|---|
| NARA 87-41 (.mpeg, public domain) | archive.org gov.archives.li.87-41 | 720x480 | ~160 s (hallway ~75 s, press scramble ~55 s, basement line-up and shooting ~30 s; anchor ~25 s excluded, not Oswald) | Fri 22 Nov hallway statements; Sun 24 Nov basement |
| NARA 87-6 (.mpeg, public domain) | gov.archives.li.87-6 | 720x480 | ~36 s silent film of the crowded corridor/basement | same events; may overlap 87-41 |
| JFK Exhibit 8 (public domain mark) | JFKExhibitNumberEight19630816 | 644x480 | ~101 s | New Orleans leafleting, 16 Aug 1963 |
| Universal Newsreel 28 Nov 1963 (public domain mark) | UniversalNewsreelVolume36Release9711-28-1963 (.mov 1280x720) | 720p | ~10 s | the shooting, as newsreel |
| Marina Oswald at Warren Commission (public domain mark) | MarinaOswaldTestifies | 640x480 | ~204 s | only the lines about Marina (~25 s of narration) |
| ABC Nov 1963 live coverage | archive.org (1280x720, 4:3 picture) | 960x720 usable after cropping the burned-in timecode | several minutes of crowd and anchor | **identification of the exact scene is not settled** (crowd at about 11:30-11:40 on the tape clock), network copyright, highest Content ID risk. Not counted as matched. |

## What failed
- SS_OSW (LeeHarveyOswaldFootage, 640x472): same shots as NARA 87-41, a worse copy. Counts as the same source.
- Below 480p, not covered by the SD waiver: NARA 320x240 mp4s, RAW basement transfer footage (480x360), Zapruder WFAA interview (480x360), Love Field local TV (480x360), NBC Saturday #2 (640x358), Jack Ruby press clip (384x288).
- Burned-in third-party overlays that cannot be cropped: Periscope Film (watermark and timecode), Farrar motorcade compilation (channel branding), Minsk documentary (VOA/RFE logos and lower thirds on the lower frame, only ~half-usable), TSBD interviews (caption lower thirds).
- NBC Saturday 23 Nov #1 (16,446 s, 720p): sampled every 180 s for the whole tape. It is Washington coverage (anchors, White House, cathedral, funeral preparations). **No Dallas police-station scenes.**
- CBS 23 Nov item: Washington focus plus a CBS bug.
- Wikimedia upload hosts return 400 from here, so no stills from there.

## Why this fails the standard
The film's first third and last third have no matching real moving pictures on reachable hosts. Filling them with generic or later footage breaks the 29 Dec visual-match SOP. Motion graphics and stills can carry it only as a supplement, not the majority, so strict real footage lands well under 70%.

## Other risks if it is ever built
- Heavy-lock queue on /tmp/heavy.lock held about 16 other jobs when checked, so TTS and render would wait hours.
- Content ID claims on the ABC and NBC material are likely (owner accepts claim risk).
- Graphic-footage SOP applies: the shooting appears in NARA 87-41, 87-6 and the newsreel, all standard definition, so the warning card and bottom-left label are required.

## Options for the owner (decision needed, none taken)
1. Move the slot and wait for the owner to supply or approve footage: Zapruder-era and Dealey Plaza material (for example the Dallas Police radio and Nix/Muchmore films if a reachable >=480p copy is found), Ruby press clips at 480p+, Warren Commission hearing film.
2. Approve a limited exception for the sub-480p items listed above (the SD waiver currently stops at 480p). That would lift the share, probably to about 70%.
3. Reshape the film to the footage that exists: a tighter "Friday night to Sunday morning" film (22-24 Nov only, about 6 minutes), for which strict share would be about 70-75%. The Drifter chapter (Marines, USSR, New Orleans) would be dropped or kept as short motion graphics.
4. Keep the slot as is and publish the script as a motion-graphics-led film with stills (does not meet the strict-footage standard).
Pulling the slot forward from 20 Jan is not possible while the gate is open.

## Claim risk
Medium. Contested points are written as what the record shows (Warren Commission 1964, HSCA 1979, National Academy of Sciences review 1982). See VERIFY tags in SCRIPT-V1.md before any recording.
