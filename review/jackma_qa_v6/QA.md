# QA Jack Ma v6 long + Shorts v5 + thumb v1 (29 Dec 2026; planned Sun 3 Jan 2027 08:00 JKT)
Verdict: FIX FIRST (small re-cut, not a rebuild). v6 fixes every v5 blocker (burned source tags, Bloomberg/NOS/Reuters logos, 2.6 s cards, boxed Shorts). It still misses four owner numbers or rules by its own admission or on inspection: strict real footage 63% (< 70%), 19 sources (< 20), chapter 1 uses later interviews for the early years, and some third-party captions are still burned in (BBC explainer graphic, Chinese Douyin-style captions). Short B is better but not yet attractive; Short A is good but its description lists footage it does not contain.
Method: ffprobe, loudnorm, full decode, blackdetect (card times), about 100 frame samples of the long (6 s grid at two offsets plus single frames), 18 frames per Short, silencedetect, ledger and files read. Not human-listened; narration text not in the package, so facts were checked against DESCRIPTION, captions and on-screen text only. Frame-sample timestamps are within about +-3 s.

## Technical
| Item | Result |
|---|---|
| Long v/a duration | PASS 490.533 / 490.533 s, 1920x1080, 30 fps, 14716 frames, constant rate |
| Full decode | PASS clean (no errors) |
| Loudness | PASS long -16.1 LUFS, TP -5.6 dBTP; Short A -16.2 / -4.3; Short B -16.1 / -4.7 |
| Length 8:00-9:00 | PASS 8:10 |
| Opening card 5.0 s, carries warning | PASS (blackdetect 0-4.83 plus fade; warning text on card) |
| Chapter cards 5.0 s | PASS 38.6-43.4, 161.8-166.7, 253.9-258.8, 336.0-340.9 |
| Closing + references cards | PASS close1 7.0 s (474.4-481.5) + refs 9.0 s |
| 4 chapter cards match description | PASS titles and times (0:38, 2:41, 4:13, 5:36, closing 7:54) |
| Real hook right after opening card | PASS Bloomberg 2017 "We always step ahead of the regulators..." real sound, captioned |
| Real-sound moments >=4 | PASS 7 (HOOK, KFC, DBANK, SUMMIT, FIGHT, LIFE, SPOT) |
| Description order and size | PASS warning, summary, chapters, sources, credits, hashtags; 3555 chars |
| Hashtags | PASS 9, #lakstruestory included |
| Title | PASS "Jack Ma : The Vanishing Billionaire", Title Case, same on Shorts and thumb |
| Music licence/credit | PASS "Dark Fog" Kevin MacLeod CC BY 4.0 with licence link. Minor: long description has no "Source:" URL line (Shorts do) |
| Closing does not promote help | PASS (closing card is the line "The biggest IPO in history never happened. He was unseen for almost three months." plus refs) |
| Placeholders | PASS none |

