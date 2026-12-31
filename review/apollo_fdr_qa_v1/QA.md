# QA: Apollo 13 and FDR packages (31 Dec 2026, read-only)
Method: ffprobe/ebur128, shot-by-shot contact sheets (scene cuts plus 8-9 s grid), full-frame checks on suspect frames, ASR (faster-whisper small.en) on all four Shorts and on the Apollo long 0:38-3:48. Not done: full-length ASR of both longs (pronunciation was checked by the builder, not re-run), music-bed gap measurement.

## VERDICTS
| Item | Verdict |
|---|---|
| Apollo 13 long | FIX FIRST |
| Apollo Short A | FIX FIRST |
| Apollo Short B | PASS |
| FDR long | FIX FIRST |
| FDR Short A | PASS (owner call on film-native map/"December 7" title art, see below) |
| FDR Short B | PASS |

## Apollo 13 long ("Jim Lovell : Apollo 13 Mission", 8:28.6)
Pass: length, 1920x1080, -16.0 LUFS, TP -4.5; title format; description order and hashtags (9, #lakstruestory in), chars well under 5000; thumbnail 1920x1080; opening card with warning; chapter cards at 38.2, 218.4, 339.9, 424.3 s (about 4.8-5.0 s) match description chapters (0:38, 3:38, 5:39/5:40, 7:04); refs card 5.0 s; stills about 35 s (7%) with no movie clips; real moving footage well above 70%.
Facts: script checked against public record, no errors found (Mattingly/Duke measles, 248,655 mi, PC+2 burn, 65 V/28 V heaters, Cortright board, Nixon medals 18 Apr, Apollo 14 Jan 1971, Lovell d. 7 Aug 2025). Only quibble: Gemini 7 "more than thirteen days" is right (13 d 18 h); NOTES says about 14.
FIX FIRST:
1. Burned-in captions remain (builder only removed the Swigert one): NASA film super "VOICE OF ASTRONAUT FRED HAISE" at about 30.6-33 s; "VOICE OF ASTRONAUT JIM LOVELL" at about 297.6-301 s. Re-window or crop those shots (same HQ-200 film; also do not use these shots in any Short).
2. The film's own end-credit cards are in the cut at about 470.5-478.5 s ("Production Manager William W. Robbins ... Production Coordinator, NASA", "Produced by A-V Corporation, Houston, Texas for NASA" over an Earth icon). Third-party title cards: cut that window (shot starts at 469.9 s, resumes at about 478.5 s).
3. Source count: 12 families vs the 20 target. Shortfall NOT adequately justified. NOTES blames watermarked/commercial copies, but SOURCES.md lists further clean NASA PD items that were not used (Apollo 12/13 onboard 16mm, Apollo 13 Views of the Moon, Home Safe, HD Resource Reel, Part E/F, Kranz press conference, NARA apollo-pv_1). Use at least some, or the owner must waive with this reason in view.
4. Visual match (minor): Gemini 7 / Gemini 12 lines (about 1:00-1:12) play over Apollo-era Houston control room and launch footage; the Genesis block (2:03 of real audio, 24% of runtime) is on-topic but long. Acceptable if owner agrees, else swap in Gemini XII film for 1:00-1:20.
5. Incidental: a Coca-Cola can is visible in the typewriter shot at about 33 s (product brand in frame). Ideally trim.
Content-ID/real sound: NASA air-ground audio, Genesis and F.A.C.T.S. press conference are US government works; claims in NOTES/DESCRIPTION are consistent. Low risk. Note HQ-200 contains ABC/network windows (421-446 s of source) which the builder says were avoided; the cut shows none.
Music: Floating Cities, CC BY 4.0 credit present and correct.

## Apollo Shorts (24.81 s and 27.30 s, 1080x1920)
Both: no opening card, hook on frame 0 with real audio, footer A TRUE STORY + title, one voiced 3.4 s closing card matching the owner template layout (title, LTS icon, "Watch the full video at our channel"), spoken closing line present (ASR), -16.2 LUFS, TP -4.6/-4.8, title identical to long, hashtags fine, captions aligned (spot-checked against ASR).
- A: FIX FIRST. The Haise "VOICE OF ASTRONAUT FRED HAISE" super is visible at about 9.5-11 s (caption "and the Moon"). Replace that shot. Everything else passes (4 days splashdown correct).
- B: PASS. Lovell press-conference hook, no supers seen.
Note: the 4-Shorts rule (C, D) is not built, as the builder states.

## FDR long ("Franklin D. Roosevelt : The Pearl Harbor Story", 8:52.3)
Pass: length, 1080p, -16.1 LUFS, TP -4.2; 84 shots, no stills (stills 0%), 21 source families (meets 20+); opening card with warning; chapter cards at 49.7, 170.2, 260.9, 408.5 (4.9 s) match description (0:50, 2:50, 4:20/4:21, 6:48); closing 8:38, refs card 9.0 s (standard says 5.0 s; owner call); thumbnail 1920x1080; title correct; description order, 8 hashtags, under 5000 chars; no Castle Films/Universal logos or cards found in the shot-by-shot pass.
Facts: 7 Dec attack, 353 aircraft, Arizona 1,177, 2,403 dead (2,335 military + 68 civilians), 8 Dec address about six minutes, Executive Order 9066, death April 1945: all correct.
FIX FIRST:
1. Newsreel burned-in headline "...JAPANESE ATTACK..." (glowing animated text) at about 335.3-339.9 s: third-party caption, trim.
2. Film-native Japanese-language map intertitle at about 196-205 s and the Oahu / Pearl Harbor map title card at about 6.6-17 s (Castle Films News Parade graphic). Builder flagged these. No logo, but they are burned-in text graphics; I recommend replacing them with live footage if available; owner can accept the Oahu map (it is informative and logo-free).
3. Visual match: 8 Dec speech audio (hook, regret, war declaration) runs over illustrative footage (Capitol-like crowd, 1945 San Francisco UN conference shot at the declaration clip, Yalta close-ups for dictation). The 1945 San Francisco shot is anachronistic under a 1941 audio line: replace. Narration over the Panay/China sequences (about 190-240 s) is plausible.
4. Music bed quiet in B4-B7 (builder says K gap 16-20 dB). Not measured by me; owner/voice-editor should listen to 4:20-6:48.
5. Provenance: Castle Films "News Parade" is a commercial 1942 release, not a US government work; PD status must be confirmed (copyright renewal) and "US government or public-domain" wording in DESCRIPTION should say so. Universal Newsreel is held by NARA (PD). The 8 Dec address audio is a federal-government work; source note should name NARA/FDR Library rather than only "Internet Archive". Content-ID risk: low to moderate for the newsreels, low for the address.
Music: Zabriskie "There's a Special Place for Some People" credited CC BY 3.0; confirm licence version on the track page (many Zabriskie tracks are CC BY 4.0).

## FDR Shorts (27.47 s and 23.24 s)
Both: structure as above (no opening card, hook on frame 0, footer, 3.4 s voiced closing card, spoken closing line), -16.2/-16.1 LUFS, TP -4.8/-4.6, same title as long, captions aligned with ASR.
- A: PASS. Note the first 5 s are the film's Hawaiian Islands / Oahu map and the "December 7" title art from News Parade (no logo). Acceptable; optional swap to live footage. Real audio "a date which will live in infamy" and "a state of war has existed ..." are verbatim; ASR confirms.
- B: PASS. "I regret to tell you that very many American lives have been lost" is verbatim from the 8 Dec address; figures correct.
Not built: Shorts C and D (4-Shorts rule).
