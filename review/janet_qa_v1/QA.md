# Janet Jackson package QA v1 (1 Jan 2027)
Package: review/janet_prep_v2/ (long janet_long_v1_1080p.mp4, thumbnail.png, TITLE.txt, DESCRIPTION.txt, BUILD_REPORT_2027-01-01.md, ledger.json, shorts A-D + descriptions). Slot Sat 9 Jan. Nothing modified, nothing uploaded.
Method: SOP-MASTER read first. ffprobe; ffmpeg ebur128 (LUFS, true peak); blackdetect, freezedetect, silencedetect; signalstats frame scan of every card; contact sheet of the whole long every 4 s (all viewed) plus 1 fps sheets over 48-57, 56-80, 79-91, 96-120, 140-164, 170-194 s; 1 fps sheets of all four Shorts; caption-band pixel scan at 10 fps; faster-whisper small.en transcript of the long and the Shorts (timings +-0.5 s); archive.org metadata and chriszabriskie.com fetched for the music licence; ledger.json re-summed. Not done: human listening pass, Content ID. Timestamps are file time, mm:ss, approximate to about 1 s unless stated.

## VERDICT: NOT READY. Fix list at the bottom. Hard fails: burned-in third-party marks (long and Shorts A, B, C, D), dead black picture under narration (long 0:17.5, Short A 3.4 s, Short C 1.2 s), card lengths off the standard (chapter 5.5 s, refs 9.0 s) with the 8:00 floor only cleared by that padding, thumbnail text differs from title, ledger does not reconcile with the file, real moving 75-76% (< 80%), Short C about 60% graphics and a 5 s still, music licence version not confirmed on the source page, and a very large share (about 135 s, 28%) from one high-risk documentary.

## A. LONG (1920x1080, 30 fps, AAC 48 kHz stereo, 482.73 s = 8:02.7)
| Item | Result | Finding |
|---|---|---|
| Runtime 8:00-9:00 | PASS (fragile) | 8:02.7. Only passes because of padded cards: opening 6.5 s (first 3.6 s has no audio at all, 0:00-0:03.6), four chapter cards 5.5 s instead of 5.0 (+2.0 s), closing 6.0 s, refs 9.0 s instead of 5.0 (+4.0 s). With standard cards the film is about 476.7 s = 7:56.7, under the floor. Needs about 3.5 s of real content (one more scripted line with footage), not longer cards |
| Dead air | FAIL (1 item), otherwise PASS | Black picture 0:17.5-0:19.1 (1.6 s, 17.47-19.07) under "...would spend more than eight years fighting over" (hook). No audio silence over 0.4 s anywhere after 0:03.6 (music bed continuous); inter-line pauses are 0.7-1.0 s, no long holes. Other black stretches are our timeline and fine graphics (6:00-6:02, 6:48-6:55, 7:16-7:22) |
| LUFS -16 +-0.5 | PASS | -16.1 LUFS, LRA 3.9 |
| True peak <= -1.5 | PASS | -4.2 dBFS |
| Decode | PASS | clean |
| Opening warning card | PASS | 0:00, content note present and matches DESCRIPTION |
| 4 chapter cards 5.0 s | FAIL | each is 5.5 s by frame scan (black 5.33 s plus fades): ch1 at 0:26.5, ch2 at 2:00.4, ch3 at 3:24.5, ch4 at 4:13.5. Layout matches template ("CHAPTER ONE ... 1 / 4") |
| Warning card | PASS | standard wording |
| Refs card standard | FAIL on duration only | 20 lines, single centred column, heading and laurel as McAuliffe, no grey note: PASS. Duration 9.0 s (7:53.7-8:02.7) vs 5.0 s: FAIL. The 20 lines are very small at 1080p (readable only paused) |
| Closing card standard | PASS layout, WARN length | two voiced lines + rule + laurel, same geometry as McAuliffe. 6.0 s (7:47.4-7:53.7) vs 5 s in McAuliffe; voiced lines run to 7:53 so it is not silent padding |
| Thumbnail | FAIL | 1920x1080 PNG, owner photo, "A TRUE STORY". Text reads "The Super Bowl Controversy" but the title (and opening card) is "Super Bowl Controversy". Remove "The" |
| TITLE.txt | PASS | exactly "Janet Jackson : Super Bowl Controversy" |

