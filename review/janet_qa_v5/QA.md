# QA v5: Janet Jackson : Super Bowl Controversy (long v5 + Shorts A-D v4)
Reviewed: review/janet_prep_v2/ at commit 90ed32b. Prior QA: janet_qa_v2, janet_qa_v3. SOP read: SOP-MASTER-LONGS-AND-SHORTS-2027-01-01.md (2 Jan update: mix 60/30/10, CAPTION STANDARD, KEY MOMENT rule). Nothing under review/naomi_* touched, no video modified.
Method: every frame (30 fps) of the long 172.5-175.0 s (75 frames) and of Short A 0-3 s (90 frames) at full size, as sheets; per-frame Laplacian sharpness of ALL 14,593 long frames and all frames of Shorts A-D (to find every blurred run); whole long at 1 fps (8 sheets) and Shorts A-D at 2 fps (0.5 s); halftime/ARTE source ranges read from build/shots.py (BL table); ebur128 + blackdetect + freezedetect; decoded-audio md5 v4 (from git 0403537) vs v5; Whisper word timing on the long window 160-195 s and on all four Shorts; caption band (y 1385-1560) pixel check on every frame of every Short; v3 vs v4 pixel diff of footer and closing card; archive.org metadata of the key-clip item.

## VERDICT: PASS, 2 advisory flags for the owner (no blocker)
Advisory 1 (item 1): the last two SHARP frames before the blur (long 173.467 and 173.500 s; Short A 1.500 and 1.533 s) show the pulled costume edge and a pale patch of upper-chest skin beside Timberlake's hand; no nipple or areola detail is visible at full size. It is the pull the owner asked for, but it is borderline for an age-restriction review. Cheap insurance if wanted: start the blur 3 frames earlier (long 173.433 s; Short A 1.467 s).
Advisory 2 (item 8): the key-clip source is an archive.org item, but it is a personal re-upload of a YouTube "Remastered" video, not a raw CBS or broadcaster upload, and it carries no rights line (details below). We downloaded it from archive.org, not from YouTube, so the SOP hosting rule is met.

| # | Item | Result |
|---|---|---|
| 1 | Key clip, exposure never unblurred | PASS (with advisory 1) |
| 2 | Narration sync | PASS |
| 3 | Long length, audio md5, loudness | PASS |
| 4 | Shorts captions to the new standard | PASS |
| 5 | Regressions | PASS |
| 6 | Mix ledger vs file vs SOP | PASS |
| 7 | Descriptions and RIGHTS_LOG | PASS |
| 8 | Key-clip source | PASS with flag |

## 1. KEY CLIP
Long, B5 window (every frame 172.500-174.967 s, frames extracted at 30 fps):
- 172.500-172.567 s: wide duet shot (lead-in, sharp). 172.600-173.500 s: close shot of Jackson and Timberlake, sharp (Laplacian variance 800-1030 on the downscaled frame). Lead-in visible and unblurred. Key clip starts about 171.52 s (source 669.99 s).
- The costume pull: hand moves to the costume at 173.433-173.467 s; costume pulled aside in the frames 173.467 and 173.500 s (sharp). Visible and unblurred.
- EXACT BLURRED RANGE (whole long): 173.533 s to 174.167 s inclusive = 20 frames (frames 5206-5225, 0.667 s), variance 1.8-2.1 against 800-1000 for neighbours; the frame at 174.200 s is a different, sharp, pre-incident shot (duet wide, source 648 s) with costume intact. No other blurred run exists in the long: the other low-sharpness runs are cards, graphics and two soft CBS-sign stock shots (9.2, 34.7, 143.8-144.8, 380.6-381.6, 465.1 s; checked on the 1 fps sheets).
- Does the blur fully cover the exposure? Yes. Gaussian sigma 28 on the whole frame; at full size the blurred frames are colour blobs only, no body outline detail, no skin detail ("visible at low blur level" does NOT apply). Source 672.05-672.70 s (exposed) maps to long 173.58-174.23 s; the clip stops at 174.17 s, so source 672.70-673.27 s (rest of the exposure, about 0.6 s) is not in the film at all. The cut-away shot begins at source 673.40 s, after the exposure.
- Whole long at 1 fps (486 frames, 8 sheets) plus per-frame sharpness: no frame anywhere shows the exposure unblurred. Other halftime/ARTE uses, read from build/shots.py: halftime file (HS) is used elsewhere only at source 12-312 s (clamp kept); after the B5 clips the file is used only to source 675.97 s (cut-away wide shot); nothing after 676 s. ARTE file: offsets used are 400-4040 s, none inside 2100-2150 s (nearest uses 1840 s and 2240 s; both are stock/news shots, seen on the sheets). No second glimpse.
- Short A (every frame 0-3.0 s at full size, 90 frames): frame 0 (0.000 s) is the key clip (wide duet, first caption "For nine-sixteenths of" on frame 0). Close shot from 0.633 s (frame 19), lead-in and pull sharp 0-1.533 s (frames 0-46; pull at 1.467-1.533 s). BLURRED frames 47-68 = 1.567-2.267 s = 22 frames (0.73 s; build report and RIGHTS_LOG say 21, trivial). Hearing footage from 2.300 s. Blur covers fully (picture-area variance 7-15 vs 190-230 sharp). No unblurred exposure in A.
- Shorts A-D at 0.5 s (A 52, B 56, C 34, D 38 frames): B, C, D contain no incident footage (halftime performance shots of Nelly/Diddy/crowd in B only, pre-incident). PASS.

