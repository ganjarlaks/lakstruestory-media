# Janet Jackson : Super Bowl Controversy - BUILD REPORT v2 (1 Jan 2027, late evening JKT)
Nothing uploaded or scheduled. Slot: Sat 9 Jan 05:00. v2 replaces v1 (v1 files left in place, not for use).
Raw base: https://raw.githubusercontent.com/ganjarlaks/lakstruestory-media/main/review/janet_prep_v2/

## Files
- Long: janet_long_v4_1080p.mp4 (v4; supersedes v3; v3 only differed in the Houston mask) - 1920x1080, 486.4 s (8:06.4), -16.1 LUFS, true peak -4.3 dBFS (measured; the earlier -1.6 figure was wrong). Cards: opening 5.0, chapter cards 5.0 each, closing 5.0, references 5.0.
- Thumbnail: thumbnail.png (1920x1080, text "Janet Jackson" / "Super Bowl [Controversy]"); also ../janet_thumb_v2/thumbnail.png
- Shorts 1080x1920: shorts/janet_SHORT_A_v3 (25.8 s), B_v3 (28.2), C_v3 (16.9), D_v3 (18.9); all -16.2/-16.3 LUFS, TP -4.6/-4.7.
- Chapters: 0:00 Opening, 0:25 The Singer, 1:59 The Halftime, 3:19 The Fallout, 4:17 The Fine, 7:56 Closing+refs (DESCRIPTION.txt updated).

## Ledger (sums to file length, crossfade overlap subtracted): 486.4 s
| Kind | s | % of runtime |
|---|---|---|
| Real moving footage | 395.2 | 81.2 |
| Photo stills (court cards 14.9 + frozen photos 3.1 + frozen ARTE frames) | 22.9 | 4.7 |
| Document stills (newspaper/text, ARTE) | 14.8 | 3.0 |
| Motion graphics (fine maths, 2 timelines) | 18.5 | 3.8 |
| Standard cards | 35.0 | 7.2 |
Stills 4.7% (cap 15), docs 3.0%, graphics 3.8% (cap 5). Denominator is the FULL runtime including cards.
Strict column (footage of the halftime show, Janet Jackson herself HH/DJ/RN, or the hearings being narrated): 336.7 s = 69.2% of runtime. Related b-roll moving (ARTE Houston/buildings/interviews): 58.5 s = 12.0%.
By source (s, of runtime): hearings HR 101.9 + HX 58.1; halftime HS 68.2; Hey Hey 49.1; Rhythm Nation 44.8; DJ 14.5; ARTE 81.2 (16.7% of runtime: 63.3 moving, 14.8 docs, 3.1 frozen). ARTE embeds clips from other broadcasters (ET/abc, Fox News, CNN, Olbermann, CBS).
Sources on refs card/description: 20.

## Fixes vs QA (frame-checked by me, 1 fps contact sheet of the whole long + per-cut sheets + per-0.5 s sheets of every Short)
1. Marks: AR art bug delogo; HS CBS eye bug delogo; Rol-Topspeed/TSU/lower-third windows avoided (HS windows >= 84 s only); HH logo/borders cropped+delogo; HR/HX cropped (no C-SPAN bug, lower-thirds, Today/Wednesday tags); court cards cropped (C7 225 px high, CT 310x225: C-SPAN bug and Tuesday tag gone); Recording Academy watermark cropped (Timberlake Grammy shot); Tito Jackson/Rachel Abrams/Alan Light lower-thirds avoided by window choice. No waiver needed. Caveat: my review was at contact-sheet scale (320x180 per 2 s on the long), so a very small mark could still slip; the producer QA should re-check at full size.
2. No dead black under narration: no black frames in any Short or the long outside cards.
3. Cards 5.0 each (opening, 4 chapters, closing, refs); 3.5-6 s of real content added, long is 8:06 without padding.
4. Ledger corrected (see above). 5. Thumbnail text corrected. 6. Short C rebuilt: real footage (hearing, FCC door, Capitol), one court card 2.5 s; Short D has a 4 s quote card (the Timberlake apology quote, about 21% of that Short).
7. Picture/narration: 11 Feb hearing (Upton, Powell, commissioners) pictured with HX footage; Powell 2014 line shown over Powell footage from the 2004 hearing (disclosed); bakery/doughnut and Clear Channel headline shots removed; no Fox/ABC lower-thirds.
8. ARTE cut to ~80 s of short excerpts; description and FACTS item 12 corrected.
9. Script facts fixed (see FACTS.md 13). 10. Zabriskie credit CC BY 4.0 in long and Shorts. McAuliffe description still says 3.0/4.0 inconsistently - not touched here.
11. Caption bands continuous in all Shorts (checked per 0.5 s).

