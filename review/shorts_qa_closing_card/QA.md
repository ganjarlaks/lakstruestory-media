# QA Shorts with the single combined closing card, commit 4cb4639 - 30 Dec 2026
Verdict: Jack Ma Short A v9 PASS. Jack Ma Short B v9 PASS. Maradona Short A v7 PASS (one carried-over nit, see 2). No FIX FIRST item. Nothing uploaded or scheduled; title, hashtags and time still need the owner's explicit yes.

Method: ffprobe, loudnorm, full decode, per-frame closing-card boundary from luma, per-frame caption on/off at 30 fps on the caption band, audio level and sample-step profile at the cut, word timestamps from two ASR models (faster-whisper small.en and base.en; its own loader is broken here, so audio was decoded with ffmpeg to a float array), frame 0 and closing frames viewed next to the owner's template. Not human-listened. Frame samples deleted.

| Item | A (Jack Ma v9) | B (Jack Ma v9) | Maradona A v7 |
|---|---|---|---|
| Length (<= 30.0) | PASS 26.97 s | PASS 21.57 s | PASS 25.17 s |
| Format | 1080x1920 30 fps, clean decode | same | same |
| Loudness / TP | PASS -16.0 / -4.3 | PASS -16.1 / -4.7 | PASS -16.1 / -4.8 (TP <= -2.0) |
| Opening card | PASS none | PASS none | PASS none |
| Hook on frame 0 | PASS Ma speaks, caption on frame 0 | PASS Ma speaks, caption on frame 0 | PASS picture, footer and real sound at frame 0; caption appears at 0.20 s (nit, 2) |
| Footer "A TRUE STORY" + title | PASS | PASS | PASS |
| Closing card start / length | PASS 23.57, 3.4 s | PASS 18.17, 3.4 s | PASS 21.77, 3.4 s |
| Closing card vs template | PASS | PASS | PASS |
| Voiced line | PASS "Watch the full video at our channel" 24.06-25.58 (small.en), 23.96-25.52 (base.en) | PASS 18.68-20.20 / 18.62-20.08 | PASS 22.20-23.76 / 21.94-23.74 |
| Cut point click / gap | PASS no sample jump (max step 0.027, file typical 0.028), no gap; level -29 to -24 dB through the cut, voice starts 0.3-0.5 s after the card appears | PASS max step 0.013; level steady -34 to -30 dB, voice from 18.5 | PASS max step 0.031; bed -37 dB at the cut, voice from 22.1 |
| Voice clean / decay | PASS voice -13 to -18 dB, tail fades -29 -> -41 by 25.8, bed to the end | PASS -12 to -22, fade to -59 | PASS -13 to -18, fade to -48 |
| Captions to the end | PASS last caption "months." off 23.13 (spoken ends 23.08 / 22.96); 14 narrated changes unchanged from v8 | PASS last caption "time?" off 17.83 (spoken ends 17.76 / 17.68); date line fixed: "That was January" 5.23, "twentieth," 6.00, "twenty twenty-one." 6.80 vs spoken 20 at 5.76-6.40, 2021 at 6.74-7.34 | PASS last caption "Malvinas." off 21.43 (spoken ends 21.30 / 21.18); chunks within +-0.1 s of both models |
| No captions on closing card | PASS | PASS | PASS |
| Layout (picture, captions, footer) | PASS unchanged | PASS unchanged | PASS unchanged; picture is the 4:3 archive frame over a blurred fill, as in v6 |
| Title same as long | PASS "Jack Ma : The Vanishing Billionaire" (TITLE.txt, footer, card, descriptions) | PASS | PASS "Diego Maradona : The Hand Of God" (footer and card; matches the v8 long title) |
| Third-party marks | PASS none seen in frame 0, closing frames; content unchanged from v8 | PASS | PASS |

## 1. Closing card vs template
All three cards: black background, white serif title in 2 lines, short yellow underline, LTS laurel logo (yellow), "Watch the full video at our channel" in white serif bold, nothing else, and the static card has constant luma (21.2) for the whole 3.4 s. Same composition as the owner's screenshot (title, underline, laurel, line). The template is a screenshot of the v8 card inside a player, so a pixel comparison is not possible; geometry matches the v8 card that the owner approved (STANDARD note: frame diff about 0.1 grey levels).

## 2. Nit, not blocking (Maradona A, carried over from v6)
Footer and picture are on frame 0 and the real sound starts at 0.0 s, but the first caption ("The goal was with") appears at 0.20 s (6 frames), not on frame 0. Identical in v6, which was passed. Optional: start the first caption at 0.00 s (captions-only change).

## 3. Notes
- Jack Ma A and B: the earlier v8 FIX FIRST (date-line captions in B) is fixed in v9, verified above.
- Existing cautions from review/jackma_qa_shorts_v8/QA.md and review/maradona_qa_v8/QA.md stand: "Bund" heard as "bun" by ASR (human ear check), Maradona Short is the hook-and-bait cut (narration ends at "the Malvinas").
- Maradona Short A has no description file in review/maradona_shorts_v7; the owner will need description and hashtags before any schedule.
