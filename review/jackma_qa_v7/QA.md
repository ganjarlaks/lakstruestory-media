# QA Jack Ma v7 long + Shorts v6 (30 Dec 2026; planned Sun 3 Jan 2027 08:00 JKT)
Verdict: FIX FIRST, but only one tiny fix: trim about 0.35 s off the end of the 20 Jan 2021 video-message clip (the red ring is the NOS ident animation and is still in the picture at 398.8-399.1 s; NOTES disclosure 4 says it could not be reproduced, it can, I found it). After that trim (re-mux, no other change) the package is READY FOR OWNER with four named waivers: strict real footage 59% (< 70%), the "JACK MA / FOUNDER" stage intro at the FIGHT clip start, the WSJ backdrop on the Joe Tsai shot, and the closing-card word "unseen". Shorts v6 are ready as they are.
Method: ffprobe, loudnorm (audio only), full decode of all three files, blackdetect, silencedetect, contact sheets of the long on a 6 s grid plus targeted sampling (1.5 s, 1 s, 5 fps) of Chapter 1, FIGHT, 20 Jan clip, Hangzhou clip; 14-18 frames per Short; ledger, NOTES, DESCRIPTIONs read; 3 source URLs fetched (HTTP 200). Not human-listened; narration text is not in the package. Frame timestamps +-1-3 s unless stated. Frame samples deleted after.

## Technical
| Item | Result |
|---|---|
| Long v/a duration | PASS 490.533 / 490.533 s, 1920x1080, 30 fps |
| Full decode | PASS clean (long, A, B) |
| Loudness | PASS long -16.07 LUFS / TP -5.59; A -16.21 / -4.33; B -16.29 / -4.71 (all within +-0.5, TP <= -1.5) |
| Length | PASS long 8:10 (8:00-9:00); A 26.97 s; B 23.60 s (<= 30 s) |
| A/V durations | PASS A 26.967/26.960, B 23.600/23.600 |
| Cards 5.0 s | PASS ch cards 38.57-43.40, 161.8-166.63, 253.93-258.77, 336.0-340.83 (4.83 s black plus fades = 5.0 s by ledger); opening 0-5; close 7.0 s, refs 9.0 s |
| Chapters vs description | PASS 0:38, 2:41, 4:13, 5:36, 7:54 match card times |
| Stills cap | PASS but at the limit: photos 18.4 s + document stills 28.3 s = 46.7 s = 9.52% (cap 10% = 49.05 s). I re-added the ledger rows myself, same figure. Any added still pushes it over; the ring trim does not change it |
| Description | PASS order warning, summary, chapters, sources, credits, hashtags; 4025 chars (< 5000); 9 hashtags incl. #lakstruestory; title Title Case, same on Shorts |
| Placeholders | PASS none |

## v6 fail items, one by one
| # | v6 item | v7 status |
|---|---|---|
| 1 | Strict real footage | STILL BELOW 70%; builder's 59% looks honest, see below. Needs owner waiver |
| 2 | Third-party marks | MOSTLY FIXED, one new find: BBC graphic, Microsoft page, Chinese captions (now blurred), red Bloomberg wipe: all gone. Red ring NOT gone (see below). FOUNDER, WSJ, Yungu: judgements below |
| 3 | Sources 21 | PASS, verified, not padded |
| 4 | Chapter 1 visual match | PARTIAL. BBC/Surface mismatch frames gone; exam line is now Ma's own telling (CGI 2015) plus Davos 2017; real team photo kept. Residual: about 5 s of a blue stage-hologram frame (NOS clip, about 0:57-1:02) sits under "over 30 jobs, all rejected", which v6 QA asked to replace; the ledger row S03.0 calls it "Davos" which is not what is on screen. KFC story (18 s real sound) is a static wide of the 2018 Davos panel: it is his own telling, acceptable. Overall acceptable with the hologram as a minor named residual |
| 5 | Refs card and description | PASS. Card lists the 3 Commons photos with authors and licences, CGI, the draft-rules notice, "Davos, 2017 and January 2018 (via NOS)", Kevin MacLeod "Dark Fog" CC BY 4.0. Description has the music Source URL, the MacLeod credit, the Kyiv forum note, "2017 and 2018 (via NOS)" |
| 6 | Short A credits and black gap | PASS. Footage line now Bloomberg + NOS only, matching the picture (Bloomberg anchor and 2017 interview, NOS Bund and correspondent). No black detected; frame at 22 s has picture; 0.35 s silence at 15.6 s remains (natural pause, fine) |
| 7 | Short B | PASS. Blurry frame gone (frame 2 is a sharp Bloomberg Ma shot), no document crop, no stills, ends on "almost three months" then the card; "no public appearance" wording used |

