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