## Known weaknesses / to check
- COURT1 (about 7 s): real court-argument audio with the caption card for 2.9 s then cutaway to FCC commissioner Martin at the 2004 hearing; audio and picture sources differ (disclosed as "cut away to hearing footage").
- Short C 16.9 s and D 18.9 s are short; A 25.8, B 28.2.
- Script about 1060 words. Listen-check still owed: "Damita Jo", "Reliant", Viacom "owned".
- Excerpts from ARTE (about 80 s) and CBS halftime fan re-upload (about 68 s) are the higher claim risk.
- Exposure moment never shown (HS clamp <= 348 s; ARTE 2100-2150 s excluded).
- Producer QA on v2 not yet run.

## v3 changes (after re-QA 812f366; only these)
1. Long 2:12.5-2:15: burned-in 'Houston, Texas' caption removed with a mask on that shot only (frames 130.5-136 s checked, no caption left).
2. Short D: quote card cut from 3.9 s to about 2.6 s; the Timberlake footage now covers the rest of the hook. Short D still 18.9 s.
3. Short D closing line: it is the same audio file as A, B and C (vo_fraser.wav; the last 3.3 s of A and D correlate 0.98, the small difference is the music bed). The 'her channel' reading is an ASR mishear, so nothing was re-voiced. Needs a human ear to confirm.
4. True peak corrected (-4.3 dBFS). SCRIPT-V1.md refreshed to the voiced text (1055 narrated words, chapter order as in the film).
5. Optional: last caption held to the closing card in all four Shorts (no empty band). Not done: clipped C-SPAN card edges (D2), left-edge line (D3); the 2:51 'pixelated patch' was looked at and no patch is visible in the frame at 2:50.5.
Listen-checks still open: 'Damita Jo', 'Reliant', Viacom 'owned' (3:56-4:02).

## v4 changes (after QA v3, 517e072; one fix only)
Defect: long ~132.5-134.5 s, the v3 mask over the burned-in 'Houston, Texas' caption left a vertical-streak smear at the base of the central towers.
Fix (that shot only, ARTE clip B1_0, source 1640 s): no other caption-free daytime skyline of that length exists in the ARTE material (the shot is caption-free for about 1 s only), and a crop cannot drop the caption because it sits in the middle of the skyline. So the caption is now removed with a tight text-shaped mask instead of the old box mask:
- build/houston_mask_probe_v4.py: white top-hat on the 720p source frames, median over the steady frames gives the exact caption glyph mask (antenna line excluded); saved as build/houston_caption_med_v4.npy.
- build/houston_fix_cut_v4.py: glyph mask dilated 7 px ellipse, OpenCV Telea inpaint (radius 4), applied to frames 0.6-3.9 s of the clip only (the original, unmasked cut is the input; not the v3 masked cut). Re-encoded x264 crf 16 like every other cut.
- Block B1 rebuilt with build_video_t.py (B1 only); all other blocks untouched.
- build/final_v4.py: same xfade chain and x264 2-pass settings as final_fdr.py, video only (new pass-1 log), then the v3 AAC audio stream is muxed with `-c copy`, so the audio is the v3 audio bit for bit.
Checks:
- Frames every 0.5 s from 130.0 to 137.0 s at full size: frames_v4_fix/ (15 PNGs). No caption and no streak at 132.5, 133.5, 134.5 s; slight softness only at 3x zoom.
- Length 486.433 s (8:06.4), 1920x1080, 30 fps, 14593 frames, same as v3.
- Audio: ffmpeg md5 of the decoded audio stream identical to v3 (850aaaf6...). Sync unchanged.
- Loudness (ebur128): -16.1 LUFS, LRA 3.7, true peak -4.3 dBFS. loudnorm pass: input -16.1 LUFS, TP -4.3 dBTP, LRA 3.8.
- Rest of the picture: PSNR v3 vs v4 (Y) 43.9 dB for 0-128 s and 43.3 dB for 140-480 s; this is only the new 2-pass encode noise, no content change.
- janet_long_v3_1080p.mp4 removed from the working tree (still in git history, commit 232f5a8). Shorts unchanged (v3).
Not uploaded or scheduled. Listen-checks still open: 'Damita Jo', 'Reliant', Viacom 'owned' (3:56-4:02).

