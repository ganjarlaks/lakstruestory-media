# QA: Kobe, Maradona, St. Helens extra Shorts v1 (B 08:00, D 01:00 next day), 31 Dec 2026

Read-only review of review/kobe_shorts_extra_v1 (4a9f9f4), review/maradona_shorts_extra_v1 (f2dd65b), review/sthelens_shorts_extra_v1 (b3fa4a8).

## Verdicts
| Short | Verdict |
|---|---|
| Kobe B (Black Mamba, 8 and 24) | FIX FIRST |
| Kobe D (NTSB finding) | PASS after description-only edits |
| Maradona B (Falklands) | PASS (two notes) |
| Maradona D (Fiorito to 1986 captaincy) | FIX FIRST (small: one shot) |
| St. Helens B (Truman before the mountain) | PASS (one optional swap) |
| St. Helens D (ash and the Columbia) | PASS |

## Technical, all six (measured)
- 1080x1920, 30 fps, h264/aac. Durations: Kobe B 18.00, Kobe D 23.40, Maradona B 26.25, Maradona D 28.48, St. Helens B 28.10, St. Helens D 22.60 s. All <= 30.
- Loudness (ebur128): -16.0, -16.0, -16.1, -16.0, -16.1, -16.1 LUFS. Sample peak -5.0, -4.9, -5.6, -5.6, -5.4, -5.2 dBFS (true peak is at most about 1 dB above that, so well under -2.0).
- No opening or chapter card; frame 0 is picture plus caption. Footer "A TRUE STORY" + title on every body frame. One 3.4 s closing card each (title, LTS icon, "Watch the full video at our channel"), same layout in all six. Card start: 14.6, 20.0, 22.85, 25.08, 24.7, 19.2 s.
- Spoken closing line (ASR) starts 0.3 to 0.6 s inside the card in all six, ends before the end. OK.
- Captions (contact sheet 1 fps + faster-whisper small.en word times): all six aligned within about 0.3 s, keyword highlights land on the spoken word, short gaps only at narration pauses.
- Stills: freezedetect finds no frozen picture in any body (only the closing card). No still over 3 s.
- Titles identical to the longs. Descriptions: hook paragraph, "Full video at our channel: <title>", credits/music CC BY, footage line, hashtags; 7 or 6 hashtags, #lakstruestory first, ends #Shorts. All OK.
- Git: review/maradona_long_v2..v11 (all 1080p mp4 and previews) are tracked, `git status` and `git diff HEAD` show no changes; ffprobe plays all (v11 and v10 481.9 s, v9 481.9, v8 481.9, v7 480.7, v6 497.6, v5/v4/v3 490.0). Not modified. (Untracked, unrelated: review/fdr_long_v1/DESCRIPTION.txt, TITLE.txt, __pycache__ dirs.)
- Description defect in all six: the footage line says "each shot is labelled on screen with its source" / "as labelled on screen". No on-screen source labels exist except the "NTSB board meeting, February 2021" tag in Kobe D. Reword to "sources credited here" (list them), or add labels.

## KOBE
### B: FIX FIRST
- Visual relevance (blocking): 18 s of generic NBA game footage. 0-5 s Lakers v Celtics Finals wide shot for "Black Mamba / work ethic"; 5-10 s real close-ups of Kobe in 8 and 24 (good, relevant); 10-11 s the NBA Finals broadcast opening graphic (Finals logo, Kobe with trophy); 11-15 s a Celtics TD Garden game under "retired both numbers in a single ceremony". There is no retirement-ceremony picture at all, and the Boston game contradicts the line (a ceremony was at Staples Center).
- Third-party marks: "Finals" NBA logo graphic (full-frame broadcast package element, 10-11 s) and the NBA Finals floor logo; ABC "abc Ho..." courtside board visible at 1 s; "nba.com/tickets", "celtics.com", TD Garden boards. The ABC/ESPN score bug is cropped, but the broadcast-package graphic is a burned-in network/league asset. Content-ID risk: medium to high (NBA/ABC Finals game footage), the highest of the six Shorts.
- Length: 18 s is acceptable for Shorts technically, but it is a thin, single-fact piece with weak visuals; I would not publish it as is.
- Fixes: (1) replace 0-5 s and 11-15 s with footage that matches: Kobe practising/scoring in the early (8) era and the 24 era from the same archive sources already used in the long, or the Staples Center retirement ceremony / jerseys in the rafters if the long holds any (do not use game-feed Finals footage); (2) cut the Finals graphic shot; (3) drop hashtag #ntsb from this Short (irrelevant), use e.g. #lakers; (4) description footage line (see above).
- Facts vs long and record: Black Mamba, 8 then 24, both retired in one ceremony on 18 Dec 2017: correct and consistent.

