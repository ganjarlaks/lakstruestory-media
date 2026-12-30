# QA: Maradona long v8 and Short A v6, 30 Dec 2026 (re-QA after v7 QA, 35e3ded)
Files: review/maradona_long_v8/maradona_long_v8_1080p.mp4, review/maradona_shorts_v6/maradona_SHORT_A_v6_1080x1920.mp4. Method: ffprobe, full decode, ebur128 with true peak, contact sheets every 4 s over the whole long (121 frames), Short at 1.5 fps plus 5 fps over the first caption chunks, full-res frames of all stills and the references card, ledger/script/description/notes read, Short caption timing measured by frame-diff (20 fps) against faster-whisper word times (base model, so +-0.2 s). Samples deleted afterwards. Not done: listening pass (no ears here); no access to Content ID, so claim risk is judged from pictures, not verified.

## VERDICT
LONG v8: SHIP WITH NAMED WAIVERS, as a NEW video, uploaded private/unlisted first, Studio Copyright status checked before it goes public. v8 is a real fix: the 1986 world-feed picture is down from about 170 s to 35 s, no watermarked photo remains, BBC match audio is 10.6 s. It cannot be made "clean" without losing the story, and one 10 s window is still a probable claim (4:16-4:26). No further rebuild is needed before upload; if Studio shows a claim, trim that window in Studio.
SHORT A v6: PASS. Ship as the replacement for 97vaSbf_tdM (no match footage in it).

## A. Long v8 item table
| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Clean decode | PASS | full decode, zero errors; h264 1920x1080 30 fps + aac (+ data stream) |
| 2 | Duration 8:00-9:00 | PASS | 481.900 s = 8:01.9 (1.9 s over 8:00; thin, do not trim more than 1.9 s) |
| 3 | Loudness / TP | PASS | -16.0 LUFS integrated, LRA 6.7, TP -5.2 dBFS |
| 4 | Watermarks / third-party marks | PASS | see B. No agency watermark on any still; goal photo gone entirely (no frame of it in the 121-frame sheets; ledger has no st_goal). No NOS/BBC/FIFA bug or strap in any frame. Only third-party text: Galtieri lower-third inside the Falklands film (1:36-1:40 and again in the Short), and in-stadium/ad boards (Bata, Fuji Film, Seiko, Canon, Coca-Cola, Budweiser, Opel, JVC; Commodore, OBI, AGFA on Napoli clips) |
| 5 | Cards 5.0 s | PASS | open 0.0-5.0, ch1 33.8, ch2 101.2, ch3 168.6, ch4 361.2, close1 458.9-463.9, each 5.0 s |
| 6 | Opening card = description first line | PASS | identical |
| 7 | References cards readable | PASS | two cards 9.0 s each (463.9-481.9). Full-res: 8 readable lines at about 40 px, sub-notes 30 px. Comfortable; much better than v7's 6 s |
| 8 | Chapters vs cards | PASS | 0:34, 1:41, 2:49 (card 168.6 = 2:48.6), 6:01, 7:39 all within 1 s |
| 9 | Stills <= 10% | PASS | 27.9 s = 5.8% (7 stills; ledger sum reproduces) |
| 10 | Strict visual match >= 70% | FAIL (waiver W1) | see C |
| 11 | Sources items vs originators | PASS | 22 listed items (12 moving + 6 photos + 4 articles/books) from about 16 distinct originators (BBC 1, Argentine radio 1, NOS 1, RTVE 1, Badia y Cia 1, FIFA 1, Falklands films 3, photographers/archives 3: El Gráfico, Chprintzer, Fumagalli, articles/books 4). Report "22 items, about 16 originators" |
| 12 | >= 4 real-sound moments | PASS (not listened) | HOOK (radio call), POOR, BOY, CALL1, LINEK, ROBSON, KEEGAN, plus BBC commentary G2LIVE and TROPHY = 9 |
| 13 | Description rules | PASS | 4,717 characters (limit 5,000); order warning, summary, chapters, sources, credits, hashtags last; 10 hashtags incl. #lakstruestory; title exactly "Diego Maradona : The Hand Of God" |
| 14 | BBC Archive wording (my v7 fix) | PASS, with one understatement | sources and credits now say BBC Archive interview pictures and sound, WCC items audio about 5 s each, post-match studio programme pictures. Understatement: credits say nothing about the size. By ledger the BBC-owned pictures total about 102 s (21%): BBC Archive Lineker 58 s (LINEK 35 + S16c 7.9 + S17 9.9 + CALL1 5.3), BBC studio Robson/Keegan/S18 30.8 s, post-match/retrospective 13.4 s. Builder's note says "about 70 s". Not a description defect, but the risk table must use 102 s |
| 15 | Truthful credits | PASS | says no licence is claimed, WCC items are audio only, pictures of the 1986 match limited to about 35 s from NOS 2020 (my count agrees: 34.6 s), channel cards where no footage was found |
| 16 | Spoken closing line | PASS (script) | "A handball, and a masterpiece. Both are in the record." over closing card |
| 17 | Contested claims attributed | PASS | handball, referee, FIFA instruction, Maradona 1986/2000/2005, Shilton |

