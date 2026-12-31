# QA: Clinton and Jack Ma extra Shorts v1 (B 08:00, D 01:00 next day), 31 Dec 2026

Read-only review. Files: review/clinton_shorts_extra_v1/, review/jackma_shorts_extra_v1/.

## Verdicts
| Short | Verdict |
|---|---|
| Clinton B (Tripp tapes, Starr, Whitewater) | FIX FIRST |
| Clinton D (Senate trial and vote) | FIX FIRST |
| Jack Ma B (30 rejections to Alipay) | FIX FIRST (small) |
| Jack Ma D (NYSE 2014, Davos 2017) | PASS (two optional polish notes) |

## Technical checks, all four
- 1080x1920, 30 fps, no opening card, hook on frame 0, one 3.4 s closing card (title, LTS icon, "Watch the full video at our channel"; layout matches the 30 Dec template).
- Durations: Clinton B 26.98 s, Clinton D 27.73 s, Jack Ma B 29.50 s, Jack Ma D 25.30 s. All <= 30.0 s.
- Loudness: -16.0 / -16.1 / -16.0 / -16.1 LUFS; true/sample peak -5.3 / -5.1 / -5.5 / -5.4 dBFS. All pass.
- Spoken closing line (ASR): Clinton B 24.1 s, Clinton D 24.7 s, Jack Ma D 22.4 s, all inside their cards. Jack Ma B ASR puts "Watch" at 25.9 s while the card starts at 26.1 s; word times are imprecise there and the line likely starts at the card edge. Listen once to confirm it is not clipped or early.
- Burnt captions (OCR every 0.5 s against faster-whisper word times): all four aligned within about 0.3 s, no missing phrases, no gaps while speech runs. Jack Ma B caption shows from 0 s while speech begins at 0.8 s (acceptable as hook text).
- Footer "A TRUE STORY" plus title present on every body frame. Titles identical to the longs ("Bill Clinton : The Lewinsky Scandal", "Jack Ma : The Vanishing Billionaire").
- Descriptions: hashtags 7 each, #lakstruestory included, ends #Shorts, "Full video at our channel" line plus credits and music attribution present. No third-party real-sound in any of the four (narration plus bed only), Content-ID risk low. Music credit correct per story (Convergence, Dark Fog).
- Facts vs long: all consistent and correct against the public record (Tripp tapes to Starr Jan 1998, Reno approval, Whitewater since 1994; Senate vote 12 Feb 1999, 45-55 and 50-50, 67 needed, 13 managers, Rehnquist; Ma 30 jobs, Alibaba 1999, Taobao 2003, Alipay 2004, NYSE 19 Sep 2014, Davos).
- Angles: new B and D differ from each other and from the existing A/B (existing Clinton v3 A/B and Jack Ma v9 A/B cover the denial, the Bund speech and disappearance). No overlap found.

## CLINTON

### Third-party burned-in marks (blocking)
Measured on 2 fps frame OCR plus full-resolution frames.
- B, 0.0 to about 9 s: ABC News "abc" bug in the lower-left of the 20/20 footage (about 60 px wide, semi-transparent, small but legible at full-res); also the Lewinsky shot at 5 s has a ghosted double-exposure dissolve.
- B, about 9 to 14 s (Starr clip) and again at about 14 to 15 s (Hillary Clinton close-up, "Archive footage, via NOS" label): "NOS.nl" logo top-left of the picture, about 90 x 25 px, x 70-160, y 790-815 of 1920. Clear and clean white on dark; clearly readable. About 5 s of the 27 s.
- D: "C-SPAN2 LIVE" bug (lower-right, first about 4 s), and from about 10 s to 20 s the whole CNN broadcast graphic ("SENATE VOTE", "CLINTON ACQUITTED", CNN LIVE logo and tally box). The CNN item is a third-party graphic baked into the clip, so it is both a logo and a data graphic.
- The long has the same NOS.nl mark (checked at 99 s of clinton_long_v3: same top-left position, same size relative to frame; about 70% as visible because the long is 16:9 full frame, whereas the Short blows the clip up to full width so it is similarly large). So this is inherited and not new, but the owner standard says no third-party burned-in logos on Shorts.
- Fix feasibility. NOS.nl: feasible without damaging the picture. The mark sits in the top-left corner of a dark, low-detail area (revolving door and a clock). Options in order of preference: (1) scale the clip about 1.2x and crop the left 170 px and top 70 px (loses only door background; Starr and Hillary faces are centre/right; keep the source label); (2) ffmpeg delogo on a box 100x35 at the corner; (3) cover patch with a feathered blur. Re-run on the Hillary close-up too (face is right of centre, crop 1 is safe). ABC bug: same approach, crop 70 px from the bottom-left or delogo; the bug sits over street background. CNN graphic and C-SPAN bug: do not try to remove (large, central); instead replace these ranges with the clean Senate footage or other clips without graphics (the clean C-SPAN trial footage and the Senate roll call image already in the long), and let the narration carry the vote numbers.