### D: PASS after description edits
- Hook frame 0 is NTSB board-meeting footage (government meeting, labelled by us). Moving footage throughout; Google Earth hills for 14-20 s are moving (not frozen). No ESPN/ABC/Law&Crime marks visible in the six frames checked at full resolution. Builder dropped the findings table: confirmed, no data graphic.
- Content-ID risk low (government meeting feed plus Google Earth terrain).
- Edits needed (description only): (1) add the crash content warning used by the existing Kobe Shorts ("This film discusses a fatal helicopter crash that killed nine people, including children. It shows no victims."); (2) credit Google Earth imagery for the terrain shot (the crop removed the on-screen attribution); (3) fix the "labelled on screen" wording; "ABC News" is no longer in the picture, remove it from the footage line.
- Facts: 9 Feb 2021, probable cause = pilot's decision to continue VFR into IMC, spatial disorientation, loss of control: correct and consistent with the long.
- Angle: NTSB finding differs from existing A (eyewitness audio and flight record) and B (Jordan at the memorial).

## MARADONA
### FIFA windows check (SHOT_LEDGER.tsv, v11)
- B = long 106.15-129.0: ledger blocks S06 (FKR 66/138/208), S06b (FKR 278), S07 (FKR 420, FK82 363). Nearest claim windows are 5-11 s and 195-244 s: clear.
- D = long 38.97-47.3 + 79.15-95.9: S02 (NLIFE 0, NEINDP 24), BOY tail, S03b (NEIND 9, NLIFE 40, 56), S04 (NLIFE 65, 72.5, NEIND 132). Claim 1 (5-11, 195-244, 256-278, 326-349, 366-373, 420-427 s) and Claim 2 (261-278, 336-349 s) are all outside both ranges. No BBFIN/BBG1/NGOAL/TROPHY blocks. PASS: no frames from claimed windows. Visually consistent: no FIFA World Feed overlays or scoreboards in any frame. Remaining in-scene sponsor boards (Danone, Immobiliare/"Building", AGFA) are stadium hoardings, not overlays; low risk. No third-party real-sound audio. Content-ID risk low to low-medium (NOS/BBC archive picture).

### B: PASS (notes)
- Moving Falklands newsreel throughout, no stills, no overlays, no data graphics. Narration: invasion, Malvinas, task force, 8,000 miles, 74 days, Belgrano, 323: consistent with the long.
- Notes: (1) Maradona is never named in speech or picture; the Short relies on the footer title and description, so the hook is a history clip, not a Maradona hook. Acceptable as a "background" angle but weak for the channel; consider a closing clause linking to the 1986 match if the long's line allows. (2) "323 men died" plays over British sailors lined on a deck with helicopters (a British ship), and "Belgrano" over a generic frigate; both are loose. If any Argentine/Belgrano shot exists in the long, swap in. (3) Add a Falklands content warning in the first line of the description (currently at the end). Angle vs existing A (goals) and B (radio call): different.

### D: FIX FIRST (small)
- 8.3-10 s: the World Cup trophy lifted by Maradona is shown under "He moved to Boca Juniors" (builder admitted). It also pre-empts the 1986 payoff, and it is a loose, misleading match. Replace with any Boca/Argentinos-era or Barcelona/Buenos Aires shot from the long's non-claimed blocks (NLIFE/NEIND/BBPRE in S03-S05), or reorder so the trophy sits under "captain of Argentina" (the final line currently uses a close-up of players, so the trophy would fit there, provided that shot is outside the claim windows; the trophy shot is NEIND 9, which is not claimed).
- Other visuals fine: Fiorito boy with 10 shirt (good), Napoli players, ball-juggling. The Barcelona line has a green pitch shot with Danone boards and a prone player; acceptable.
- Facts consistent with the long (born Oct 1960, Villa Fiorito, 1984 world-record transfer, two league titles and a UEFA Cup, 25 and captain in 1986). Angle differs from existing A and B.

