# QA Jack Ma Shorts v7 (A 28.97 s, B 25.60 s) - 30 Dec 2026
Verdict: FIX FIRST (two fixes, both small and re-timeable without re-recording the narration: Short A hook caption, Short B "The next day" fact). Everything else passes. Caption sync of the narrated parts is good (max lag/lead about 0.2 s). The owner's original complaint is fixed for narration but NOT for the first caption of Short A.
Method: ffprobe, loudnorm, full decode, per-frame caption-change detection at 30 fps on the burned caption band (y1344-1584), ASR word timestamps from two models (faster-whisper small.en and base.en) on each file's final audio, plus multilingual small/medium (zh) on the Mandarin clip, 1.5 s contact sheets of the picture area, closing-region level windows. Not human-listened. Frame samples deleted.

## Checks
| Item | Result |
|---|---|
| Length | PASS A 28.967 s, B 25.600 s (<= 30.0); A/V 28.967/28.960 and 25.600/25.600 |
| Decode | PASS clean both |
| Loudness | PASS A -16.3 LUFS / TP -4.3; B -16.2 / TP -4.6 (target -16 +-0.5, TP <= -2.0) |
| Opening card | PASS none; hook on frame 0 (A real Ma sound, B Ant Group building + hook line) |
| Footer | PASS "A TRUE STORY" (yellow) + title, centred under the captions, all content frames |
| Title card | PASS 2.0 s: A 23.53-25.57, B 20.20-22.20; "A TRUE STORY" + exact title + yellow rule, long's styling |
| Closing card | PASS 3.4 s (A 25.57-28.97, B 22.20-25.60): title, LTS Journal icon, "Full video at our channel", nothing else. Voiced line starts 0.15 s in (A "Watch" 25.66-25.72, B 22.34-22.36), channel name not spoken |
| Closing voice level | PASS A 0.5 s windows 26.0-27.0: -18.4, -16.5, -18.4 dB (within 2 dB, no decay; last word "channel" ends about 27.5); B same pattern (-17.3 to -17.1 at the end of the line). Fraser clone per builder; not re-verified by ear |
| Title | PASS "Jack Ma : The Vanishing Billionaire" identical to the long, TITLE.txt, descriptions, footer, both cards |
| Picture/caption layout | PASS picture y0-1344 full width, black below, Poppins Bold white, no outline, yellow key words, sizes match the v5/Lennon standard |
| Max 2 caption lines | FAIL A 0.00-5.80 s: first caption is THREE lines ("We always step ahead of the regulators. We have to, otherwise we go nowhere."). All other captions 1-2 lines; B all 1-2 |
| Caption baseline | MINOR FAIL (cosmetic) in every caption that has a yellow word the words sit at different heights/sizes: "same" higher, yellow "regulators" larger and lower, "in" lower (A 7.8-8.8 s, static, not an animation); "we go nowhere" and "was due" in B 11.9 s same. Looks like a per-word size/offset override. Owner may read it as "alignment error" again |
| Third-party marks/tags | PASS no broadcaster logos, tickers, bugs or Dutch subtitles in any sampled frame (1.5 s grid, both). Ant Group signage in B is the subject itself; Chinese signage on buildings is scenery. Credits only in description |
| Descriptions | A: PASS accurate (2017 interview, speech 24 Oct 2020, halt 10 days later, 3 Nov; sources match the picture: Bloomberg anchor and 2017 interview, NOS speech and correspondent). B: see fact fix. Hashtags 8 and 7 (<= 10), #lakstruestory included; music CC BY credit and URL present |
| Short B fact | FAIL narration says "On October 24th ... Jack Ma gave a speech. The next day, the Shanghai stock exchange suspended the listing". The suspension was 3 November (the long has the 2 Nov summons in between; the Short cut it, leaving "next day" dangling, which now reads as 25 Oct). Contradicts Short A ("ten days after that") |

## MAIN CHECK: caption timing vs audio (two ASR models agree)
Method: each caption on/off time detected from the video, matched to the nearest spoken word start in both models. Negative = caption early (lead), positive = late (lag).
- Short A narrated captions (6.13-23.13 s, 19 changes): lead 0.01-0.19 s, lag at most +0.13; typical |0.03|. Caption end for the last line "months." 23.13 vs word end about 23.0. MAX 0.19 s lead, 0.13 s lag. PASS. (Two apparent outliers of 1-3 s on base.en at 12-14 s and 16 s are base.en dropping words in the Mandarin clip and "10 days"; small.en matches within 0.15 s.)
- Short B (all 25 changes, 2.6-19.77 s): lead 0.01-0.07 s on 20 of 25, max lag +0.11, max lead 0.36 s only at the first caption OFF (2.60; caption off before "On October" begins, which is correct). Excluding that, max 0.11 s. PASS. Caption off times follow the end of the last word (+0.3-0.4 s hold, acceptable).
- Closing line: A caption-free, voice 25.66-27.5; B 22.34-24.0. PASS.
- Exception, Short A hook (0.00-5.80 s, real 2017 Bloomberg sound): ONE caption holds the whole two-sentence quote for 5.8 s, three lines. Spoken: "We always step ahead of the regulators" 0.0-2.4, "We have to, otherwise we go nowhere" 3.0-5.9 (both models). The second half is on screen 3.0 s before it is spoken, and the block is 3 lines against the 2-line rule. This is the one place a viewer sees words ahead of the audio; at the very start of the Short it is the most noticed spot. FIX: two captions, 0.00-2.6 "We always step ahead of the regulators." (2 lines) and 3.0-5.8 "We have to, otherwise we go nowhere." (the sentence is 36 chars, 2 lines at 27/line).