### Data graphics and still pictures
- D uses the U.S. Constitution page (about 3 s) and the Senate roll-call vote pages (about 5 s) as full-width stills. Both are static document images, not moving footage, and the roll-call page is a data graphic. Owner standard: real moving footage only and no unnecessary graphics. Replace with moving Senate floor/trial footage; the numbers are already carried by captions and voice.
- The long's picture for the Constitution line is a still too, but Shorts are held to the stricter standard.

### Visual match
- D frame 0 (and about 0 to 2.8 s) shows the House impeachment debate of 19 Dec 1998 (labelled "WTVR CBS 6 (Richmond), December 19, 1998") under the caption "The trial began in the Senate". Judgement: mismatch. The label is honest, but a viewer sees a House floor speaker with a 1998 date while the voice says Senate trial 1999, and the frame is also visibly glitched/ghosted (compression block artefacts, overlaid tiles), which is a weak, off-putting hook. FIX: start D on the C-SPAN2 Senate trial footage (already used at about 3 s) and drop the 19 Dec clip or move it out of the hook.
- B is good: Lewinsky and Tripp footage under the Tripp lines, Starr under "Kenneth Starr". Weak spot: the generic Capitol dome under "Whitewater" and "Attorney General approved" (about 17.5 to 24 s); acceptable as the only available picture, but a better source is preferable. Also the 5 s Lewinsky shot is a double dissolve (cut a few frames later to avoid the ghost).

### Clinton B fixes
1. Remove/hide the ABC bug (0-9 s) and NOS.nl mark (9-15 s) by crop/zoom or delogo as above. Re-measure with OCR to confirm no "abc"/"NOS" text remains.
2. Skip the double-exposure frames at about 5 s.
3. Add the viewer-discretion line used on the existing Clinton Shorts and long ("This film discusses a sexual relationship and the investigation that exposed it. No explicit imagery. Viewer discretion is advised.") to the B description (and D). New descriptions omit it; the existing ones have it.

### Clinton D fixes
1. New frame 0: clean Senate trial footage, not the glitched 19 Dec House clip.
2. Remove CNN LIVE graphic and C-SPAN2 LIVE bug ranges (see above), replace with clean moving Senate footage.
3. Replace the Constitution and roll-call stills with moving footage.
4. Add the viewer-discretion line to the description (see above).

## JACK MA

### Logos and captions
No third-party burned-in logos, captions or watermarks found (OCR 2 fps over both Shorts). Notes: the Davos opening frame shows "Annual Meeting 2018 Davos-Klosters" on the stage backdrop and WEF logos behind Ma (part of the scene, not an overlay). D shows a small scene-text caption "Beijing, China" at about 15.5 to 17 s on the Canadian PM clip (agency caption residue, small); acceptable but could be cropped with the picture.