## v5 (long) and Shorts v4: 2 Jan 2027 (owner feedback 09:58 and 10:03). Nothing uploaded or scheduled.
Files: janet_long_v5_1080p.mp4; shorts/janet_SHORT_{A,B,C,D}_v4_1080x1920.mp4. v4 long and v3 Shorts removed from the working tree (in git history).
### 1. Key clip restored (owner: rejected without it)
- Source: the archive.org CBS halftime fan re-upload already used for the other halftime clips (720p59.94). The finale of "Rock Your Body" is at 660-676 s of that file. The earlier clamp (HS <= 348 s) was set to keep the incident out; it is lifted for this one clip only (build/keycut_v5.py).
- Timing in the source: wide duet shot until 670.9 s, close shot from 671.0 s, he pulls at 672.00-672.05 s, exposure first visible at 672.05 s (partly) and 672.10 s (clear), CBS cuts to the wide stadium shot at 673.27 s. The real exposure is visible for about 1.2 s in the broadcast (until the cut), not 0.6 s.
- Long, block B5 (long time 171.5-183.67 s, audio untouched): 0.0-2.71 s = key clip from source 669.99-672.70 s (duet wide, then the close shot, the pull at 173.55 s of the film); 2.71-9.60 s = duet wide shots (source 648-655 s) under the exposure sentence; 9.60-12.17 s = the real CBS cut-away wide shot (source 673.40 s) under "CBS cut away". Narration "he pulled away part of her costume" is spoken at 173.2-174.5 s of the film, the pull lands at 173.55 s.
- BLUR: gaussian sigma 28 over the whole frame, from source 672.00 s; in the long the first blurred frame is at 173.533 s and the last at 174.167 s (20 frames at 30 fps = 0.667 s); the clip ends on the blurred frames (I shortened the clip rather than blur the full 1.2 s). Frames 172.9-173.5 s (lead-in and the pull) are sharp (Laplacian 12.6-14.5), frames 173.533-174.167 s are blurred (0.94-1.02), the next shot is sharp again. The exposed frames (source 672.05-673.25 s) are not in the film at any point; the cut-away shot starts at 673.40 s, after the exposure. Frames every 0.2 s from 171.6 to 174.8 s at full size: frames_v5_key/ (montage_every_0.2s_171.6-174.8s.jpg).
- Short A: the hook picture now starts with the key clip (frame 0 = duet wide with the first caption; close shot from 0.5 s; the pull at 1.6 s; blurred 1.567-2.27 s, 21 frames), then the hearing footage as before. Short A remains 25.8 s, audio unchanged. Shorts B, C, D do not contain the moment (Short B starts after it in the narration); their descriptions keep "never shown".
- Disclosures updated: DESCRIPTION.txt (content note, SOURCES line, ABOUT THE PICTURES), SHORT_A_DESCRIPTION.txt; claim-risk flag in RIGHTS_LOG.txt (CBS / NFL / MTV: Content ID claim likely).
- Long: 486.433 s (8:06.4), 14593 frames, same as v4; audio stream md5 identical to v3/v4 (850aaaf6...), so sync and narration unchanged; only block B5 re-made, the rest re-encoded with the same 2-pass settings. Loudness: -16.1 LUFS, LRA 3.7, true peak -4.3 dBTP (loudnorm pass: input -16.1 LUFS, TP -4.3). blackdetect (d>=0.1): only the chapter/opening cards (25.3, 119.9, 199.2, 257.0 s) and the black-background graphics/quote/closing cards at 363.8-366.0, 412.5-415.5, 439.9-442.8 and 465.0 s, identical to v4; none in the B5 window.
### 2. Shorts captions (new CAPTION STANDARD of 2 Jan 10:03)
- Defect: caption block y was 150-len(lines)*35 inside a 300 px image, so it moved with the line count, and yellow key words. Rebuilt all four Shorts with an ASS subtitle track (same style numbers as the approved St. Helens v5: Poppins Bold, 95.3, Alignment 8 top-centre, MarginV 1380, so the first line starts at y=1380 on every frame), lowercase/sentence case as narrated (not all caps), ALL WHITE with a 3 px black outline, no colour words, max two lines, growing downward only, chunks of up to 3 words timed by word alignment of the voiced audio, last caption held to the closing card. Footer, closing card and every other template untouched.
- Checked (frame at every caption change, all four Shorts, 86 captions: A 25, B 30, C 15, D 16): first-line baseline at y=1440 and text top at 1398-1411 depending on the letters (ascenders), never moving; zero coloured pixels in every caption band; no caption is all caps; one caption in A wraps to two lines and grows downward. Band montages in frames_v5_captions/ (captions_X_all_changes.jpg) plus one full frame per Short.
- Loudness (ebur128 / loudnorm): A -16.2 LUFS TP -4.6; B -16.2 (loudnorm -16.3) TP -4.7; C -16.3 (-16.2) TP -4.6; D -16.2 TP -4.7 dBTP. Lengths: A 25.80 s, B 28.19, C 16.85, D 18.94 (unchanged). blackdetect: none in A, B, C; D has the existing 2.8 s black quote card (6.5-9.3 s, same as v3) and a 0.1 s black at 15.47 s (same as v3).
### 3. Mix (SOP of 2 Jan: moving >= 60%, stills <= 30%, graphics <= 10%)
Ledger of the v5 long (sums to 486.4 s): real moving footage 395.2 s (81.2%), photo stills 22.9 s (4.7%), document stills 14.8 s (3.0%), motion graphics 18.5 s (3.8%), standard cards 35.0 s (7.2%). Strict-match footage (halftime, Janet herself, the hearings) 336.7 s = 69.2%. B5 swaps moving for moving, so the figures equal v4's. The mix passes the new SOP with room to spare.
### Notes
- The key clip is a fan re-upload of the CBS feed (archive.org), not a licensed source: flagged HIGH in RIGHTS_LOG. Listen-checks still open: "Damita Jo", "Reliant", Viacom "owned" (3:56-4:02).
- The pull is shown unblurred, the exposure is blurred only from 672.00 s; the wide duet shots used under the exposure sentence are from before the pull (source 648-655 s) and contain no exposure.
