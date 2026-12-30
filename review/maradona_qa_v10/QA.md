# QA: Maradona long v10 and Short A v9, 30 Dec 2026 (commit 2e11bcf; prior QA dc46bd6)
Method: ffprobe, full decode, ebur128 with true peak, contact sheet every 3 s over the whole long (161 frames, all viewed), 1.5 fps sheets over the hook, the first-goal run and the Lineker goal, full-width frames at corner/bug spots (0:06, 3:29-3:32, 4:40, 4:46, 5:39, 5:54, 6:08, 6:10, 7:04, 2:00, 2:20), faster-whisper (base.en, segment times +-1 s) transcript against the ledger, Short at 2 fps, closing card compared to assets/templates/SHORTS_CLOSING_CARD_TEMPLATE_OWNER_2026-12-30.png. Not done: listening pass; no Content ID access. Frame samples deleted. Nothing uploaded.

## VERDICT
- LONG v10: FIX FIRST (two small items, runtime and audio unchanged). All v9 failures are fixed, no new third-party mark found. Blockers: (1) a 1.5 s source glitch (3D wipe panels with garbled red/white block) inside the Lineker-goal clip at about 5:32.4-5:34.0; (2) DESCRIPTION CREDITS still say "Cards made by the channel show facts for which no footage was found", which is false in v10 (no such cards). Strict visual match is about 68%, still just under 70%: waiver W1 needed. After the two fixes a PRIVATE claim-test upload is fine.
- SHORT A v9: PASS.

## 1. Previous failures
| Item | Result |
|---|---|
| VHM web watermark + ATC logo (4:43-4:51, 6:09) | FIXED. 4:38-4:51 is now FIFA TV M18 clean; 6:06-6:13 is NOS replay; no watermark anywhere |
| BBC ARG-ENG score bug (hook, 3:27-3:39, 5:26-5:36, 7:00-7:07) | FIXED in long (hook frames 0:05-0:11, 3:27-3:32, 5:27-5:33, 7:04 all clean) and in the Short |
| BBC final corner mark 5:39-5:57 | FIXED (frames 5:39, 5:54 clean, black pillar bars only) |
| NOS "R" corner logo / NOS bug on replays | FIXED (3:48-4:00, 6:06-6:10 clean) |
| Line-up graphics 2:54-2:58 and 3:12 | FIXED, none |
| Ghost panels at 6:06 and crossfade rectangle 5:28.5 | 6:06 and 5:28.5 FIXED. NEW instance of the same kind at 5:32.4-5:34 (see item 2) |
| Purple cast on childhood footage 0:39-0:44, 1:03 | FIXED, neutral grey. A mild magenta tint remains on the RTVE 1982 interview (0:54-1:00, 2:30) and on one 7:12 shot; skin tones look pink but acceptable |

## 2. Mismatches, new defects
| Film time | Line (transcript) | Picture now | Grade |
|---|---|---|---|
| 2:19-2:29 | defeat brought down junta; Alfonsin; democracy | Argentine crowd pictures, then a dissolve into the 1982 interview | RELATED only. Caution: 2:20 frame shows the 1986 trophy crowd with a German flag, so a viewer may read it as 1986; no Alfonsin footage exists. Acceptable if description wording is fixed (see 5), better if the German-flag shot (about 2:19-2:21) is swapped for the 2:24/2:36 crowd |
| 6:06-6:13 | VAR first used 2018 | clean wide replays of the first goal | OK (related, on topic) |
| 6:51-6:57 | August 2005 own TV show | Castro / TV-show walk | OK-related; 6:54-6:57 is a tight close-up of a green sleeve, weak but harmless |
| 6:57-7:00 | Shilton called apology too little | wide replay with England goalkeeper visible only at 6:57, then England player and referee at 7:00 | RELATED, not misleading |
| 7:16-7:21 | Maradona died, age 60 | older Maradona with Messi (2010), Maradona in sunglasses | OK-related |
| Timing | Lineker header: line 5:26.7-5:30.7, header about 5:31 (about 1 s late, OK); second goal: ball in net about 4:32.7 vs "scored" at about 4:32.5-4:33 (OK) | | PASS |
NEW DEFECT (not third-party mark, source artefact): 5:32.4-5:34.0, BBC replay DVE panels (a shrunk picture box with garbled red/white band floating over the pitch) in the Lineker-goal clip. Visible at 332.6, 332.9, 333.2, 333.5 s. FIX: shift the BBLIN window (cut 1.5 s from the tail of S17 and extend with a clean BBLIN second, or hold BBFIN 5:34 earlier by 1.5 s); same total length so audio/chapters unchanged.
No other new mismatch, no new mark, no ghost panels elsewhere (all 161 frames checked). Stadium boards are in-scene (as before).

## 3. Goals
PASS. Hook 0:05-0:11: build-up, handball jump about 0:06, ball in net, no bug. First goal 3:15-3:28 on the "Maradona and Shilton went up together" line (ball in net about 3:24.6) and replays 3:33-3:45. Second goal run 4:16 (centre circle) to net about 4:32.7, FIFA replay 4:38-4:51; narration "scored" lands within 0.5 s of the net. Lineker goal at 5:30-5:32 (box melee) with the glitch above.