## ST. HELENS
### B: PASS (one optional swap)
- Real Truman footage at frame 0 (relevant), lake and mountain, Spirit Lake lodge: relevant and moving. No marks, no data graphics, no still. Content warning present in description. Hashtags fine.
- Optional: 3.8-6.9 s shows fern close-ups under "his troop ship was torpedoed off the coast of Ireland" and calm lake water under "smuggled liquor"; weak match but neutral, and nothing better is in the long's footage. Acceptable.
- Facts consistent with the long and its "by his own telling" hedge.

### D: PASS
- Eruption column, Yakima ash fog, Ritzville truck, Spokane dust, Astoria bridge and Columbia silt, ship: all moving, relevant, no marks. Ritzville is Washington (shown under "ash fell as far as Montana"), loose but harmless. Content warning present.
- Angle differs from existing A (Truman interview) and B (Johnston and the 57).

## Fix list (priority)
1. Kobe B: re-pick footage (no Finals graphic, no game-feed Boston shots, ceremony or relevant Kobe clips), remove #ntsb.
2. Maradona D: replace the trophy shot under "Boca Juniors".
3. All six: correct the footage line in the descriptions ("labelled on screen"); Kobe D add crash warning and Google Earth credit; Maradona B move the war warning to the top.

## Round 2 (fixes eefe1ab), read-only re-check, 31 Dec 2026

| Short | Verdict |
|---|---|
| Kobe B (rebuilt) | PASS (two notes) |
| Kobe D (description) | PASS |
| Maradona D (Boca shot replaced) | PASS |
| Maradona B (description) | PASS |

- Kobe B: 25.67 s (<= 30), -16.1 LUFS. 2 fps contact sheet of the whole Short: no NBA Finals broadcast graphic, no ABC board, no TD Garden or Boston-arena shots. Picture order matches the lines: #8 Bulls v Lakers 1997 under "number eight", the 2010 clip under "switched to 24", Dec 2017 Lakers/UCLA Health press-table footage under "retired both numbers" and Kobe's own words. Captions follow the speech (keyword highlights change with each phrase, no gaps except pauses). Closing card intact. Notes (not blocking): (1) the 2010 clip still shows Celtics players in green and a small fragment of the floor logo ("Th...") at the left edge for about 2 s; it is Staples Center, not Boston, and no TBS/ESPN mark is visible; (2) the ceremony footage is a Lakers/UCLA Health sponsor backdrop with a sliver of the burned source label ("...y, December 2017") at the top edge. Both acceptable: descriptive, small, and the sponsor board is unavoidable. The "ceremony" picture is a press-table scene, not the on-court retirement, which the line "retired both numbers in a single ceremony" tolerates because the same 2017 event is shown and credited.
- Kobe D description: crash content warning present, Google Earth credited, "ABC News" removed, no "labelled on screen" wording, "Sources are credited in this description." present, #ntsb relevant here. Kobe B description: #ntsb gone, #lakers added, same sentence present.
- Maradona D: 28.48 s, -16.0 LUFS. Boca line now shows a Boca yellow-and-blue shirt scene (ledger block S03b, long 79.7 s, source NEIND 9), no trophy. All D ranges (38.97-47.3, 79.15-95.9) still lie outside the claimed windows (5-11, 195-244, 256-278, 326-349, 366-373, 420-427 s); ledger blocks S02, POOR/BOY, S03b, S04 only. Barcelona line shows a pitch with a player on the ground (loose but acceptable). Danone, Immobiliare and AGFA are stadium hoardings only.
- Maradona B description: Falklands content warning is now the second line; "Sources are credited in this description." present.
