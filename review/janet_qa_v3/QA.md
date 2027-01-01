# QA v3 (re-check): Janet Jackson : Super Bowl Controversy
Reviewed: review/janet_prep_v2/ at commits 232f5a8 + 31a2811 (janet_long_v3_1080p.mp4, shorts A-D v3, SCRIPT-V1.md). Method: full-frame stills at 0.5 s, 800x260 native crops of the mask area, whole long at 1 fps (8 sheets), ffmpeg ebur128 (true peak) / blackdetect, numpy-array faster-whisper (small.en) on the long and all Shorts, difflib of SCRIPT-V1.md vs transcript, per-frame caption-band pixel check (10 fps) on all Shorts. Videos not modified.

## VERDICT: one small defect left (item 1), everything else PASS
Fix the Houston mask smear (re-mask more cleanly or cut the shot to 2:12.5 / swap to the night skyline or the Houston aerial that has no caption) and it is ready for the owner. Listen-checks for "Damita Jo", "Reliant", "owned" still need a human ear.

| # | Item | Result |
|---|---|---|
| 1 | Long 2:10-2:17: "Houston, Texas" caption gone, no mask artefact | FAIL (minor). Caption is gone in every frame. But the mask leaves a visible vertical-streak smear at the base of the central towers (approx x 700-1150, y 470-590 at 1920x1080) on the daytime skyline shot, clearly visible at 132.5, 133.5 and 134.5 s at full size; night skyline from about 135.5 s is clean. Reads as a glitch on a full-screen view. |
| 2 | Short D quote card <= 3.0 s; Timberlake picture <= 3 s | PASS. Quote card (black text card) 6.53-9.33 s = 2.8 s (blackdetect + frames). Timberlake is moving Grammy footage (0-6.5 s), not a held photo, so no still over 3 s. No still longer than 2.8 s in D. |
| 3 | Shorts A-D: last caption held, no empty band, closing card 3.4 s voiced, A/B/C no regressions | PASS. Caption band never empty in any Short (10 fps check; last captions "that time." / "in place." / "the blame." held right to the card). Closing card "Watch the full video at our channel" with title, icon, caption only: A 22.4-25.8 (3.4 s), B 24.8-28.2, C 13.47-16.87, D 15.5-18.94 (3.44 s). D voiced line now transcribes "our channel" (v2 "her" was a mishear, confirmed: all four say "our"). Lengths 25.8 / 28.2 / 16.87 / 18.94 s (<= 30), 1080x1920, 30 fps, hooks at frame 0 unchanged, no burned-in marks, no dead black (only D's text card). |
| 4 | Loudness | PASS. Shorts A -16.2, B -16.2, C -16.3, D -16.2 LUFS; true peak -4.6, -4.7, -4.6, -4.7 dBTP (<= -2.0). Long -16.1 LUFS (LRA 3.7), true peak -4.3 dBTP (<= -1.5). |
| 5 | Long re-scan 1 fps | PASS, no new defect vs v2. 1920x1080, 30 fps, 486.43 s (8:06.4). Black runs identical to v2: 7 cards 4.83 s fade blocks (opening, 4 chapters, closing, refs; 5.0 s cards) plus real graphics (fine maths 363.8-366.0, timelines 412.5-415.5, 439.9-442.8) and a 0.43 s fade at 465.0. No burned-in marks seen at sheet scale. Unchanged known cosmetics: cropped C-SPAN cards (D2), left-edge line on cropped hearing shots (D3). Note: the long's Timberlake quote card runs about 4.5 s (465-469.5); the 3 s still rule is for Shorts, disclosed in v2. |
| 6 | SCRIPT-V1.md consistent with voiced audio | PASS. Word-level diff of script vs Whisper transcript: only differences are numerals written as words vs digits, section tags, and the real-archive audio clips (JANET1, HEAR1-3, COURT1), which are listed as placeholders in the script but are transcribed in the audio. No narrated sentence differs. 1,055 narrated words as stated. |

## Still open (human listen)
- 2:17 "Reliant Stadium" (ASR: "Reliance"), 4:04 "Damita Jo" (ASR: "Demita Joe"), 3:56-4:02 Viacom "owns CBS and MTV" (ASR hears "owns"; script says "owned"). If the audio says "owns" in present tense it is wrong: re-voice that sentence. Whisper has heard "owns" twice (v2 and v3) so treat this as a likely real defect.

## Fix list
1. Clean the Houston mask (long 2:12.5-2:15).
2. Listen-check, and likely re-voice, the Viacom "owned" sentence (3:56-4:02); confirm "Reliant" and "Damita Jo".
