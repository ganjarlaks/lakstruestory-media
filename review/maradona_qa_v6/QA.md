# QA: Maradona long v6 ("Diego Maradona : The Hand Of God"), 29 Dec 2026
File: review/maradona_long_v6/maradona_long_v6_1080p.mp4. Method: ffprobe, full decode, ebur128, contact sheets every 3 s over the whole film (6 sheets), full-res frames at 4:06, 6:40, ledger and script read, v3 ledger compared. Frame samples deleted afterwards. Not done: listening pass, and no access to FIFA's compilations, so claim risk below is judged, not verified.

## VERDICT: FIX FIRST (not ready for owner as a replacement)
Technically clean, but (1) visual match is 40.0% strict vs the 70% rule (FAIL), (2) the v3 hook window 0:07-0:48 still shows footage of the same BBC broadcast (pre-match instead of G1) under the same BBC commentary, so a repeat FIFA visual claim there is plausible, (3) about 55 s of 1986 match action from another match (Maradona v Korea, laSexta "Heroes") sit exactly where v3 had the "Best Celebrations" claim (4:28-4:58) and in two more places, (4) source broadcast graphics/bugs remain, (5) closing/refs card timings and refs readability.

## Item table
| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Clean decode | PASS | full ffmpeg decode, no errors; h264 1920x1080 30 fps + aac |
| 2 | Video/audio duration | PASS | both 497.600 s (8:17.6) |
| 3 | Length 8:00-9:00 | PASS | 8:17.6 |
| 4 | Loudness -16 +-0.5, TP <= -1.5 | PASS | -16.0 LUFS integrated, LRA 6.1, TP -5.6 dBFS |
| 5 | No burned-in source/credit tags added by us | PASS | no photo/source credit text on any sampled frame |
| 6 | No third-party logos/captions/watermarks in picture | FAIL (minor-medium) | source broadcast graphics remain: BBC line-up cards "ARGENTINA / L. ISLAS, N. CLAUSEN..." with portrait (3:30-3:38, 4:03), "B. ULLOA COSTA RICA" linesman card (6:12), "10 G. LINEKER" strap (5:48-5:51), and a striped broadcaster bug top-right on the Robson/Keegan BBC studio clips (about 6:36-6:57, 7:30-7:56). The 6:12 card also shows a Costa Rican linesman under a sentence about the final: wrong. Crop or cut away. |
| 7 | "another match" labels | PASS (with note) | 4 shots (3:24, 4:06, 4:18, 4:33-4:42, 4:12-ish; plus 4:05-5:00 label repeats), plain black-box text top-left "Maradona, 1986 World Cup (another match)": a minimal honest label where picture and audio do not match, allowed. Note it is small in thumbnails and the label is not on every other-match shot (4:21, 4:24, 4:45-5:00 unlabelled), so be consistent: label all or none. It only says "another match" for HER shots, not for the BBC pre-match pictures that are also not the moment. |
| 8 | Opening card 5.0 s | PASS | 0.0-5.0, warning text present |
| 9 | Chapter cards 5.0 s x4 | PASS | ch1 46.6, ch2 114.0, ch3 171.7, ch4 383.4 (ledger and frames) |
| 10 | Closing card 5.0 s | FAIL (strict, low) | 7.0 s (481.6-488.6). Rule is 5.0 s. The spoken closing line is 5.2 s, so exactly 5.0 cannot carry it; owner call: waive, or trim to 5.0 and move the line over the last picture. |
| 11 | References card | PASS on content / FAIL on readability | lists BBC (WCC, archive, studio), radio call, NOS, RTVE, Badia, FIFA gala, laSexta, Falklands films, photographers, FourFourTwo, Sotheby's, autobiography. Third Falklands film not named separately. 9.0 s with 14 lines of about 9 px text: not readable on screen. Description has the full list, so either widen to two cards or accept. |
| 12 | Chapters in description vs cards | PASS | 0:47 (46.6), 1:54 (114.0), 2:52 (171.7), 6:23 (383.4), 8:02 (481.6): all within 1 s. "0:00 Opening" present. |
| 13 | Stills <= 10% | PASS | 7.2% (36.0 s). Sampling: stills seen at 1:33, 1:39, 1:42, 5:03-5:06, 5:54-6:09, matches the ledger sum 2.5+2.5+3.4+3.4+5.1+3.5+3.6+6+6 = 36.0 s |
| 14 | Graphics only where nothing real exists | PASS | 2.8% (13.9 s): VAR card (6:28) and 2015 dates card (7:21-7:30). Cards total with opening/chapters/closing/refs = 11% of runtime. |
| 15 | Visual match to narration (real footage >= 70% exact) | FAIL | Honest numbers (builder's own, my sampling agrees, if anything generous): 40.0% exact, 43.2% same match/period but not the moment, 16.8% other (stills/cards/dates). Chapter 3 (the match) is the weak part: no handball, no Shilton/Hodge/Lineker/linesman picture; hook and 0:23-0:46 are pre-kick-off crowd under sentences about the goal/the record; the second-goal run (4:06-5:00) is Maradona v Korea. "Moving real footage 83.2%" is not the rule: the rule is match to the sentence. Does NOT pass 70%. |
| 16 | Sources >= 20 where reachable | PASS on listed items / FAIL on distinct originators | description lists 23 items (12 archive.org items, 8 photos, 2 articles, 1 book). Distinct originators about 15: BBC (3 items), Argentine radio, NOS (2), RTVE, Badia y Cia/Argentine TV, FIFA gala, laSexta, 3 Falklands films (producers not named: 2-3), El Gráfico/Fumagalli, Chprintzer, 2-3 Commons uploaders for the Napoli/Platini/Boca/Rummenigge photos, FourFourTwo, Sotheby's, Maradona's book. No fabricated entries; but 3 BBC items and 8 photos from about 4 originators inflate the count. Say "23 items from about 15 originators" if reported. |
| 17 | >= 4 real-sound moments | PASS | POOR (RTVE), BOY (NOS), CALL1 (radio call), LINEK, ROBSON, KEEGAN, plus BBC commentary under hook, G2LIVE and TROPHY: 9 |
| 18 | Description order and limits | PASS | warning, summary, chapters, sources, credits, hashtags; 4,985 bytes (<= 5,000; fewer characters); 10 hashtags incl. #lakstruestory |
| 19 | Title Case "Name : Subtitle" | PASS | "Diego Maradona : The Hand Of God" (approved title; "Of" capitalised as in the approved text) |
| 20 | Truthful music/photo credits | PASS | Rising Tide, Kevin MacLeod, CC BY 4.0 text complete; photos credited to El Gráfico/Fumagalli/Chprintzer as on Commons; "no licence is claimed for broadcast material" honest. Caveat: Commons "public domain" for El Gráfico scans is an uploader assertion. |
| 21 | Contested claims as what the record shows | PASS | handball, Bin Nasser/FIFA instructions, Maradona's 1986/2000/2005 statements, "symbolic revenge" are all attributed |
| 22 | Fact accuracy of script | PASS (checked from knowledge, not re-fetched) | dates, 74 days, 323 Belgrano, 649/255 dead, 51st/55th minute, 81st Lineker, 3-2 final, Goal of the Century 2002, Sotheby's 4 May 2022, death 25 Nov 2020: consistent with the record. Shilton "rejected the apology, too late": verify wording before upload. |
| 23 | Graphic card: VAR 2018 | PASS (fix wording) | VAR first used at a World Cup in 2018 (Russia): correct. "Review of clear errors on goals" is too narrow: VAR covers goals, penalties, direct red cards and mistaken identity. Change to "Review of clear errors in key decisions". |
| 24 | Graphic card: 2015 shirt gift, Tunisia | OPEN | card lists "2015 Visits referee Ali Bin Nasser in Tunisia" (shirt gift is in the narration S20b). Matches the FourFourTwo/Bin Nasser account as cited; I could not re-fetch the page, so confirm the year against FourFourTwo before upload. |
| 25 | Opening warning vs description | FAIL (trivial) | card says "a funeral", description says "news reports on Maradona's death". Make them identical. |

## KEY RISK: FIFA visual claims, window audit (v6 vs the v3 claimed windows)
v3 claimed windows and what v6 shows at the same times:
- 0:07-0:48 (v3 was BBC G1 match footage): v6 shows BBC PRE-MATCH footage from the same BBC broadcast (teams walking out, line-up on the pitch, Azteca crowd, 0:06-0:46) under the same BBC commentary audio. Pictures are different segments but are the same world-feed pre-match sequence the FIFA "Argentina 2-1 England" video very likely opens with. RISK HIGH. No match action, but a visual-claim repeat is quite possible.
- 3:06-3:52 (v3 BBG1/NHAND/radio-call pictures): v6 shows BBPRE pitch shots (3:06-3:21), HER Maradona v Korea clips with the radio call (3:24-3:27), BBC line-up graphics (3:30-3:38), Azteca fans (3:39-3:52). The BBPRE 3:09 shot contains match-style action (player falling in front of stands): confirm what it is. RISK MEDIUM (BBPRE, HER).
- 4:12-4:17 and 4:28-4:58: v6 shows HER/laSexta footage of Maradona v Korea 1986 (about 4:06-5:00, 55 s with the 3:24-3:27 shot), shot from broadcast/FIFA film with Budweiser/Philips boards. The v3 "Best Celebrations" claim sat on 4:28-4:58; this is 1986 World Cup match footage that FIFA also uses. RISK HIGH for a new FIFA claim, and it is also the visual-match failure (other match under the second-goal narration).
- 5:55-6:18 and 6:20-6:27: v6 shows stills (5:54-6:09) and BBPRE fans (6:12-6:21), card from 6:23. The 5:48-5:51 BBC Lineker strap shot is 4.8 s of BBC match footage; RISK MEDIUM-LOW (short, but BBC broadcast with graphics).
No BBC G1/G2/final video, no NOS handball/goal clips, no FIFA TV 2018 clip appear: confirmed by sampling.

## BBC commentary audio (about 69 s in three spans)
- Hook, 0:05-0:23 (17.5 s): the live commentary of the match opening. Audio claims on commentary are less common than visual ones, but this is the BBC broadcast itself and the picture above is also in the high-risk window. Recommend REPLACE: keep 4-6 s as the hook, or open on the radio call (already owned in v6), and drop the rest.
- Second goal, 4:34-5:03 (29.8 s): the longest span, over the other-match Korea footage. Recommend MUTE or cut to about 10 s, or replace with the Victor Hugo Morales second-goal radio call if sourceable.
- Final, 6:00-6:23 (22.8 s): BBC final commentary over two stills. Recommend cut to about 8 s (keep the Cup-lift line), narrate the rest.
If only one change is made: remove or shorten the second-goal span and its Korea footage, which is both the claim risk and the match failure. Muting the audio alone does not fix a visual claim.

## FIX LIST (priority order)
1. Replace the Maradona v Korea (HER) footage 4:06-5:00 and the 3:24-3:27 shot: use the goal still (5:03) held longer plus Maradona-only moments from non-FIFA sources (NOS 2020 reports, RTVE, Badia), or shorten chapter 3 coverage of the goal and say so. Same for 0:23-0:46 and 3:06-3:21 if the owner wants zero BBC world-feed pictures: use NOS/Falklands/Villa Fiorito/Argentina street material and photos (stills still <= 10%: room for about 7 s more).
2. Shorten the three BBC commentary spans as above.
3. Crop or avoid BBC graphics: line-up cards (3:30-4:03), Ulloa (6:12), Lineker strap (5:48), and the corner bug on Robson/Keegan (6:36-6:57, 7:30-7:56); also make the Robson/Keegan shots full-bleed like the rest (they are pillar-boxed).
4. Be consistent with the "another match" label (all other-match shots or none).
5. Closing card: trim to 5.0 s or owner waives; refs card: split in two or leave to the description (owner call).
6. VAR card wording; opening warning/description wording; name the third Falklands film in refs; confirm 2015 Tunisia year and Shilton wording.
7. Do the listening pass (not done) and re-run this QA on the fix build.
8. Upload as a new video only after the fixes; keep v3 until Studio shows no claim on the new one. Do not report 83.2% as the match figure: say 40.0% exact.
