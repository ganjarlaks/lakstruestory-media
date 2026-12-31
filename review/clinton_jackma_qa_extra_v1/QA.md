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