### Facts check, new/changed lines
- S07c "The defeat helped bring down the military government. Raúl Alfonsín became president in December, nineteen eighty-three, and democracy returned": ACCEPTABLE. The record: after the 14 June 1982 surrender General Galtieri was removed (17 June), the junta under Bignone lifted the ban on political parties and promised elections, Alfonsín won the October 1983 election and took office 10 Dec 1983. "Helped bring down" is hedged and is the standard summary (the defeat discredited the regime and forced the return to elections). The junta did not fall in one stroke, so "helped" is right and I would not strengthen it. Optional tighter wording if a re-voice is ever needed: "The defeat discredited the military government. It promised elections, and Raúl Alfonsín became president in December, nineteen eighty-three." No change needed to ship. Picture for S07c is British troops from the Falklands film; the ledger correctly rates it partial.
- S08 first 1982 match the day before the surrender (Argentina v Belgium 13 June; surrender 14 June), Maradona 21: correct. S09 diplomatic relations restored 1990: correct. S01 now "That was the Argentine radio call of Argentina against England..." consistent with the radio audio.
- Spoken lines elsewhere unchanged from v7 (checked then).

## B. Watermark and photo audit
Full-res check of all stills: st_boca / st_barca (83 s: Barcelona v Real Madrid scan, scoreboard text inside the picture, no mark), st_cupb1 (175 s: Cup over crowd, Philips/Canon/Coca-Cola boards in the scene, no mark), st_italy (184 s: magazine scan, no mark), st_cupc1 (346 s: Cup, no mark), st_rum (351 s: no mark). The Getty-style goal photo (v5-v7, 4 uses) is gone from the ledger and from every frame sampled. PASS. Caveat: the El Gráfico scans are "public domain" on Commons by the uploader's assertion; this is unchanged from v7 and I rate it low risk.

## C. Strict visual match
Ledger sums reproduce: match 170.3 s = 35.3%, partial 220.5 s = 45.7%, cards 43.2 s, opening/chapter/closing/refs 48 s. Honest? Defensible but at the generous end. Rated "match" but really generic: S03 (first pro match, shows young Maradona, not the match), S06b (74 days, one Falklands shot), S07 (Belgrano sinking, generic ships and depth-charge shot, not the Belgrano), S07b (surrender and casualty figures over general war film), S23 (Napoli renames stadium over Napoli training). That is 30.7 s; without them the strict figure is about 140 s = 29%. Say "about 30-35% (builder 35.3%)". Verified true match: LINEK, ROBSON, KEEGAN, POOR, BOY, TROPHY, S17b, S15 (run) and S18.
Are script and pictures still honest? Yes, and better than v7. Narration no longer says anything the picture falsely shows: the first goal is an explicit card (no handball picture exists), the second goal is shown for about 10 s, partial rows are generic interviews and period films with no "this is the goal" implication, and the credits say so. One honest-presentation issue to name in the waiver: the HOOK (0:05-0:11) and CALL1 (3:27-3:48) put Argentine radio audio (Víctor Hugo Morales) over unrelated interview pictures (Badia 1987, RTVE 1982, BBC Archive, gala 2000). Captions are translated and S01 says "That was the Argentine radio call", so a viewer is told what they hear, but the pictures are not the match. Optional polish: a small on-screen tag "Argentine radio, 1986 (audio)" on the first frame of each; not required.
WAIVER W1 needed: strict visual match below 70% (about 30-35%) because no cleared picture of the 1986 match, the first goal, the referee, or the 2002 vote exists; gaps are filled by period archive, interviews, stills and channel-made cards, all labelled. (The standing SD-footage waiver 2026-12-22 covers quality, not match percentage: this needs its own owner yes.)