### A1. Footage mix and ledger
| Item | Result | Finding |
|---|---|---|
| Ledger matches file | FAIL | ledger rows sum to 491.73 s, the file is 482.73 s (+9.0 s; drift visible at each card: ledger puts ch2 at 2:03.0, ch3 at 3:28.9, ch4 at 4:18.9, closing at 7:56.7 vs measured 2:00.4, 3:24.5, 4:13.5, 7:47.4). Category totals (moving 368.3 + photo 44.0 + doc 13.1 + gfx 22.8 + cards 43.5) = 491.7, so BUILD_REPORT percentages use the wrong denominator. Corrected on the ledger's own total: moving 74.9%, stills 11.6% (photo 9.0 + doc 2.7), graphics 4.6%, cards 8.8%. Card seconds in the ledger (6.5/5.5x4/6.0/9.0 = 43.5) do match the file, so the over-count is in shot pieces (crossfade overlap not subtracted) |
| Real moving ~80% | FAIL (disclosed) | 75-76% of runtime; 82-84% excluding cards. Below the SOP basis (runtime). BUILD_REPORT discloses the shortfall honestly; per SOP section 1 this needs owner decision/waiver or more moving footage in place of court cards (25 s) and Hearing stills |
| Stills <= 15% | PASS | photo 44.0 s (court caption cards with real audio 32.9 s + frozen documentary photos) + doc 13.1 s = 11.6-11.8% |
| Graphics <= 5% | PASS (thin) | 22.8 s = 4.6-4.7%: "20 x $27,500" 6:00-6:06, two-step timeline 6:47-6:55, timeline 7:15-7:25 (the three gfx). No room left to add any graphic |
| Cards reported | PASS | 43.5 s matches |
| Strict vs related reported separately | PARTIAL | ledger "strict" is 0 (never computed); BUILD_REPORT gives a hand estimate (~287 s, ~60% of content). My own frame-by-frame count: strict about 240 s = 55% of content excluding cards (about 50% of runtime); related B-roll about 28%; mismatch or dead about 13%. Builder is about 5 points generous |
| True source count | PASS with caveat | 20 listed and on card and description. Only 8 are footage originators (C-SPAN x3, halftime upload, ARTE doc, Hey Hey, Rhythm Nation compilation, Damita Jo clips). The other 12 are fact references. The ARTE excerpts carry many embedded third-party TV clips not listed (see marks) |
| Exposure moment never shown | PASS | frames 2:50-3:14 (170-194 s) checked at 1 fps: halftime stops at performers, crowd, Kid Rock; no exposure, no after-image. Caveat: 2:54-2:55 is Janet at a podium with long curly hair (a much later event, not 2004) and 3:00-3:03 are generic crowd reactions under the "exposed" line |