## Owner rules on the long
| Item | Result |
|---|---|
| No burned source/credit/place/date tags | PASS none seen in any sample (v5 tags are gone) |
| No third-party logos, captions, watermarks, tickers | FAIL (partial). Gone: Bloomberg/NOS/Reuters/GPO logos, Bloomberg red lower-third, Dutch subtitles, NOS ident. Still in picture: (a) BBC explainer graphic burned in "New Tab / www.aliba / Chinese ecommerce" (about 1:18-1:22); (b) a Microsoft Surface store page (BBC b-roll, about 1:24-1:27: third-party brand, and it is not an "early Alibaba page" as the ledger says); (c) Chinese hard-coded social captions on the Hangzhou school clip (about 7:18-7:27: "被发言 萌到了!", "门口偷瞄......", "看一看 陶艺教室"); (d) a cut-off "JACK MA / FOUNDER" event lower-third fragment at the start of the FIGHT clip (about 3:50); (e) red Bloomberg wipe bars in one B-roll frame (about 0:28); (f) a red ring marker over Ma's chest in one video-message frame (about 6:36, seen once, verify). In-frame set signage (WEF, Kyiv forum, WSJ behind Joe Tsai, Bund Summit) is a set, not an overlay: acceptable, disclosed in NOTES for WSJ only |
| Opening/chapter/closing cards 5.0 s | PASS |
| References card lists all sources | FAIL. Lists 9 moving + 7 documents but omits the 3 Commons photos (West Lake, Great Hall, Hangzhou Normal Univ.) and the music credit; says "Davos January 2017" although the KFC clip backdrop reads "Annual Meeting 2018 Davos-Klosters" (NOS-supplied footage). Add Commons names, Kevin MacLeod, "Davos 2017 and 2018 (via NOS)" |
| Stills (photos + doc stills) <=10% | PASS ledger: photos 13.3 s (West Lake, HZNU, Great Hall) + BBC team photo 6.7 s = 20.0 s; document stills 7 x 3.2-5.0 = 26.3 s; total 46.3 s = 9.44% of 490.5 s. Frame sampling agrees: only West Lake, HZNU, BBC team photo, Great Hall and the 7 documents are static; no frame-grabs-as-stills this time (v5 issue gone). Very close to the cap |
| Stills before graphics; no unnecessary graphics | PASS 0 s motion graphics; documents are real |
| Strict real moving footage >=70% | FAIL. Claimed 63% strict (82% incl. PARTIAL). Below 70%. My judgement is that the strict figure is optimistic: several rows tagged EVENT are really stand-ins (NOS Ant mascot under "2019 handover", Singles' Day gala screen at about 7:45 under the Tsai line, Alibaba gate under "no role", a PBOC building for "a statement"). Honest strict is about 55-60% |
| >=20 sources where reachable | FAIL by one: 19 (9 moving + 7 docs + 3 Commons). Not padded, which is correct. But reachable candidates were skipped: the CBIRC/PBOC 2 Nov 2020 draft-rules notice (ledger S10.1 admits "the draft-rules notice is not shown"), the Bund Summit full speech text, Alibaba's own Sept 2014 F-1 or the SEC IPO page, the Ant offering press release |
| Visual-match SOP, ledger | PASS the ledger exists, per-sentence (48 rows), with honest PARTIAL flags (11). Lacks per-row timecodes in the table, minor |
| Visual-match SOP, chapter 1 | FAIL (see audit below): the exam, graduate-teacher and rejected-jobs sentences are illustrated by Ma speaking at Davos 2017/2018, flagged PARTIAL. The SOP says no later interview standing in for the early period. The flag is honest, but flagging does not make it compliant |
| Ledger honesty / arithmetic | PASS sums are consistent: cards 41.0 s, stills 46.3 s, graphics 0. Ledger times match the file (cards verified) |

## Visual-match audit (sentence by sentence, from samples against ledger)
Chapter 1 "The Teacher" (0:43-2:41), where the SOP bites:
- Birth/Hangzhou: West Lake Commons photo. OK as place (no period photo exists).
- Exams/teacher training: Davos 2017 clip of Ma (later interview) then Hangzhou Normal University photo. The interview is a stand-in. VIOLATES SOP (PARTIAL). Compliant part: the HZNU photo and the real-audio rejection and KFC story told by Ma himself (the footage is Ma talking about that very period with captions of his words; this is acceptable primary testimony, not a stand-in).
- "30 jobs rejected": about 8 s of a Ma stage hologram/blue frame (about 1:00-1:05) then Davos with the caption "applied for so many jobs": the hologram frame matches nothing in the sentence. Replace or cut.
- KFC (real-sound 18 s): Davos 2018 wide shot, a still wide of a panel for about 12 s with caption. Matches the words (his telling), weak picture.
- Founding years (1:18-1:32): BBC lobby with burned BBC explainer text, Microsoft Surface web page (not Alibaba), then the real early team photo (good, EARLY). Only the team photo truly matches. The Surface page and BBC text are the worst frames in the film.
- Company growth, NYSE 2014, Netanyahu/Canada PM meetings (about 1:36-2:05): NYSE facade, BABA screen, Ma with PM: match well.
- Davos 2017 for "I started my first business in 1992 / $5,000 loan took three months": his own words on that period, subtitled, real sound: accepted.
Chapter 1 conclusion: about 35 s of the first 120 s are genuine early-period or on-point material; the rest are place photos and later interviews. It does not fully meet the SOP. v5 was worse (generic desks and exam halls are gone), so this is a real improvement, but I would not call it compliant. Options that stay honest: cut the exam sentence to one line and show HZNU photo only; keep Ma's own telling as clips; add the Hangzhou Teachers Institute document or a map graphic only if no stills exist.
Chapters 2-4: PASS in the main. Bund Summit footage, summit hall, the CSRC, SSE, SAMR and PBOC documents, the NOS reports, the 20 Jan 2021 video message, the 2023 Hangzhou school return and the Great Hall all show what the sentence names. Stand-ins that are labelled PARTIAL and acceptable if few: NOS Beijing correspondent at night under "silence" (several uses, same correspondent about 8 times, repetitive), analyst with glasses (HK) under "state control" for about 40 s, Joe Tsai / gala under the last line.
One accuracy note: the 3:50 FIGHT clip is the Kyiv International Economic Forum (a different event) and the ledger says so; the description does not. Acceptable as a clip of his own words, but the narration should not imply it was the Bund Summit.

## Facts and framing (description, hooks, cards)
- 24 Oct 2020 Bund speech, 2 Nov summons by four regulators (PBOC, CSRC, CBIRC, SAFE) of Ma and two Ant executives, 3 Nov SSE suspension, 5 Nov planned listing, about USD 34 bn: PASS, consistent with the sources.
- "almost three months without a public appearance": PASS (24 Oct to 20 Jan = 88 days); the closing card says "He was unseen for almost three months". The record says "no public appearance"; "unseen" is a little stronger. Suggest "had no public appearance" on the card and in the Short hooks.
- "The biggest IPO in history never happened": framed as the halted offering; acceptable as a hook since it did not happen on that date. Suggest "was halted" in the card for precision.
- Contested claims (why the offering was halted, reasons for the absence): PASS framed as "what the public record shows".
- Document labels "Chinese originals, English labels by the channel": PASS.
- Thumbnail: PASS technically (SOURCE.txt, greyscale, title hook "The [Vanishing] / Billionaire", credit line in description). Photo rights unknown, owner-supplied; disclosed honestly.

## Shorts v5
| Item | Short A (26.97 s) | Short B (27.57 s) |
|---|---|---|
| v/a duration | PASS 26.967 / 26.960 | PASS 27.567 / 27.550 |
| <=30 s | PASS | PASS |
| LUFS / TP | PASS -16.2 / -4.3 | PASS -16.1 / -4.7 |
| NO opening card, hook on frame 0 | PASS (Ma 2017 quote, voiced and captioned) | PASS ("The biggest IPO in history never happened.", yellow IPO/never) |
| Footer "A TRUE STORY" + title | PASS on every frame before the closing card | PASS |
| Closing card 3.4 s, spoken "Watch the full video at our channel" | PASS card from 23.57 s, voice from about 24.0 s | PASS card from 24.17 s, voice about 24.5 s |
| Closing caption wording | NOTE: card says "Watch the full video at our channel"; template v5 says caption "Full video at our channel". The owner's voiced line is satisfied; low priority | same |
| Full-width crop-to-fill, no boxed picture | PASS | PASS (document at 9-10.5 s fills width, text-only crop) |
| No source tags / logos / captions | PASS | PASS |
| Same title as long | PASS | PASS |
| Fast cuts, yellow key words | PASS cuts about every 1.5-3 s, yellow regulators / train station / halted / three months | PASS cut about every 1.5 s, yellow IPO/never/speech/disappeared/never |
| Engaging | YES. Strong open and a payoff line "almost three months". Small black gap about 0.5 s before the closing card (22.3-23.5 s picture area empty with footer) and a 0.35 s silence at 15.6 s | PARTIAL. Better than v3/v4 (cuts, cover-crop, yellow words), but frame at 1.5 s is a blurry out-of-focus crop (looks like a bad frame), 9-12 s is a plain Chinese-text document crop and the Ant mascot (low interest), the payoff "Our respect for teachers has never changed" is a real quote but off-hook and weak; it does not return to the hook. Judge: v5 fixes framing and pacing, not yet the "attractive" complaint |
| Description truthful | FAIL. SHORT_A_DESCRIPTION credits "Shanghai Stock Exchange decision of 3 Nov 2020 (document)", an SSE building photo (Commons, CC) and NOS Bund footage; Short A contains no document and no still (NOTES say zero stills). It does contain a Bloomberg anchor and Alibaba-building b-roll and an NOS correspondent. Rewrite footage credits to match (Bloomberg News 2017 interview, Bloomberg 2020/2021 reports, NOS correspondent report, Reuters/Alibaba building if used) | PASS (NOS, SSE notice); "Ant Group building" is NOS |
| Hashtags | PASS 7, includes #lakstruestory | PASS 7 |

## Template conflicts (owner wins, note only)
- Opening card: producer template v5 wants a 2.0 s opening card at frame 0 and the grey credit line; owner says no opening card and hook on frame 0 plus footer. Followed owner. Credit line under captions was dropped for the footer; fine.
- Closing caption text: see note above.

## Prioritized fix list
1. Long, owner numbers: raise strict real footage from about 63% to 70% (also counting honestly). Cut or replace the PARTIAL/stand-in blocks: hologram frame in "30 jobs" (about 1:00), Surface page and BBC explainer text (about 1:18-1:27), repeat NOS correspondent shots, Singles' Day gala frame. If the 70% cannot be reached with real footage, ask the owner for a waiver instead of reporting a pass.
2. Long, third-party text: remove or crop (a) BBC "New Tab / Chinese ecommerce" graphic, (b) Microsoft page, (c) Chinese burned captions on the Hangzhou school clip (crop to the lower-third band, or zoom), (d) FOUNDER fragment, (e) red ring marker check.
3. Long, sources: add one or two reachable documents (CBIRC/PBOC 2 Nov draft rules, SEC/Alibaba F-1 or Bund speech text) to reach 20 without padding; show the draft-rules notice where S10.1 admits it is missing.
4. Long, chapter 1 SOP: drop or shorten the exam line, use HZNU photo and Ma's own telling only, tag nothing as EARLY that is not.
5. Refs card: add the three Commons photos, Kevin MacLeod "Dark Fog" CC BY 4.0, and "Davos 2017 and 2018 (via NOS)". Also add Source URL for the music to the description.
6. Closing card: "had no public appearance for almost three months" rather than "unseen" (optional precision), same in Shorts hooks.
7. Short A description: correct the Footage line. Remove 0.5 s black gap before the closing card.
8. Short B: replace the blurred frame at 1.5 s and the document crop at 9-10.5 s with moving footage (Ant mascot or Jan 2021 video message earlier), and end on the "almost three months" line before the closing card so the hook closes.
9. Optional: closing caption text "Full video at our channel" per template.
Nothing is scheduled. Needs the owner's explicit yes on title, hashtags and time. Not ready to send to the owner until items 1-5 and 7 are done, or the owner is told plainly about the 63% / 19-source shortfalls and decides to waive them.