## D. KEY RISK: remaining segments (start times from the ledger; frames confirmed)
| Segment | Length | What is on screen | Source | Risk | Rec |
|---|---|---|---|---|---|
| 0:11-0:15.5 | 4.5 s | one wide pitch shot, no boards | NOS 2020 | LOW | keep (or swap for Badia footage, one-line change) |
| 2:56-3:01.5 | 5.4 s | wide pitch shot, 1986 | NOS 2020 | LOW-MED | keep |
| 3:08-3:11 | 3.4 s | Maradona in blue, crowd (match) | NOS 2020 | MED | keep, 3 s |
| 3:26-3:28 | 1.9 s | Maradona and linesman | NOS 2020 | LOW | keep |
| 3:48-3:52 | 3.6 s | linesman with flag | NOS 2020 | LOW-MED | keep |
| 4:14.5-4:16 | 1.5 s | Maradona arms out | NOS 2020 | LOW | keep |
| 4:16-4:26 | 10.1 s | second-goal run, Bata/Fuji/Seiko/Coca-Cola boards, same world feed as FIFA compilations | NOS 2020 | HIGH, the one probable claim | keep for the upload, replace only if Studio shows a claim (trim in Studio) |
| 5:39-5:43 | 4.1 s | Cup-kiss shot | NOS 2020 | MED-HIGH | keep; drop if claimed |
| BBC audio under G2LIVE 4:32-4:38 and TROPHY 5:43-5:49 | 5.4 s + 5.2 s | BBC commentary, picture is gala footage / Cup still | BBC WCC | LOW-MED (audio-only claims usually monetise) | keep |
| gala 2000 footage (CALL1 4.6, G2LIVE 6.4, S16 5.3, S17c 3.0, S17d 4.7, S19 7.2) | about 31 s | FIFA Player of the Century ceremony, FIFA logo on set | FIFA-produced broadcast | MED (FIFA owns it; builder left it out of the risk list) | keep, but it is the likeliest FIFA fingerprint after the 10 s run; if claimed, replace with Badia/RTVE (cleared-ish) footage |
| Napoli matches (NLIFE 47-68, NEIND 92-103), about 20 s | Commodore/OBI/AGFA boards, Serie A | NOS 2020 from Italian broadcasters | LOW-MED | keep |
| BBC Archive Lineker/BBC studio Robson, Keegan, retrospective | about 102 s | interviews and studio, our caption only | BBC Archive / BBC | LOW-MED (BBC Archive posted the Lineker interview itself; BBC Studios usually monetises) | keep |
| Falklands films (about 120 s), Badia 1987, RTVE 1982 | | period film and interviews | various archive | LOW | keep |
World-feed total 34.6 s (7.3%), matches the builder. Together with the gala and BBC audio the exposure is "tracked but probably not blocked" except 4:16-4:26. The old long was blocked by a 'Legendary Maradona Show' compilation match and a celebrations compilation; v8 has no 4 s+ continuous run of the first goal, the celebration, or the Cup lift beyond the 10 s run and the 4 s Cup kiss.