## 1. Strict real footage (verification of 59%)
- Arithmetic checks: real-sound clips 141.1 s (HOOK, KFC, DBANK, SUMMIT, FIGHT, LIFE, SPOT: Ma speaking, all strict) plus narrated moving blocks 261.7 s = 402.8 s = 82.1% moving real. Taking 59% of 490.5 s = 289.4 s, so the builder removed about 113 s of narrated stand-ins.
- Independent sampling of the ledger rows by what is on screen: NOS Beijing correspondent at night (about 8 uses, 25 s), NOS and Bloomberg analysts under "state control" and "regulation" (about 26 s), Ant mascot, Ant building B-roll, Alibaba gate/logo under "no role", Joe Tsai under the last line, the guitar archive piece under "a talent show", the hologram frame, Reuters press-conference under "business school role", part of the Ant/Alibaba reception B-roll under "2019 handover". Adding these gives 105-120 s. My count lands at 57-61%. So 59% is honest, not inflated; I would not call it conservative beyond a point or two.
- Why it cannot reach 70%: the story is about a man who disappeared and documents; there is almost no footage of the events named (summons, suspension, penalty) and Bloomberg is already saturated. Reaching 70% would need another 55 s of matching footage. Padding with more stand-ins would be dishonest.
- Recommendation: owner waiver is a fair call for this film (82% real moving footage, 7% documents shown as documents, 9.5% stills, 0 s motion graphics). Waiver wording for the owner: "strict matched footage 59%, below 70%, accepted because no footage of the regulatory events exists on reachable sources."

## 2. Third-party marks
- FIXED (all sampled): BBC explainer graphic, Microsoft Surface page, red Bloomberg wipe bars, FILE tag, Bloomberg/NOS/Reuters logos, Dutch subtitles. The burned Chinese captions on the Hangzhou clip are now blurred in every use (checked at 1.5 s grid, 433-455 s; also the 417 s and S19 uses). The blur shows as gray smears and a leftover "!" beside the lower caption on one shot (about 7:23). It is visibly a patch, but it hides third-party text; acceptable.
- NOT FIXED: red ring. At 398.83-399.13 s (9 frames, last frames of the 20 Jan 2021 clip, then the Alibaba sign), a red O grows from the Ma's collar to about 130 px. It is the NOS ident animation, the same mark the builder says is "cropped in the corner". NOTES disclosure 4 is wrong: the scan range 392-398 simply ended before it. Fix: cut the clip about 0.35 s earlier (drop the last 10 frames, close with the next shot); audio is narration over music at that point so nothing locked. Re-check 398-400 s after.
- "JACK MA / FOUNDER" at the FIGHT clip start (233-239 s): bigger than a fragment. The first about 5 s show the event's own ink-wash stage intro screen ("JACK MA, FOUNDER & EXECUTIVE CHAIRMAN, ALIBABA GROUP") with Ma tiny on stage, the caption starting under it, then the Kyiv forum shot. It is the organizer's stage video, in frame, naming Ma himself, no broadcaster mark, no third-party logo. Judgement: ACCEPTABLE as a set element, waivable; it cannot be cropped without breaking the locked audio. Weak picture (first 3 s are mostly empty ink animation). If the owner dislikes it, the only clean fix is a short real-sound-in-place edit of the clip in/out (drop the first ~4 s and the audio words "I'm probably famous in China..." would need to be re-timed), not a crop. Not a blocker.
- WSJ backdrop behind Joe Tsai (S20b, about 7:50): in-frame conference set signage, no overlay, disclosed in NOTES. ACCEPTABLE. Other set signage (WEF, Kyiv forum, Bund Summit) same class.
- "Hangzhou Yungu School" watermark: I did not see it in 14 sampled frames; it is either blurred with the captions or in a corner not visible at this scale. Even if present it is the school's own mark on the school's own place, no commercial third party. ACCEPTABLE, no crop needed.

