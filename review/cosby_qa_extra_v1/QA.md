# QA: Cosby extra Shorts v1 (new Short B and new Short D), 31 Dec 2026
Read-only review of review/cosby_shorts_extra_v1/. Nothing modified, uploaded or posted.

## Verdicts
- Short B (29.70 s): PASS (two minor notes).
- Short D (26.17 s): PASS, with one visual-match note for the owner (optional swap).

## Measured
| Check | B | D |
|---|---|---|
| Size, fps, codec | 1080x1920, 30 fps, h264/aac | same |
| Duration | 29.70 s (0.30 s margin; video and audio both 29.70) | 26.17 s (audio 26.15) |
| Loudness (ebur128) | -16.1 LUFS | -16.0 LUFS |
| True peak | -5.3 dBTP | -5.1 dBTP |
| Opening card | none, hook text and voice on frame 0 | same |
| Black frames | none apart from the closing card | same |
| Closing card | one combined card, 3.4 s, title + LTS icon + "Watch the full video at our channel", voiced | same |
| Footer | "A TRUE STORY" + exact title on every body frame | same |

Closing card layout matches SHORTS_CLOSING_CARD_TEMPLATE_OWNER_2026-12-30.png (title, gold rule, icon, caption, nothing else). The template file is a screenshot of a player, so the comparison is by layout, not pixels.

## Captions vs speech (faster-whisper small.en word times against sampled frames, 1 fps contact sheets)
B: aligned. "In October 2014, the comedian Hannibal Buress" shows 0-4 s, "called Cosby a rapist during a stand-up show in Philadelphia" 4-7 s, "A video of it spread online" 8-10 s, "Dozens of women came forward" 11 s, "Cosby has always denied" 14.7 s, "Within weeks ... NBC ... Netflix ... TV Land" 17.5-26 s. Blank caption gaps fall in real pauses. Keyword highlights land on the right words.
D: aligned. "To millions of Americans" 0 s, "trusted father figure" 2 s, "In 1987 the show spun off" 3.7-5 s, "A Different World" 7 s, Fatherhood 11-13 s, lectured 14.5 s, Spelman 17.6-22 s.
Minor (B): ASR puts the first word of the closing line ("Watch") at about 26.0 s, while the card starts at 26.3 s. It is probably ASR timing jitter, but the owner may want to listen to the join once (the line should start with the card, not before it).
Minor (B): a 1.3 s pause after "In October 2014" (0.9-2.2 s) makes the hook slightly slow. It is acceptable.

## Standard checks
- Title: "Bill Cosby : America's Dad On Trial" in TITLE.txt, footer and card. Same as the long. PASS.
- Real moving footage only. No data graphics, tables or print page. Source labels are small and our own. No third-party burned-in logos or watermarks seen in the sampled frames. PASS.
- Audio: Fraser narration plus Stay the Course (CC BY 4.0, credited with link). No third-party real-sound clips, so Content-ID risk is low. Archive footage is credited as labelled. PASS.
- Angles: B = the 2014 Buress stand-up and the brand collapse. D = the father-figure image before the allegations. Existing A = Troiani hook and verdict. Existing B = Wyatt hook and reversal. All four are different. PASS.
- Facts (checked against known record, and the notes say they were cut from the long, whose script I did not re-read line by line): Buress, Philadelphia, Oct 2014 correct. NBC planned comedy, Netflix special postponed, TV Land reruns pulled (Nov 2014) correct. "Cosby has always denied" is attributed. A Different World 1987, Fatherhood 1986, $20M to Spelman in 1988 (with Camille) correct. The B caption "within weeks of the video" is fine. PASS.
- Descriptions: summary, then CTA line, then credits, then hashtags last, ending in #Shorts. #lakstruestory is present. B has 6 and D has 5 hashtags (<=10). PASS. The B and D files carry no chapters or warning block, which is fine for Shorts.

## Notes and optional fixes
1. D visual match: "the show spun off a second series, A Different World, set at a historically black college" is shown over The Cosby Show opening titles (credits for Malcolm-Jamal Warner, children playing ball). No A Different World footage is used. It is honestly labelled, but a strict visual-match reading says the picture is about the parent show. Options: accept it (the line is about the spin-off from the show), or swap to different footage if any is available. This is not a blocker.
2. B visual match: "called Cosby a rapist" and "a video spread online" run over a 1983 concert (Cosby head down on a stool) and a 1990s Cosby interview. Nothing from 2014 exists in the cleared material. It is labelled on screen, so it is not a false claim. A reviewer may find it loose. Accept.
3. Slots: NOTES say B at 08:00 JKT and D at 01:00 JKT next day, both YouTube only. The 4 Nov lock says A 08:00 and B 23:00, so these times need the owner's explicit yes (nothing is scheduled; the 31 Dec four-Shorts standard governs and I did not re-read it).
4. B runs 29.70 s with 0.30 s margin under 30.0 s. It is within the limit; do not add anything to B.
5. Cosby is named with allegations, so keep "has always denied" in both the caption and the description. It is there in B. D does not mention the allegations beyond the closing teaser in its description, which is fine.

No fixes are required before the owner review.