## Short A real-sound Mandarin clip (about 9.8-15.7 s)
Ma speaks Mandarin 10.8-14.5 s. small zh transcript, word times: 我们 10.5-10.9, 不能用管理 10.9-11.9, 火车站 11.9-12.7 (train station), 的方法 12.7-13.5, 去管理 13.5-14.0, 飞机场 14.0-14.6 (airport). (small.en "heard" English here: hallucination, ignore.)
Captions (4 chunks): 10.70 "We can't manage" (spoken 10.8-11.9: sync, lead 0.1); 12.17 "an airport" (Ma says "train station" 11.9-12.7 at that moment); 13.47 "as if it were"; 14.07 "a train station" (Ma says "airport" 14.0-14.6). Off at 15.17, 0.6 s after he stops (a silent breath, 15.3-15.6 is applause/noise).
Judgement: timing to the speech SPAN is correct and the translation is accurate, but because the English puts the nouns in the reverse order of the Mandarin, "airport" is on screen while he says "train station" and the reverse. Nobody who does not speak Mandarin will see a mismatch; a Mandarin-speaking viewer will see exactly the kind of mismatch the owner reported. Acceptable, not a fail. Optional better fix (2 min work): follow the Mandarin order, 3 chunks: 10.7 "We can't use" / 11.5 "the way you run a train station" (to 13.4) / 13.5 "to run an airport" (to 14.9). Same meaning, nouns in sync.

## Title card: bed under a card with no narration
ACCEPTABLE. Measured: bed about -24 to -36 dB RMS (10-20 dB under narration), A has a 0.4 s near-silent dip at 23.2 (-43 dB) where the narration ends, then the bed returns and swells slightly; B bed -34 to -41 dB under the card, swelling into the closing line. A continuous low bed avoids a dead-air drop-out on a Short and carries into the voiced closing; silence would feel like the video ended before the closing line. Not owner-visible. If the owner wants strict silence he said "title card", not "silent"; keep the bed.

## Engagement, Short B
Honest read: weaker than A, and the owner's earlier doubt is justified. It is a competent, accurate, but linear timeline: speech, IPO halted, vanished, 3 months. No real-sound moment (A has Ma speaking and a real voice at frame 0), the same three lectern shots repeat, the middle (8-13 s) is two sentences of exchange-procedure jargon over a still-ish Ant sign, and it ends on the same line as A ("no public appearance for almost three months"), so the two Shorts are one angle, not two. The hook "The biggest IPO in history never happened" is good; the payoff is not an open loop. Not "unattractive" in the broken sense: it is clean and will be an average performer.
Recommended change (small, uses existing material): (1) open with the 20 Jan 2021 reappearance clip or a Ma real-sound beat instead of the building, (2) cut the stock-exchange sentence pair for "Then he vanished" plus the NOS correspondent, (3) end on an actual question, e.g. "Where was Jack Ma, and what did he say when he came back?" (truthful: the long covers 20 Jan 2021 and March 2023) then the cards. If the owner prefers to ship as is, it is acceptable as a second slot but expect lower retention; do not rely on it for the 4,000 hours.

## Fix list (ordered)
1. Short A 0-5.8 s: split the hook caption into two timed captions (2 lines max), see above. Captions only, no audio change.
2. Short B 8.3 s: change the line to "On November 3rd, the Shanghai stock exchange suspended the listing, two days before trading was due to start." (re-record that one sentence with Chatterbox B and re-time, or "Days later" if the take is to be kept; the caption must match what is said). Check A/B-length still <= 30 s (B has 4.4 s spare).
3. Cosmetic: fix the per-word baseline/size offset on yellow words (one font size, same baseline) in both Shorts.
4. Optional: Mandarin-order caption chunks for the 4-chunk clip in A. Optional: rework Short B ending/opening as recommended.
After 1-3: re-run the same caption sampling and this ASR check; no other re-QA needed.