## 3. Sources (21 by my method)
10 moving (Bloomberg Apr 2021/2017 interview, Reuters Jul 2020, Reuters Mar 2023, NOS "Waar is Jack Ma", NOS Achtuurjournaal, NOS 20 Jan 2021, BBC 2014 team photo, WEF Davos 2017 (+2018 via NOS), CGI 2015, Israel GPO 2017) + 8 documents (CSRC 2 Nov, CBIRC/PBOC draft rules 2 Nov, CSRC Q&A 5 Nov, SSE 3 Nov, Ant prospectus, Ant offering notice, SAMR 10 Apr 2021, PBOC/SAFE Q&A 12 Apr 2021) + 3 Commons photos = 21. Each document and each clip appears on screen (ledger plus samples: draft-rules notice seen at about 4:24, CGI at about 0:50). Spot-fetched CGI, PBOC notice and Reuters 2020 URLs: all 200. Caveats: the BBC item is a photo used as a still, and the prospectus and offering notice are two documents from the same filing set; if one merges them, it is 20. Still reaches the target. Not padded.

## 4. Facts: closing card "unseen for almost three months"
- Claim check: last public appearance 24 Oct 2020 (Bund Summit); reappearance 20 Jan 2021 (video message to rural teachers) = 88 days, which is "almost three months". The "no public appearance" version is correct. Description and both Shorts use it.
- "Unseen" is stronger than the record. Around that time there were unconfirmed reports and denials about where he was (he was said to be in Hangzhou or abroad; Alibaba said he was fine and busy), and he did a private-life existence, so "unseen" means "not seen publicly". The card is not false as a headline, because everyday "unseen" = "not seen in public", but it is less precise than the description. Judgement: ACCEPTABLE as a named waiver (locked TTS line). If the owner wants zero risk, re-voice the line as "He made no public appearance for almost three months" (card and TTS together, about 2 s of audio, a re-voice in Chatterbox plus re-time). I would leave it for this video and use "no public appearance" in the title card of future ones.
- "The biggest IPO in history never happened": ACCEPTABLE (halted 3 Nov before 5 Nov listing, about USD 34 bn, would have exceeded Saudi Aramco's 2019 raise). "Ten days after" the speech (24 Oct to 3 Nov) correct. Contested reasons are framed as what the record shows. Summons 2 Nov four regulators, two Ant executives: consistent with sources.
- Short A hook "ten days after" and B "Weeks later": both consistent.

## Shorts v6
| Item | A (26.97 s) | B (23.60 s) |
|---|---|---|
| Rules | PASS no opening card, hook frame 0 (2017 quote, yellow "regulators"), footer "A TRUE STORY" + title on every pre-card frame, full-width crop, no marks | PASS hook "The biggest IPO in history never happened." yellow IPO/never, footer, no marks |
| Closing | PASS 3.4 s card (title, icon, "Watch the full video at our channel"), voice about 0.4 s into the card region; silence 23.21-23.62 s in B is the pre-card pause (also the voiced line follows) | PASS same |
| Engaging | YES. Cuts about every 1.5-3 s, closes on "almost three months" with the NOS correspondent | YES now. Moving footage throughout, hook closes on "almost three months", no stills or documents |
| Description | PASS footage credits Bloomberg + NOS match the picture; music credit with Source URL; 7 hashtags incl. #lakstruestory | PASS |
Notes (not fixes): both cards say "Watch the full video at our channel" (owner's voiced line) not template's "Full video at our channel", owner version wins. B shows a brief cross-dissolve double face at about 20 s (A) between two Ma shots; fine.

## Fix list
1. REQUIRED: trim the red ring (398.8-399.1 s) out; re-check 398-400 s; update NOTES disclosure 4. Long loudness, duration, chapter times are unaffected if the trim is replaced by the next block starting earlier (do not shift later chapter cards, which are 38 s+ after the trim point: cards 5.0 s at 336.0 are before it, close at 474.5 after, so keep total length by holding the clip to its last clean frame or cut the 0.3 s and re-time the Alibaba sign block; re-verify 7:54 closing time and refs time).
2. Recommended, owner waivers to state in the owner message: strict footage 59% (< 70%), FIGHT-clip stage intro, WSJ backdrop, blurred-caption patches on the Hangzhou clip, "unseen" on the closing card, stills at 9.52% (near cap), residual hologram frame in Chapter 1.
3. Optional: ledger S03.0 row says Davos but the frame is a stage hologram; correct the ledger text.
Nothing is scheduled; the owner's explicit yes on title, hashtags and time is still required.