### Jack Ma B (FIX FIRST, small)
1. Real moving footage only: the Alibaba 1999 group photo is a still held for about 7 s (about 6.3 to 13.3 s, three captions long), only slowly pushed in. Replace part of it with moving footage (Ma interviews on the early years, or Hangzhou campus clips) and keep the photo to 2 to 3 s at most.
2. Weak hook: frame 0 is a dark wide Davos hall shot where Ma is tiny. Start on the tight Ma close-up now at about 2 s, which is the strongest picture.
3. Visual match: "In 2003 it launched Taobao" is under a Davos portrait of Ma with no Taobao imagery, and the Alipay sign shows at about 15 s while the voice says "Alibaba grew quickly" (before "Alipay"). Reorder so the Alipay sign appears with "Alipay", and use any Taobao/Alibaba site or parcel footage for the Taobao line.
4. Check the spoken closing line is not clipped (see technical checks).

### Jack Ma D (PASS)
NYSE facade, BABA ticker screen (on-screen market data, but it is the footage itself and fits "largest public share offering ever"), Ma with executives, Netanyahu 2017, the Canadian PM and Ma at Davos all match their lines and are real moving footage. Optional: the BABA ticker shot is a data screen for about 4 s; keep it since it is the listing-day picture. Optional: "heads of government" at about 13.5 to 15 s shows Netanyahu (GPO, Israel) rather than Davos, which matches the long's ledger.

## Summary of exact fixes
- Clinton B: delogo/crop ABC and NOS.nl; skip ghost frames; add discretion line.
- Clinton D: new clean Senate frame 0; remove CNN/C-SPAN graphics ranges; replace still documents with moving footage; add discretion line.
- Jack Ma B: shorten held photo and use moving footage; stronger frame 0; reorder Taobao/Alipay pictures; confirm closing line timing.
- Jack Ma D: none required.

---

# Round 2 (re-check of commits e57bfdf Clinton B/D and 14f880e Jack Ma B), 31 Dec 2026

Read-only. Method: contact sheets at 1 fps for all three revised Shorts, full-resolution crops of the picture area (Clinton B at 1/6/12/16/21 s, Clinton D at 0/4/8/13 s), Tesseract OCR of the picture area every 0.5 s (search for abc, NOS.nl, LIVE, CNN/C-SPAN graphics, .com), faster-whisper ASR against the burnt captions, ffmpeg ebur128 for loudness and peak.

## Verdicts
| Short | Verdict |
|---|---|
| Clinton B (Tripp tapes, Starr, Whitewater) | PASS |
| Clinton D (Senate trial and vote) | PASS (one optional polish note) |
| Jack Ma B (30 rejections to Alipay) | PASS |
| Jack Ma D (NYSE 2014, Davos 2017) | PASS, unchanged (md5 6fc77528... identical to the QA round 1 file d4cee61) |

## Round 1 fixes, verified
- Clinton B: no "abc" bug, no NOS.nl logo anywhere (OCR zero hits, full-res frames at 1/6/12/16/21 s clean). Double-exposure at the old 5 s spot is gone (frozen clean frame). Viewer-discretion line now in the description. Remaining: one ordinary cross-dissolve from the Lewinsky headshot to the street shot at about 1 s (source edit, 0.3 s, not a defect).
- Clinton D: frame 0 is the C-SPAN2 Senate trial (speaker at a lectern with an exhibit board), matching "The trial began in the Senate". No C-SPAN2 LIVE bug, no CNN "SENATE VOTE" graphic or CNN LIVE logo (OCR hits on VOTE/ACQUITTED at 18 to 24 s are only our own captions). Constitution and roll-call stills gone; picture is all moving footage (chamber, vote handshake with Rehnquist, Lott, Rehnquist presiding). Viewer-discretion line now in the description.
- Jack Ma B: opens on the tight Ma close-up. The 1999 group photo is held 3.0 s (about 5.2 to 8.2 s; judged acceptable under the 2 to 3 s allowance, with a gentle push). Then Alibaba building, Alibaba sign, Ma at Davos. Taobao line: building then a phone app shot (about 16 to 18 s); Alipay line: Alipay sign (about 21 to 23 s) exactly with "launched Alipay". Order now matches narration. Voice says "Alibaba grew quickly" over Ma at Davos, fine.
- Spoken closing line: Clinton B 24.0 s, Clinton D 24.0 s, Jack Ma B 26.4 s (card starts at 26.1 s), all inside their closing cards and not clipped.