## 2. Narration sync (Whisper word times on the long)
- "he pulled away part of her costume": he 173.12, pulled 173.24, away 173.42, part 173.66, of 173.90, her 174.02, costume 174.14. The pull (hand grabs, costume pulled aside) lands at 173.43-173.50 s, on "pulled away" (173.24-173.66); the blur covers "part of her costume" (173.53-174.17). Within about 0.2 s. PASS.
- "CBS cut away.": CBS 181.76, cut 181.76, away 182.32 (ASR word starts, +-0.1 s). The real cut-away shot (wide stadium, pyro heart) starts about 181.1-181.2 s, so it is already on screen 0.55 s before "CBS" and holds until 184.3 s. PASS (slightly early cut, reads as intended).
- Also "Her bare right breast was exposed on camera for nine sixteenths of one second" (175.3-178.9) plays over duet wide shots from source 648-655 s (pre-incident, intact costume); no exposure.

## 3. Long length, audio, loudness
- 486.433 s = 8:06.4, 14,593 frames, 1920x1080, 30 fps. PASS.
- Decoded audio md5: v4 (git 0403537) 850aaaf6709b66993cfc4c1138940764; v5 850aaaf6709b66993cfc4c1138940764. Identical. (Compressed-stream md5 also identical, 7e14b21e...). PASS.
- ebur128: -16.1 LUFS, LRA 3.7, true peak -4.3 dBFS (spec -16 +-0.5, TP <= -1.5). PASS.

## 4. Shorts captions (every caption change, 86 changes: A 25, B 30, C 15, D 16; each sampled from the frame at the change and read on band montages)
- Case: sentence/lower case as narrated ("For nine-sixteenths of", "one second,", "CBS had a", "the costume reveal"); no caption all caps except the initialism CBS/MTV. Matches the SOP wording "normal lower/sentence case". PASS.
- Colour: zero coloured words. Coloured-pixel count in the caption band at most 24 px per frame on all 2,281 caption frames (anti-aliasing noise; visually all white with black outline). PASS.
- Position and size: single-line captions occupy y 1398-1455 (top 1398-1411 and bottom 1441-1455 depending only on ascenders/descenders), centre x 530-544 (B centres vary only with text width), same Poppins Bold size on every frame. Two-line caption exists once (A, 10.00-11.23 s "hundred forty-two / thousand"): first line stays at the same y, second line grows downward to y 1536. No jump between 1 and 2 lines, nothing grows upward. PASS.
- Word alignment: caption change times vs Whisper word starts: median offset under 0.05 s; 73 of the 83 changes after frame 0 are within 0.1 s; the other 10 (0.13-0.55 s, at A 9.17 and 13.73, B 3.37/5.2/12.2, C 5.0/5.73/10.3, D 2.87 and 3.83) sit at numerals spoken as words ("thousand twenty-one") or at pauses, where the Whisper word start is uncertain; captions still begin on the first spoken word of the phrase. PASS.
- Last caption held to the closing card: A "that time." 21.50-22.40, B "in place." 23.80-24.80, C "gone." 12.67-13.47, D "the blame." 14.67-15.50; no empty caption band on any of the 2,694 frames. PASS.
- Footer and closing card untouched: v3 vs v4 pixel diff 0.000 on closing cards (A-D) and 0.000-0.003 on the footer band. Audio md5 v3 == v4 for all four Shorts. Footer "A TRUE STORY" stays yellow (template, permitted by the SOP).

## 5. Regressions
- Burned-in marks: none seen on any sheet (long 1 fps, Shorts 2 fps). Cosmetic only: the delogo patch leaves a small soft white blotch on the video board at top right of the wide cut-away shot (about 181.2-184.3 s); not a third-party mark. 
- "Houston, Texas" caption (v4 fix) still clean: frames 132.5, 134.5 s at full size show the skyline with no caption or smear; night skyline 135 s clean. PASS.
- Black gaps (blackdetect d>=0.1): long only the 6 title/chapter/closing cards (4.83 s fade blocks at 0, 25.3, 119.9, 199.2, 257.0, 476.4 s; reference card 481.4 s) and the real graphics at 363.8-366.0, 412.5-415.5, 439.9-442.8, 465.0-465.3 s; none in B5. Cards are 5.0 s each (0, 25.33, 119.9, 199.17, 256.97, 476.43, 481.43 s). Shorts: only D's 2.8 s quote card (6.53-9.33 s, <= 3 s) and a 0.1 s fade at 15.47 s into the closing card; A, B, C none. PASS.
- Shorts: lengths A 25.80, B 28.20, C 16.87, D 18.93 s (<= 30); 1080x1920, 30 fps; loudness A -16.2, B -16.2, C -16.3, D -16.2 LUFS; true peak -4.6, -4.7, -4.6, -4.7 dBFS (<= -2.0). Closing card 3.4 s in all four (A 22.4-25.8, B 24.8-28.2, C 13.47-16.87, D 15.5-18.94) with "Watch the full video at our channel" transcribed voiced with "our channel" in all four. Hook on frame 0: A key clip plus caption; B, C, D picture plus caption. PASS.