### A2. Strict narration-to-picture match (mismatch or dead picture; everything not listed is strict or acceptable related)
| File time | Narration | Picture | Class |
|---|---|---|---|
| 0:17.5-0:19.1 | "...fighting over" | black | dead |
| 0:43-0:50 | "appeared on television beside her brother Michael" | purple stage + burned-in end-credit text of a documentary | mismatch |
| 1:09-1:21 | Good Times, Different Strokes, Fame; marriage to James DeBarge | Janet in unrelated talk-show/interview shots; Rosie O'Donnell Show and a Rolling Stone cover 1:14-1:17 | related at best |
| 2:52-3:03 | B4/B5 finale, costume | Brian May and audience close-ups, crowd, Kid Rock, Janet at podium (later event) | related, not the moment |
| 3:04-3:10 | "CBS had a five-second delay..." | CNN commentators, then Timberlake (ET Insider) before his line at 3:19 | mismatch/order |
| 3:32-3:34 | "Jackson and Timberlake both said it did not" | Janet on stage with a man in a red hoodie (NBC bug) | mismatch |
| 3:48-3:58 | Grammys, Viacom airplay | Conan, Tito Jackson interview, generic concert lights | related |
| 4:04-4:08 | Damita Jo / AP headline | an unnamed interviewee with eyes closed | related |
| 4:32 | "complaints were about CBS and the stations" | newspaper "FCC proposes fine against Clear Channel" (a different company and fine) | misleading, related |
| 4:36-4:44 | "On the eleventh of February, Powell... testified" | 26 Feb hearing footage (executives), Powell never pictured; not disclosed in DESCRIPTION "About the pictures" (only in BUILD_REPORT) | mismatch + disclosure |
| 5:04-5:22, 6:20-6:23, 7:08-7:12 | various | lower-thirds "Alex Wallau ABC" / "Gail Berman FOX" while narration is about Viacom/CBS, CBS's appeal, and the 2011 ruling | mislabels the speaker's relevance |
| 7:24-7:35 | Powell, 2014 "really unfair" | Wurtzel, Hogan, Walden (2004 witnesses/members) | mismatch |
| 7:43.5-7:47.4 | "Jackson has said from the start that it was an accident." | comic bakery/doughnut clip from a music video | tone and content mismatch, replace |
Strict matches are good in: 0:48-1:05 (Hey Hey audio), 1:21-1:30 (Jimmy Jam), 1:30-1:50 (Rhythm Nation, tours), 2:12-2:50 (Houston, MTV photo, CBS sign, Diddy/Nelly/Kid Rock), 3:12 (Janet's statement), 3:36, 3:44, 4:00 (newspapers), 4:48-5:42 hearing with real audio, 6:00, 6:32-7:05 court cards with real audio, timelines, 7:36-7:40 Timberlake and apology text.

### A3. Burned-in third-party marks (long) — FAIL
| Time | Mark | Source |
|---|---|---|
| 0:51.5-0:56.0 and 1:21.7-1:25.5 | "HEY HEY It's Saturday" logo top-left (two windows, about 8 s total; confirmed at 1 fps, clean between) | 1995 Australian TV |
| 0:43-0:45, 0:47-0:49 | documentary end-credit text ("Producers..., Co-producer...", "Director of photography..., Video editor...") | ARTE doc |
| 1:14-1:17 | "mytalkshowheroes" watermark bottom-right, Rosie O'Donnell Show | embedded in ARTE |
| 1:54-1:55 | CBS eye bug bottom-right (Late Show) | embedded in ARTE |
| 2:08-2:09 | "Rol-Topspeed Halftime Show" sponsor logo bottom-left | halftime upload |
| about 2:32-2:50, 2:58-3:03 (faint at 0:24) | Univision-style "U" bug top-right on all halftime excerpts; description calls it "CBS broadcast" | halftime upload |
| 3:08-3:10 | "ET The Insider" logo and "abc" bug | embedded in ARTE |
| 3:14-3:18, 3:19-3:22, about 3:52 | documentary lower-thirds "Rachel Abrams, Reporter, The New York Times", "Alan Light", "Tito Jackson" | ARTE doc |
| 3:32-3:34 | NBC peacock bug | embedded |
| 3:44-3:47 and 7:36-7:38 | watermark "(C) THE RECORDING ACADEMY" | Grammys clips |
| 4:16-7:35 (all hearing shots) | C-SPAN bug, "Today" tag, speaker lower-thirds; 4:40 large "C-SPAN" logo | C-SPAN (CC0 but the bug is a third-party mark) |
| 4:36-4:37 | C-SPAN promo ticker "Schedule Update: French Nat'l Assembly: Religious Symbol Ban, Saturday 7:10am ET C-SPAN2" | C-SPAN |
| 6:32-6:47, 6:56-7:05 | C-SPAN2 bug and court-card graphics ("America & the Courts") | C-SPAN2 |
The Hey Hey report is confirmed (two windows above). C-SPAN bug: replacing is impractical (it is in nearly every hearing frame); treat as an owner waiver decision given CC0 and that it doubles as the source credit; the other marks can be cropped, delogo'd or the shot swapped. The ET/abc, NBC, CBS, Univision, Recording Academy and mytalkshowheroes marks are the ones that trigger claims and should be removed.

### A4. Claim risk (by source, for the rights log)
| Source | Ledger seconds | Risk |
|---|---|---|
| ARTE "The Dressing Down of Janet Jackson" (this is the FX/Hulu/NYT Presents film "Malfunction", 19 Nov 2021) | AR rows 134.8 s (moving 110.7 + doc 13.1 + photo 5.1 + frozen parts) = 28% of runtime, not the 117 s in BUILD_REPORT | HIGH. FACTS.md item 12 says the film is "not used", which contradicts this. It contains its own embedded clips (Rosie, Late Show, Conan, ET, CNN, NBC, Grammys, SNL) and 4 interviewees with lower-thirds. Also the DESCRIPTION does not say these clips are inside a documentary |
| Halftime upload "Full HD 60fps" (HS) | 44.9 s | HIGH. Fan/re-upload with Univision bug; attributed in DESCRIPTION and refs card to "CBS broadcast". Fix attribution or source |
| Rhythm Nation compilation (RN) and Damita Jo clips (DJ) | 27.3 + 26.4 s | MEDIUM-HIGH (music-video visual fingerprints, SNL/NBC material) |
| Hey Hey It's Saturday | 12.4 s + 14.5 s clip with real audio | MEDIUM |
| C-SPAN x3 | about 105 s video + 32.9 s cards | LOW (CC0 confirmed on archive.org metadata for all three items) |
Narration claim-risk flags (see section D): "wardrobe malfunction" attribution; Timberlake "under the impression" line; "seven top-five singles" and early-career facts.

### A5. Description and credits (long)
| Item | Result | Finding |
|---|---|---|
| Order and length | PASS | warning, summary, chapters, sources, About the pictures, credits, rights note, hashtags. 3,310 characters (limit 5,000) |
| Chapter timecodes | PASS | 0:00, 0:26, 2:00, 3:24, 4:13, 7:47 match frame-measured card starts (0:26.5, 2:00.4, 3:24.5, 4:13.5, 7:47.4) |
| 20 sources | PASS | 20 lines, same as the refs card. Not all are footage, see A1 |
| "Sources are credited in this description." | PASS | present |
| Hashtags | PASS | 9, includes #lakstruestory |
| AI voice credit | PASS | "Narration: Fraser voice (AI voice clone)" |
| Halftime attribution | FAIL | "CBS broadcast ... (short excerpts from before the incident; Internet Archive)" but the file used is a Univision-bugged upload |
| ARTE/picture disclosure | FAIL | "About the pictures" does not say the hearing picture over the 11 Feb line is from the 26 Feb hearing, nor that documentary excerpts contain other networks' clips |
| Music licence | WARN, see C | says CC BY 3.0 |

## B. SHORTS (1080x1920, 30 fps, AAC)
| Item | A | B | C | D |
|---|---|---|---|---|
| Length <= 30 s | PASS 25.8 | PASS 22.7 | PASS 28.2 | PASS 25.5 |
| LUFS -16 +-0.5 | PASS -16.2 | PASS -16.3 | PASS -16.2 | PASS -16.2 |
| True peak <= -2.0 | PASS -4.6 | PASS -4.7 | PASS -4.7 | PASS -4.7 |
| Hook on frame 0, no opening card | PASS (strongest line) | PASS, mid-strength ("CBS had a five-second delay...") | PASS (closing lines of the long as hook) | WEAK hook ("Viacom, which owned CBS...") |
| Footer A TRUE STORY + title | PASS | PASS | PASS | PASS |
| 3.4 s voiced closing card, "Watch the full video at our channel" | PASS 22.4-25.8 (voice 22.9-24.8) | PASS 19.3-22.7 | PASS 24.8-28.2 | PASS 22.1-25.5 |
| Same title as long | PASS | PASS | PASS | PASS |
| Stills <= 3 s | PASS | PASS | FAIL: Third Circuit Scirica card about 10.6-15.9 s (5.3 s, near static) | PASS |
| Dead/black picture under narration | FAIL 3.4-5.0 s (1.6 s) | PASS | FAIL 1.2-2.4 s (1.2 s) | PASS |
| Graphics share | none | none | FAIL about 16 s of 24.8 s content (about 60%): timelines 4.4-10.2 s and 15.9-24.8 s; builder admits "graphics-heavy by design" but SOP cap is 5% | none |
| Third-party marks | C-SPAN bug, "Today" tag, lower-thirds throughout (0-22 s) | "ET The Insider" logo and abc bug 4.3-7.2 s; NYT lower-third "Rachel Abrams" 12.3-13.6 s; NBC peacock 16.6-18.9 s | C-SPAN bug (0-3.4 s), C-SPAN2 bug and court-card graphic (10.6-15.9 s) | "Tito Jackson" lower-third about 3.0-4.0 s |
| Captions aligned (10 fps band scan vs ASR) | PASS (one 0.5 s gap 11.8-12.3 = real pause) | WARN: caption band empty 12.0-12.5 and 16.6-17.1 while narration continues | PASS (gaps 4.0-4.5, 8.8-9.5 are real pauses) | WARN: empty 2.5-3.1 while narration continues |
| Yellow key words | PASS | PASS | PASS | PASS |
| Description: "Sources are credited in this description." | PASS | PASS | PASS | PASS |
| Ends "#Shorts #lakstruestory" | PASS | PASS | PASS | PASS |
No Hey Hey logo in any Short (confirmed; Shorts use none of those windows). Picture-match notes: A hook is the hearing room (acceptable), A 5-6 s Capitol exterior; D 0-1 s unrelated supermarket scene and 3-4 s Tito Jackson over "Viacom"; D 19-22 s the same doughnut clip over "it was an accident" (replace). Listen-check: "Damita Jo" (ASR heard "Demita Joe") and "Reliant" in the long.

## C. Music credit (Zabriskie, "There's a Special Place for Some People", album Thoughtless)
| Source | Licence shown |
|---|---|
| archive.org item Thoughtless-18644 (the item named in review/music_beds_v3/BEDS_V3.md) | no licenseurl field at all in its current metadata |
| archive.org sibling item ChrisZabriskieThoughtless | licenseurl creativecommons.org/licenses/by/3.0/ |
| chriszabriskie.com/thoughtless (artist page) | creativecommons.org/licenses/by/4.0/ (schema.org license of the album) |
Result: WARN. DESCRIPTION says CC BY 3.0 (matches BEDS_V3.md and the sibling archive item) but the archive item we used shows no licence and the artist's own page says 4.0; McAuliffe's description says 4.0. Recommendation: credit per the artist's page (CC BY 4.0, https://creativecommons.org/licenses/by/4.0/) in both packages, or keep 3.0 only if the owner accepts the sibling archive item as the source; either way one version across all descriptions. Shorts descriptions say only "CC BY" (fine).

## D. Factual claims vs sources (FACTS.md, SCRIPT, documents)
PASS (matches FACTS.md P/V items or primary documents): docket 11-1240 (Supreme Court denial 29 Jun 2012; fine gone) in DESCRIPTION; 1 Feb 2004 show, about 90 m viewers; 9/16 s per court record; 5 s audio delay, no video delay; 542,000 complaints; NAL 22 Sep 2004, $550,000 = 20 x $27,500; forfeiture order Mar 2006, Third Circuit appeal; PL 109-235 $325,000 signed 15 Jun 2006; 21 Jul 2008 ruling (fleeting images, policy change unexplained); 2009 Supreme Court remand, Feb 2010 argument, Nov 2011 2-1; House vote 391-22 on 11 Mar 2004 for a $500,000 cap, not law at that time; Grammys on five-minute delay, Timberlake attended and apologised, Jackson absent with the reported-either-way hedge; Viacom airplay hedged "reported"; Powell 2014 "really unfair" (ESPN/Yahoo); Timberlake 10% line (no year, correct); Timberlake apology Feb 2021 and the quoted text card; Damita Jo debuted at number two with the AP "sales slump" headline (visible on the clipping); "more than eight years" (Feb 2004 to Jun 2012). Dates in Shorts match the long. Docket 11-1240 does not appear on the Shorts (not needed).
Not verified in FACTS.md (carried from earlier notes; flag, soften or source before release): (1) "Both she and Timberlake called it a wardrobe malfunction" (B7, Short B 9-13 s): not in FACTS; Jackson's own video statement is not confirmed to use the phrase, Timberlake is the usual attribution. (2) "Timberlake said he had been under the impression that the reveal would show something else" (B8): no FACTS entry. (3) Born Gary 16 May 1966, youngest of ten, Good Times 1977, Different Strokes, Fame, DeBarge marriage at 18 and annulment, Control 1986, Rhythm Nation 1989 "often cited as the only album with seven top-five singles" (FACTS item 11 says "needs a source"; the hedge "often cited" helps), Velvet Rope tour 1998, janet. 1993, Velvet Rope 1997. (4) "Jackson and Timberlake both said it had not been planned" (C1). (5) NFL chose Jackson "months before" (softened from September 2003, fine). (6) "late March" for Damita Jo is consistent with FACTS (softened from exact date). (7) Short D says Viacom "owned" while the ASR of both the long and Short D heard "owns": listen-check the tense.
Picture/fact conflict (not a claim error but misleading): see A2 rows 4:32 and 4:36-4:44.

## E. Fix list before the owner sees it (in order)
1. Remove or replace every mark in A3 except (by owner waiver) the C-SPAN bug; re-run the frame scan. Same for Shorts A (C-SPAN, waiver), B (ET/abc 4.3-7.2, NYT lower-third 12.3-13.6, NBC 16.6-18.9), C (C-SPAN2), D (Tito lower-third).
2. Long 0:17.5-0:19.1 black: replace with footage. Short A 3.4-5.0 and Short C 1.2-2.4: same.
3. Cards to standard (chapters 5.0 s, refs 5.0 s, closing per template), then add about 3.5 s of real narrated content so the film stays >= 8:00 (do not pad).
4. Rebuild the ledger from the final render (sum must equal 482.7 s-ish) and compute a strict column; restate percentages.
5. Raise real moving toward 80% (swap 25 s of court caption cards and the bakery/unrelated shots for hearing or broadcast moving footage if any exists) or get the owner's waiver with the honest 75% number.
6. Thumbnail: remove "The".
7. Short C: cut graphics to <= 5% of content and keep any still <= 3 s (or drop C; its narration is the long's ending).
8. DESCRIPTION: fix halftime attribution, add the disclosure that hearing footage is from 26 Feb and documentary excerpts contain other broadcasters' clips, settle the Zabriskie licence version.
9. Decide on the ARTE/"Malfunction" share (28%); FACTS.md item 12 says it is not used.
10. Soften or source the unverified narration items in section D; replace the doughnut clip (long 7:43.5, Short D 19-22 s); swap the Clear Channel headline.
11. Owner listening pass: "Damita Jo", "Reliant", Viacom "owned".