## Technical, all four
- 1080x1920, 30 fps. Durations: Clinton B 26.98 s, Clinton D 27.73 s, Jack Ma B 29.50 s, Jack Ma D 25.30 s (all <= 30.0).
- Loudness -16.0 / -16.1 / -16.0 / -16.1 LUFS (limit -16 +/- 0.5). Peak -5.3 / -5.1 / -5.5 / -5.4 dBFS (limit -2.0). Pass.
- Closing card intact on all (title, LTS icon, caption "Watch the full video at our channel", nothing else).
- Captions vs ASR after the recut: aligned within about 0.3 s on all three, no gaps or missing phrases. (Jack Ma B ASR splits "from his / apartment" across a pause; caption follows the speech.)
- Descriptions: Clinton B and D include the viewer-discretion line, #lakstruestory present, end with #Shorts. Jack Ma B and D end #lakstruestory-containing tag lists with #Shorts. Footage credit lines present.
- Frame 0 matches narration: Clinton B (Lewinsky headshot under "At the Pentagon, she confided"), Clinton D (Senate trial), Jack Ma B (Ma speaking about his 30 rejected jobs).

## Judgement on the builder's known issues
- Zoom softening (1.2 to 1.45x): acceptable. Archive footage was already SD; faces and the Senate floor remain clearly readable at phone size. The heaviest zoom is Clinton D at about 4 to 6 s (see note), the only place where it visibly hurts.
- Partly cut source labels (left end of "ABC News, 20/20", "...age, via NOS (Dutch TV)", "...y, "Scandals in the White House""): acceptable. The labels are our own attribution text, not a third-party mark, and the full credits are in the descriptions. Cosmetic only; if there is a rebuild, shift the label 40 px right.

## Optional polish (not blocking)
- Clinton D, about 4 to 6 s: under "Chief Justice William Rehnquist presiding" the picture is a heavy zoom into the exhibit board (statute text, "18 United States Code Section 1512"), not Rehnquist, who appears later (about 14 s onward). It is live footage, not a still, and soft, so it passes, but a Rehnquist or chamber shot would match better.
- Clinton D, about 7 to 11 s: Senate chamber wide shot under "grand jury tape" (known, builder notes it).
- Clinton B, about 14 s: Hillary Clinton close-up under "Tripp gave the tapes" (a shot of Starr arrives at 15 s). Low impact.
- Clinton B Capitol dome under Whitewater/Attorney General remains the only available picture; acceptable.

## Round 2b (Jack Ma B, commit 6d7b6ae): owner feedback on the opening laughing clip, 31 Dec 2026

Verdict: Jack Ma B PASS. Read-only; all frames (30 fps) and audio of the first 10 s extracted and inspected.

- Opening clip is one continuous take from 0.00 to 4.93 s (scene detector fires only at 4.93, 8.20 and 11.17 s, the three real shot changes). The smile/laugh is at about 2.0 to 3.5 s: Ma smiles, settles and starts speaking by about 3.6 s, so the laugh ends naturally inside the clip, not at the cut. The hand sweep with motion blur at 1.37 to 1.47 s is Ma's own gesture in the same take (no cut, frame diff rises only over four frames).
- Cut at 4.93 s: hard cut on a single frame (frame difference spike of 55 on exactly one frame, neighbours calm). No dissolve, no ghost or double-exposure frame on either side. The last Ma frames (4.80 to 4.90) show the raised finger already lowered and Ma mid-sentence. This is a hard cut during his speech, but his own audio is not used (the sound is Fraser narration plus the bed), so no word is audibly chopped. Same cut exists in the long; acceptable.
- Audio at the cut: no pop or click. Largest sample step within +/-20 ms of 4.93 s is 1007 (about 15 percent of the Short's maximum speech step of 6588, at 0.6 s); at 8.20 s 446. Waveform shows continuous narration across the cut.
- 29.50 s, -16.0 LUFS. Description includes "Sources are credited in this description."
- Optional polish only: if the owner still dislikes the cut, end the clip about 0.3 s earlier (about 4.6 s), where the raised finger is held and Ma pauses between gestures, or add a 4-frame dissolve; I do not consider either required.