## E. Overall recommendation (long)
Upload as a NEW video now, private/unlisted first; do not schedule public until the owner has seen Studio's Copyright tab (within an hour of upload). Keep v3 up until then. Named waivers for the owner:
- W1 strict visual match about 30-35% (below 70%), no cleared match picture exists.
- W2 residual claim risk: 10 s second-goal run, 4 s Cup kiss, about 31 s FIFA gala footage, BBC pictures about 102 s plus BBC audio 10.6 s; if Studio flags a claim the fix is a Studio trim of the named window.
- W3 Wikimedia public-domain status of the El Gráfico scans rests on the uploader's assertion.
- W4 radio audio over interview pictures at HOOK and CALL1 (labelled in the narration and captions only).
If the owner will not accept W2: replace 4:16-4:26 with the gala/Badia footage and cut S15/S15b to the narration without footage; this fails nothing more (visual match already waived) but cuts about 1:00 of runtime? No: replacing picture only keeps the runtime. It is a 30-minute rebuild; I would not hold the upload for it.

## F. Short A v6 (27.14 s, 1080x1920)
| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Decode | PASS | zero errors; h264 1080x1920 30 fps + aac |
| 2 | Length <= 30 s | PASS | 27.14 s |
| 3 | Loudness / TP | PASS | -16.1 LUFS, TP -4.8 dBFS (limit -2.0), LRA 5.7 |
| 4 | No opening card, hook at frame 0 | PASS | frame 0 is the Badia interview picture with caption "The goal was with" and the footer |
| 5 | Footer "A TRUE STORY" + title | PASS | gold "A TRUE STORY", white "Diego Maradona : The Hand Of God" on every narrated frame |
| 6 | Order | PASS | hook 0-5.2, narration to about 21.4, silent title card 21.74-23.74 (2.0 s, audio floor -33 to -37 dBFS, i.e. silent), voiced closing card 23.74-27.14 (3.4 s) |
| 7 | Closing card | PASS | title, laurel icon, "Full video at our channel", nothing else |
| 8 | Spoken closing line | PASS | whisper hears "Watch the full video at our channel" 24.09-25.5; line sits fully inside the closing card with 1.6 s of tail |
| 9 | Captions aligned to speech | PASS | measured: "The goal was" appears 5.6 s (voice "goal" 5.62; chunk starts about 0.5 s after "The" 5.10, the only late chunk), "allowed," 6.0 (6.02), "and it is" 6.4 (6.28), "now remembered as" 7.0 (6.86), "the Hand of" 8.0 (7.84), "God." 8.35 (8.36), "On the second" 13.45 (13.44), "nineteen eighty-two" 14.3 (14.28), "Argentina's military government" 15.75 (15.74), "invaded the Falkland" 17.3 (17.32), "Islands," 18.45 (18.42), "which Argentines call" 19.25 (19.22), "the Malvinas." 20.4 (20.36). Within 0.2 s except the first narration chunk. Hook captions are a translation (Spanish 'por fin con la mano...' = 'The goal was with the hand. I shout it with all my soul, but I have to tell you what I think.') and change within about 0.5 s of the Spanish phrases. No dropped or doubled words seen |
| 10 | No BBC/FIFA/match footage | PASS | pictures: Badia 1987 interview (0-5.2), Falklands films (Galtieri frame with the film's own lower-third at 9-13 s, landing craft, ships). No match picture, no stills, no gala, no BBC pictures. BBC and FIFA claim sources of 97vaSbf_tdM are absent |
| 11 | Residual risk | LOW | Argentine radio audio (rights unknown), Badia/Argentine TV 1987, Falklands films. Same sources as the long; none were claimed on the old Short |
Notes: title appears on the title card and again on the closing card (as the owner specified, 2 s apart). The narration ends mid-story at "the Malvinas" (a hook-and-bait design, fine). Not listened to.

## G. Items for the producer
1. Owner yes needed for W1-W4 before upload (title and hashtags unchanged from the files; scheduling is a separate yes).
2. Short A v6 can go to the A slot (08:00 JKT YT+TikTok) once the long is live; per the standing rule the long must be uploaded first so the closing line points to something real.
3. Builder's BBC-pictures figure (70 s) is low; use 102 s in any report.