## 6. Mix ledger vs file vs SOP
- Ledger (ledger.json, sums to 486.43 s): real moving 395.2 s (81.2%), photo stills 22.9 s (4.7%; includes 15.0 s of C-SPAN court cards), document stills 14.8 s (3.0%), motion graphics 18.5 s (3.8%), standard cards 35.0 s (7.2%). The blurred key clip (0.67 s) is counted as moving.
- File cross-check by freezedetect (n=-55 dB, d>=0.4 s): 76.9 s frozen in total = 6 cards (29 s) + graphics and the quote card (about 20 s) + 27.5 s of frozen real-footage/stills (court cards, newspaper pages, ARTE stills); ledger stills total 37.7 s incl. low-motion parts. Consistent: stills about 6-8%, moving above 80%.
- New SOP (moving >= 60%, stills <= 30%, graphics <= 10%): moving 81.2% PASS; stills 7.7% PASS; graphics 3.8% (7.2% with cards, still under 10%) PASS.

## 7. Description and RIGHTS_LOG
- DESCRIPTION.txt: 4,251 characters (< 5000). Order: content note (warning), summary, chapters (0:00, 0:25, 1:59, 3:19, 4:17, 7:56; match card times), "Sources are credited in this description.", SOURCES (exactly 20 lines), ABOUT THE PICTURES, CREDITS, rights note, hashtags (9, #lakstruestory included). Order follows the SOP (warning, summary, chapters, sources, credits, hashtags; ABOUT THE PICTURES added between sources and credits as in earlier builds). PASS.
- ABOUT THE PICTURES states: under three seconds of the finale, lead-in and the pull unblurred, the few exposure frames blurred (about 0.7 s, 20 frames; matches the file), cut-away shown. Rights note invites claims. Claim risk itself is in RIGHTS_LOG. PASS.
- RIGHTS_LOG.txt: key clip row flagged HIGH (Content ID claim likely, CBS/NFL/MTV), age-restriction handling and fallback stated; other halftime, ARTE HIGH. PASS. Minor: Short A blur stated as 21 frames, file has 22.
- Shorts descriptions A-D: each carries "Sources are credited in this description." and ends with "#Shorts #lakstruestory". Short A says it includes a brief excerpt of the halftime finale with exposure frames blurred and lists the CBS upload first; it matches the new opening. B, C, D say "The exposure moment is never shown" (true: no incident footage). PASS.

## 8. Key-clip source
- Source URL (build/shots.py, HS): archive.org item janet-jackson-super-bowl-xxxviii-halftime-show-2004-full-hd-60fps-1080-p, file "... 720P.mp4". Downloaded from archive.org, not from YouTube. Hosting rule PASS.
- Item metadata (archive.org/metadata): title "Janet Jackson Super Bowl XXXVIII Halftime Show (2004) Full HD 60fps"; creator "Miketvzin, @MichaelDantasChannel"; date 2019; uploader a private account; added 2025-06-22; collections tiktoks / social-media-video / deemphasize; description is pasted YouTube page text ("2,972,956 Views", "18K Likes", "#Remastered", a YouTube comment). licenseurl, rights and possible-copyright-status fields are all empty.
- Rights line: none. So it is not the CBS-owned broadcast upload, it is a third-party "remastered" (upscaled 60 fps) copy of a YouTube video, uncleared; copyright belongs to CBS/NFL/MTV and the claim risk is HIGH, as RIGHTS_LOG says. The description wording "fan re-upload on the Internet Archive" is accurate. Suggest the owner knows the provenance; an alternative public-domain or licensed source does not exist for this clip, and the SOP key-moment rule requires the clip.
- Other option for the owner: crediting the uploader by name (Miketvzin) in the SOURCES line, and keeping the video private first to read the Copyright results (already in RIGHTS_LOG).

## Fix list
None required. Optional: (a) start the blur 3 frames earlier (long 173.433 s, Short A 1.467 s) to remove the pale upper-chest skin from the last sharp frames; (b) correct "21 frames" to 22 for Short A in RIGHTS_LOG and the build report; (c) name the uploader in the SOURCES line.
Listen-checks still open from QA v3 (human ear): "Damita Jo", "Reliant", Viacom "owned" at 3:56-4:02 (Whisper heard "owns" before; not re-tested here, audio is bit-identical to v4).