## 4. Honest strict visual match
Picture time 433.9 s (cards excluded). Strict MATCH about 295 s = about 68% (v9: 63%; builder: about 70%). Mismatch about 0-1% (nothing misleading remains). Partial/related about 128 s, listed: 1:03-1:21 portraits under "juniors/Boca/Barcelona" (about 18 s), 2:07-2:29 war generic then crowd (about 22 s), 2:36-2:48 crowds/Thatcher under 1982 World Cup and 1990 relations (12 s), 2:53-3:15 pre-match crowds under referee/Shilton/group lines (22 s), 5:43-5:57 trophy under "president of Mexico/Burruchaga" (about 8 s), 6:51-7:00 (9 s), 7:00-7:21 referee/celebration under shirt gift/auction/death (21 s), 7:26-7:39 England staff under "officials saw no handball" (12.6 s), Lineker header about 1 s late (about 3 s). Only-"related real picture" substitutes: S07c 2:19-2:29 (and its German-flag frame), 6:54-6:57 sleeve, 6:57-7:00, 7:16-7:21 Maradona/Messi, 7:26-7:39 England staff, 3:09 Argentine defenders pointing under the Shilton height line. Verdict: still below 70% by 2 points, so W1 is needed, but there is no wrong picture.

## 5. DESCRIPTION, TITLE
- Length 4641 chars (limit 5000): PASS. Hashtags 10, includes #lakstruestory: PASS.
- TITLE.txt = "Diego Maradona : The Hand Of God": PASS.
- Chapters 0:00, 0:34, 1:41, 2:49, 6:01, 7:39 = real card edges (33.8, 101.2, 168.6, 361.2, 458.9 s): PASS.
- First line = opening-card warning: PASS.
- Sources match ledger: PASS. All 20 ledger codes map to a listed item; VHM web video still used (3:39-4:04) so its mention is right; VHM2 not used and not claimed.
- FIX 1: last credits paragraph says "Cards made by the channel show facts for which no footage was found." False. Delete that sentence.
- FIX 2 (wording): "shows a related real picture of the period" for the democracy line; the shot includes 1986 crowds. Change to "related real pictures of Argentine crowds".
- Everything else factual per transcript (51st minute, four minutes later, 2-1, 2000/2005 statements, Sotheby's May 2022).
- Refs cards (refs1 and refs2 pngs and film frames 7:45-8:00): list BBC, FIFA TV, BBC Archive Lineker, BBC studio, Victor Hugo Morales radio and Argentine TV video, NOS, RTVE, Badia y Cia, FIFA gala, Falklands films, plus FourFourTwo, MercoPress, Sotheby's, Yo soy el Diego: exactly the film's sources, no photographs: PASS.

## 6. Technical (long)
| Item | Result |
|---|---|
| Decode | PASS, zero errors; h264 1920x1080 30 fps + aac (extra data stream is harmless) |
| Runtime | PASS, 481.9 s = 8:01.9 |
| Loudness / TP | PASS, -16.0 LUFS, LRA 6.7, true peak -5.2 dBFS (limit -1.5) |
| Cards 5.0 s | PASS: open 0-5, ch1 33.8-38.8, ch2 101.2-106.2, ch3 168.6-173.6, ch4 361.2-366.2, closing 458.9-463.9, refs 463.9-481.9 (2 x 9 s) |
| Stills | PASS, 0% (no still rows) |
| Ledger | 84 rows reproduce; spot checks right (hook BBG1 33, first goal NLIFE 82, NGOAL 21.6) |

## 7. Claim-risk map (NOTES.md)
Matches the film. Recomputed: BBG1 24.5 (hook 6 + CALL1 11.5 + S20bn 7), VHM1 12.9, NHAND 18.9, NGOAL 22.6, M18 12.8, BBLIN 9.7, BBFIN 25.0, NOS-biography goal about 12.3 = about 139 s of 1986 match feed (map says about 140). One correction: classify NHAND S16b 6:06-6:13 (first-goal replays) as HIGH-MED, not MED. Others agree. Expect audio claims on the BBC commentary (4:32-4:38, 5:43-5:49) and the Lineker interview audio 4:51-5:26.

## 8. Short A v9 (25.14 s, 1080x1920): PASS
Length 25.14 s (<= 30). Decode clean. -16.1 LUFS, TP -4.8 dBFS (<= -2.0). Hook = goal footage from frame 0 (build-up, handball jump about 1.0 s, ball in net about 3.5 s), no score bug, no watermark, no corner mark. First caption "The goal was with" at 0.00 s (translation of the radio call); narration starts 5.1 s with captions on it within 0.3 s. No opening card. Footer "A TRUE STORY / Diego Maradona : The Hand Of God" on narrated frames. Closing card about 3.2-3.4 s from about 21.8 s: title, gold rule, LTS icon, "Watch the full video at our channel", nothing else; layout matches the owner template. Spoken closing line heard 21.9-23.7 inside the card. Title identical to the long. Claim: about 9 s BBC goal feed (HIGH-MED) plus 4.4 s pre-match; Falklands LOW.

## Waivers needing the owner
- W1 strict visual match about 68% (under 70%); no wrong pictures remain, 128 s partial/related. Includes the democracy line shown with crowd pictures only (no Alfonsin footage exists).
- W2 claim risk of about 139 s of 1986 match feed (goal footage is the hook; accepted 14:37). Private claim-test first.
- Producer actions before the private upload: remove the 5:32.4-5:34 glitch; delete the false "Cards made by the channel" sentence and reword the democracy line in the description; optionally swap the German-flag shot at about 2:19-2:21.
