# QA: Naomi Campbell : The Blood Diamond (long v1 + Shorts A-D v1), 1 Jan 2027

Reviewer: producer QA agent. Nothing modified, nothing uploaded. Method: 1 frame per 4 s contact sheets of the whole long (120 frames), full-size frames of every card, 2 s sheets of each Short, ebur128 on every file, faster-whisper tiny on the long's hook, closing and clip regions and on all four Shorts, the V10 ASR transcript in work/, the ledger recomputed, and Wikipedia and Biography.com fetched for spot checks (AP, Al Jazeera, Daily Maverick, Washington Times did not return text from this box, so trial-testimony details are checked against the script's own cited sources only where stated below).

## VERDICT: FIX BEFORE OWNER REVIEW (not ready to send). Technical spec passes. Two content defects and two Shorts-rule failures need a recut.

Blocking fixes:
1. A Sierra Leone government diamond-office official (man in beige shirt at a desk, V10) is shown as the picture for "She said she gave the stones to Jeremy Ratcliffe" (long 4:03-4:09) and in Short B (0:06-0:08 and 0:12-0:14, the second over the words "Jeremy Ratcliffe"). A real, unrelated person is visually cast as the Mandela Fund head. Replace.
2. The name is spelled "Ratcliffe" in narration, captions and script. Wikipedia (Naomi Campbell, fetched today) spells it "Ractliffe" (Jeremy Ractliffe). Verify against the Daily Maverick and Sowetan pages and correct the script, re-voice D5, D6, C5 and Short B.
3. Shorts C and D contain no Naomi at all (C is war, D is Taylor's verdict) and B frame 0 is a meeting room. Rule: hook frame 0 with Naomi. Only A passes. Recut C, D (and B frame 0) with Naomi from the INA interview.
4. Captions have no yellow key words in any Short (zero yellow pixels in caption band; FDR Shorts v3 and Jack Ma Shorts v5 carry yellow key words).

## A. LONG: technical

| Item | Result | Detail |
|---|---|---|
| Length 8:00-9:00 | PASS | 481.97 s = 8:02 |
| Format | PASS | 1920x1080, 30 fps, H.264 1.45 Mb/s, AAC 48 kHz. Bitrate is low for 1080p but the source is 480p-class |
| Loudness -16 +/-0.5 | PASS | -16.2 LUFS integrated, LRA 3.9 |
| True peak <= -1.5 | PASS | Final file -4.2 dBFS (NOTES quote -1.8 for the mix wav; the delivered file is -4.2, so NOTES is stale but harmless) |
| Warning card | PASS | 0:00-0:05, card with title, dateline, warning text. Card wording matches description |
| 4 chapter cards 5.0 s | PASS | 0:30.6, 1:09.2, 3:28.0, 4:31.7, each 5.0 s per ledger; frames confirmed |
| Refs card 5.0 s, single centred column, no grey note | PASS (layout) | 7:57-8:02, 20 lines, centred. Weakness: last line baseline at y~1040 of 1080 (about 3.7 percent bottom margin), tight against the edge; the Clinton template left about 15 percent. Consider dropping to 2 columns of text is NOT allowed, so shorten 3 Wikipedia lines into one line or reduce line pitch |
| Closing card standard | PASS with note | 7:52-7:57 (5.0 s), two-line voiced closing text plus logo, voiced line present ("A pouch of pebbles. A court weighing a war."). Order is closing then refs, same as the Clinton long precedent; SOP section 3 lists refs then closing. Owner to confirm order (no change made) |
| Hook | PASS | 0:05-0:30, Naomi on frame 5 s |
| Chapter timestamps in description | PASS | 0:31, 1:09, 3:28, 4:32, 7:52 match the cards (7:52 label says "Closing and references", accurate) |

## B. Ledger versus file

Recomputed from SHOT_LEDGER.txt (duration x fraction, clips at full length):

| Class | Ledger | Recomputed | Result |
|---|---|---|---|
| Strict moving (INA 72.2, Cry Freetown 51.4, Journeyman 46.4 + 20.1 clip, Taylor 10.9) | 201 s | 201.0 s (41.7%) | PASS |
| Related moving (V10 120.7 + 79.8 clips, child-soldier doc 2.5, padding 4) | 207 s | 203.0 + 4 = 207 s (42.9%) | PASS |
| Moving total | 404 s, 83.8% | 404 s, 83.8% | PASS (SOP ~80%) |
| Photo stills | 15 s (3.1%) | 15.1 s (two uses of one owner-supplied photo) | PASS (<=15%) |
| Document stills | 0 | 0 | PASS |
| Graphics | 24 s (5.0%) | 24.1 s = 5.00% | PASS but exactly at the 5% ceiling; no headroom. All are dateline/verdict cards (timeline use), allowed |
| Cards | 35 s | 5 open + 20 chapter + 5 closing + 5 refs = 35 | PASS |
| Sum | 482 | 201+207+15+24+35 = 482 | PASS |

The moving total counts 4 original-audio clips (Kimberley, RUF, local leader, Moh) and one Journeyman clip. These are documentary narration and interview audio playing over documentary pictures. OK by SOP section 2.

"Strict" overstates two things: the INA interview shots at 4:16 and 5:16 are the TV host (Ardisson), not Naomi, and Taylor footage is only 10.9 s. Strict is best read as "same subject or event"; it is not narration-exact.

## C. Picture-to-narration match, and the "related" V10 footage

V10 (archive.org videoplayback10, a documentary on Sierra Leone blood diamonds, ASR transcript checked): it is entirely Sierra Leone. Kono/Koidu mining, Freetown, Mohammed's family, and then the Kimberley Process section (Government Gold and Diamond Office in Freetown, EU and Kimberley delegates in meeting rooms, Freetown airport security). It does NOT contain Angola, DRC or other regions' pictures. Nothing contradicts the narration factually. But it is 2003-2005 post-war footage used over 1991-1999 war events and over 2010-2012 court events, so it is illustration only. The description's "ABOUT THE PICTURES" says "general diamond-mining, jewellery and UN peacekeeping scenes"; it does not disclose Kimberley Process meetings, a named government office, an airport, or identifiable delegates. Add that.

Mismatches with a real-person or implication risk (timestamps are long-video time):

| Time | Narration | Picture | Severity |
|---|---|---|---|
| 3:51-3:59 (C3) | two men came to her door with a pouch of stones | Kimberley meeting room (EU delegates at name-plates) then beige-shirt official at a desk | Medium: reads as the men or the setting; identifiable people |
| 4:03-4:09 (C5) | gave the stones to Jeremy Ratcliffe, head of the Children's Fund | beige-shirt Sierra Leone official at desk (V10 250 s, his office) | HIGH: visually cast as Ratcliffe |
| 4:00 (C4) | she did not know they were diamonds | close-up diamond ring on a hand | Low, but shows a finished diamond for "pouch of dirty stones" |
| 5:12 (D3b) | Campbell, White, Farrow gave evidence | same official at desk again | Medium: third use of the same man |
| 4:12-4:22 | testimony | TV host Ardisson, then Naomi laughing | Tonal: Naomi smiling and laughing under the testimony and war-crimes lines throughout (also 0:08-0:12 hook) |
| 0:16-0:28 (H2-H4) | "small, dirty-looking stones ... whether they were diamonds" | magnified gem, green rough stones on white, UN Koidu sign | Medium: pictures identify the stones as diamonds, which the court did not establish (see F) |
| 4:24 (C7) | Mia Farrow testified ... | UN "Welcome to Koidu" sign, the same sign as at 0:28 | Low: reused, implies Koidu link |
| 4:46-4:52 (D1) | Taylor stepped down Aug 2003, flew to Nigeria, dateline card 11 Aug 2003 | Freetown crowd from Cry Freetown, January 1999, same footage as 2:16 (B6, Operation No Living Thing) | Medium: wrong event, wrong year, wrong city; reused |
| 5:32-5:40 (D5) | Ratcliffe gave stones to South African police | Sierra Leone Kimberley certificate, Sierra Leone boat flag, Freetown slum | Medium: Sierra Leone pictures for a South African event |
| 5:48 (D7) | Taylor convicted | jeweller/grader with loupe, then Freetown man with city skyline | Low |
| 6:08-6:12 (D9) | Global Witness briefing | Kimberley meeting, identifiable woman with name-plate (Fink-Hooijer, European Community) | Low-medium: named official on screen for an unrelated sentence |
| 6:16-6:24 (D10) | Taylor sentenced to fifty years | man counting out a yellow envelope, "SECURITY final check" sign | Medium: implies bribery or smuggling while the sentence is stated; swap |
| 6:25-6:33 (D10b) | moved to British custody, Frankland | foggy Freetown harbour, Sierra Leone certificate | Low, wrong country |
| 7:04-7:22 | Moh clip | see clip note | see below |

Footage of Taylor (strict, Hague) at 3:12-3:18 and 4:52 is correct.

Clip audio: McKinley (2:51-3:12) says "a little handful of diamonds ... enriches their lives ... extraordinary, pervasive corruption": neutral to the story, and it is the general Sierra Leone context. Moh clip (7:36-7:58... actually clip 455.7-472 s = 7:36-7:52) is the documentary's Mohammed describing no schools in the camps: fine. The RUF, Kimberley and local-leader clips are the documentary's own narration; their wording was read against the V10 ASR transcript and is accurate to it. Note the documentary makes its own claim ("rebels earned as much as 400 million dollars") used in Short C; it is a documentary claim, not the court's.

## D. Burned-in third-party marks

| Item | Result | Detail |
|---|---|---|
| INA bug (ina.fr) | PASS | Cropped; none visible on any INA frame |
| Journeyman logo | PASS | Cropped; a Journeyman name caption and a lower-third remain |
| Journeyman lower third "Graham McKinley / Former British Defence Attache" | FAIL (minor) | Burned in 2:51-3:01 (frames 2:52, 2:56, 3:00 fading). It is a speaker caption, not a brand mark, but SOP says no burned-in third-party marks; crop (it sits in the bottom-left, a small extra crop) or cover, and consider naming him in the description. |
| Cry Freetown subtitles | PASS | Cropped, none seen |
| Global Report (Taylor) marks | PASS | None seen at 3:12 and 4:52 |
| V10 logos/captions | PASS | None seen. Pillar-blur frame shows thin black vertical stripes at the inner edges of the 4:3 picture (0:16, 1:44-2:08, 4:24, 5:38, 6:36 and many more): a cosmetic edge defect, not a mark |
| Shirt logo (McKinley polo) | Note | Partly readable brand logo on his shirt, not worth acting on |

## E. Description and package

| Item | Result | Detail |
|---|---|---|
| Length <= 5000 chars | PASS | 2,562 bytes |
| Order: warning, summary, chapters, sources, credits, hashtags | PASS | An "ABOUT THE PICTURES" block sits between sources and credits; acceptable |
| 20 distinct sources and credits | PASS | 18 lines, with the last line naming 3 Wikipedia articles = 20 sources. Card lists the same 20 |
| Title | PASS | "Naomi Campbell : The Blood Diamond" in TITLE.txt, thumbnail, Shorts |
| Hashtags | PASS | 6 (#lakstruestory first) |
| Music credit | PASS | Zabriskie, "There's a Special Place for Some People", album Thoughtless, CC BY 4.0. Matches the artist's own page (chriszabriskie.com) per the Janet QA; note the archive.org sibling item ChrisZabriskieThoughtless says CC BY 3.0 and Thoughtless-18644 has no licence field. Other recent descriptions use 3.0 (Ellen, Sharapova). Keep 4.0, but record which page is authoritative. |
| Narration credit | PASS | Fraser voice (AI voice clone) |
| Photo credit | PASS | "supplied by the channel owner" |
| Claim-risk items flagged per item | FAIL | Only a generic "Rights note". SOP section 2 requires the claim risk flagged per item in the rights log. NOTES.txt says nothing about INA (French TV, commercial), Journeyman (commercial), Cry Freetown and V10 ("owner not identified"). V10 with unknown owner is the largest risk: 200 s of the film and 4 audio clips. Add a rights log. |
| Thumbnail | PASS with note | 1920x1080, Naomi photograph, "The Blood Diamond". A smiling portrait under "Blood Diamond" is a juxtaposition; it is consistent with the title |
| Summary sentence 1 | FAIL (wording) | "In September 1997 a supermodel was handed a pouch of small, dirty stones at a dinner in Pretoria." States as fact, and she testified it happened at her guest villa after the dinner. Rewrite: "Naomi Campbell testified that after a charity dinner in Pretoria in September 1997 two men gave her a pouch of small, dirty-looking stones." |

## F. Script versus sources (claims)

Verified today (Wikipedia, Biography.com) or consistent with the documents on record: birth 22 May 1970 London; started at 15; first Black woman on the cover of French Vogue and first Black model on the Time cover (Biography.com, "became the first Black woman to appear on the cover of French Vogue and the first Black model on the cover of Time"); Campbell testified in August 2010 that unknown men gave her stones she assumed were sent by Taylor, and she gave them to Ractliffe/Ractliffe handed them to police in August 2010 (Wikipedia). RUF uprising 23 Mar 1991, Lome accord 1999 with Sankoh as VP over mines, 500 peacekeepers captured May 2000, Operation No Living Thing and HRW 7,000, war declared over January 2002, Taylor resigned 11 Aug 2003, arrested Mar 2006, trial opened June 2007, verdict 26 Apr 2012 on all 11 counts, 50 years on 30 May 2012, appeal 26 Sep 2013, moved to UK Oct 2013 and held at Frankland: all agree with my knowledge of the public record and with the cited SCSL, HRW and Irish Times material. "Small, dirty-looking stones" is Campbell's widely reported phrase.

Not verifiable from this box (AP, Al Jazeera, Daily Maverick, Washington Times did not load), so the owner should not treat these as QA-confirmed:
- C6: White testified that Campbell "expected diamonds" and that two men brought stones "to their hotel room". C3 says "guest villa". Check the wording against Al Jazeera 6 Aug 2010 and the AP piece; the setting may differ between witnesses, and the script should say "a different account of where" if so.
- C7: Farrow: "a very large diamond", at breakfast. Check quote.
- D6: Ratcliffe charged and found not guilty in June 2011 (Daily Maverick 16 Jun 2011). Verify date and charge wording.
- D4: "feared for her family's safety": check wording attributed to Campbell.
- D9: "A briefing by Global Witness ... does not list the stones given to Campbell." This is an absence claim about a document, framed neutrally but it invites the reader to infer; it is not a finding of the court. Either cite what the court said about Campbell's evidence (check the SCSL judgement on whether it made any finding) or cut it. It is the sentence most likely to be read as a statement about Campbell.
- D8: the OSJI sentence "arms given in exchange for diamonds" is attributed correctly.

Defamation and claim-risk notes on Naomi:
- The story never says she knowingly took a blood diamond and states she was not accused (H2, C8). Good.
- Risk sits in the packaging: the title "The Blood Diamond" (singular, owner-approved) plus the thumbnail portrait, the visual use of diamonds for the stones (H2-H4 over gems, C4 over a ring), and the laughing interview shots under war-crimes lines. The stones were never authenticated as diamonds in a finding (Ratcliffe handed them to police to be authenticated). Suggest replacing the diamond-ring and green-gem shots with neutral or documentary shots, and keeping the "said to have been" / "testified" attribution wording on screen as it is in the script.
- The INA interview is a 1990s chat show in French shown under a 2010 war-crimes story: not defamatory, but the host is visible and the French audio is muted.

## G. Shorts (A-D)

| Item | A | B | C | D |
|---|---|---|---|---|
| Length <= 30 s | PASS 22.4 | PASS 22.0 | PASS 24.8 | PASS 23.8 |
| 1080x1920, 30 fps | PASS | PASS | PASS | PASS |
| LUFS -16 | PASS -16.2 | PASS -16.2 | PASS -16.3 | PASS -16.1 |
| TP <= -2.0 | PASS -4.8 | PASS -4.6 | PASS -4.6 | PASS -4.7 |
| Frame 0 hook with Naomi (not the host) | PASS (Naomi, "In August two...") | FAIL: frame 0 is a meeting room, Naomi first at 0:08 | FAIL: frame 0 is a man in a doorway; no Naomi anywhere | FAIL: frame 0 is a "26 April 2012" dateline card; no Naomi anywhere |
| No opening card | PASS | PASS | PASS | FAIL-ish: frame 0-2 s is a graphic card (verdict date); not an opening title card, but it is a card, not footage |
| 3.4 s voiced closing card | PASS 18.93-22.37 (3.43 s), voiced | PASS 18.57-21.97 (3.40 s), voiced | PASS 21.37-24.77 (3.40 s), voiced | PASS 20.4-23.8 (3.40 s), voiced |
| Closing card content | PASS title, logo, "Watch the full video at our channel" | same | same | same |
| Footer "A TRUE STORY" + title | PASS | PASS | PASS | PASS |
| Captions aligned | PASS (spot-checked at 2 s steps against ASR) | PASS. Note the caption "No one in" appears at 16.0-17.0 s | PASS | PASS |
| Yellow key words | FAIL | FAIL | FAIL | FAIL |
| Stills <= 3 s | PASS (none) | PASS | PASS | PASS |
| Third-party marks | PASS | PASS | PASS | PASS |
| Picture matches words | PASS (A is the strongest; 0:10-0:18 gems and a ring display for "diamonds", see long note) | FAIL: official at desk over "Jeremy Ratcliffe" 0:12-0:14, uniformed customs-office women over "Mandela Children's Fund" 0:14-0:16 | Mostly PASS. Man at 0:00 is an unnamed interviewee from V10; captions say "children taken from families". Interviewee at 0:02-0:06 (yellow shirt) and an officer at 0:08-0:10 speak over narration, fine | FAIL (implication): a Sierra Leonean man in a yellow shirt is shown 0:06-0:10 while narration says Taylor was convicted as "aider and abettor of crimes against humanity"; he is not Taylor. Jeweller with loupe at 0:04. Appeals-chamber line shown over a Kimberley meeting, sentence shown over an envelope-counting shot |
| Naomi in a Naomi-titled Short | PASS | PASS | FAIL (none) | FAIL (none) |

Short descriptions: all four have title first, "Full story on the channel", credits, "Sources are credited in this description." and end "#Shorts #lakstruestory": PASS. Title identical to long: PASS. Music credit CC BY 4.0 without a link: PASS per Shorts precedent. Short C's statement "earned hundreds of millions of dollars" is the V10 documentary's claim (400 million): attribute or soften. The description lists only a subset of the 20 long sources; acceptable for Shorts (the line says sources are credited in this description, which is true for those listed).

Other Shorts notes: Short C voices "Children were taken from their families and made to fight", ASR mis-heard as "made defy", the clip is intelligible; the documentary clip audio (RUF) stays intelligible under music. Short D is almost entirely about Taylor and the court; it does not mention Campbell at all, which undercuts the title and the channel's Naomi hook.

## H. Fix list (ordered)

1. Long 4:03-4:09, 3:51-3:59, 5:12: remove the beige-shirt official from C3/C5/D3b. Use INA Naomi (she is the subject of C3-C5) or court footage.
2. Correct "Ratcliffe" to the verified spelling across script, voice, captions, Short B.
3. Long 4:46-4:52 (D1) replace the 1999 Freetown crowd, use Taylor Hague footage or the Global Report clip, and avoid reusing 2:16 footage.
4. Long 6:16-6:24 (D10) replace the envelope and "SECURITY" shots; 6:08 (D9) drop the named official or swap.
5. Long 2:51-3:01: cover or crop the Journeyman lower third.
6. Description: rewrite sentence 1; add Kimberley meetings, a Freetown government office, an airport and 2003-2005 footage to ABOUT THE PICTURES; add a per-item rights log (INA, Journeyman, Cry Freetown, V10 owner unidentified, Global Report).
7. Refs card: increase bottom margin (currently about 3.7 percent).
8. Shorts: B, C, D recut with Naomi on frame 0 and Naomi in the body; D must not show a non-Taylor man under "aider and abettor"; add yellow key words to all four.
9. Script D9: reword or cut; C6 and C7, D4 and D6 verified against the cited pages.
10. Confirm the 5% graphics ceiling has no headroom (24.1 s): any added graphic needs another to be removed.
