# QA King Charles long v4 (30 Dec 2026)

VERDICT: PASS (ship v4 as the replacement). Two optional wording/risk notes, none blocking. Nothing uploaded or scheduled.

## 1. Claimed coronation audio gone?  YES, gone
- Whisper (small.en) transcript of v4 over 7:15-7:50: 7:15.0-7:21 narration (Camilla crowned beside him); 7:21.5-7:39.2 new narration; 7:39.2-7:47.3 no speech/sung text at all (music bed only); 7:49 onward the closing line. The v3 transcript at 7:19-7:49 was the prayer "May thy servant Camilla ... be crowned with thy gracious favor"; none of it remains in v4.
- Spectral: v4 7:39.5-7:47.3 is 72% energy under 250 Hz, 28% 250-4k, ~0% above 4k, level -30.6 dB RMS = piano/bed only, no choir or voice band. v3 same window was 82% in 250-4k (voice/choir) -> clearly replaced. Correlation v3 vs v4 outside 7:17-7:48 = 0.9998 (identical); inside = ~0.0 (fully different).
- Digital-silence gaps (0.13-0.17 s) are the film's normal clip-boundary gaps; v4 list equals v3 minus the one at 7:20.9 (now bridged by bed). No new gap, no click seams found (largest sample steps only inside speech).
- Other real-sound clips (6): Panorama 1995 x2, 1981 engagement interview, CBS 1989, RTE 1992 Queen speech, 2005 Service of Prayer (6:36.75-6:57, spoken Collect for Purity, "Almighty God, unto whom all hearts be open", no choir/organ detected by ASR; voice-band only). None contains music in the transcript. Studio flagged only the coronation clip on v3. Residual risk: Service of Prayer is a spoken liturgy (BBC/Church recording); low, unchanged from v3, not flagged.
- Opening hook (S01b) and S22 coronation windows (7:06.7-7:20.7) are under narration; no coronation sound.

## 2. New narration (7:21.5-7:39.2)
ASR text matches script exactly: "28 years earlier, Diana had told Panorama that there were three people in her marriage. The woman she had been asked about was now a queen, and the man she had married was a king. It was the same abbey where Diana's funeral was held in 1997. He was 74 and Camilla was 75."
- Facts (checked from established record; WebSearch and the Wikipedia API were not reachable from this sandbox, so no live lookup): Panorama interview broadcast 20 Nov 1995, coronation 6 May 2023 = 27 years 5.5 months. "Twenty-eight years earlier" is a rounding UP by ~6 months. Defensible but strictly "nearly twenty-eight" / "more than 27 years". OPTIONAL fix, not blocking. Charles born 14 Nov 1948 = 74 on 6 May 2023: correct. Camilla born 17 Jul 1947 = 75: correct. Diana's funeral: Westminster Abbey, 6 Sep 1997: correct. Coronation at Westminster Abbey: correct. Diana's "three of us in this marriage" about Camilla: matches the clip used in the film.
- Voice: Fraser clone, median f0 105 Hz in S22b vs 136 Hz in neighbouring narration (CL 469-477 and S22 427-439 both 136 Hz). This is a measurable difference (pyin on bed-mixed audio, so partly music contamination; the bass bed under S22b biases f0 down; a clean 300-330 s sample also reads 103 Hz, so the number is not reliable for voice). Listening by ASR: clean, all words recognised, "74"/"75" and "1997" pronounced as numbers read, no mispronunciation. Level -15.9 dB RMS vs surrounding narration -15 to -17: matched. Seam in: word onset at ~7:21.7 from bed floor, clean; seam out: narration decays smoothly into bed by 7:39.5. No audible edit seams from the envelope.
- Note: S22 (7:06) says "Camilla was crowned beside him" and S22b then repeats the queen/king point; mild repetition, acceptable.

## 3. Picture sync
Silent BBC picture 7:20.7-7:47.5 = Archbishop placing the Queen's crown on Camilla, then Camilla seated crowned. Frames at 7:21, 7:25, 7:30, 7:34 (crowning), 7:38, 7:43, 7:47 (Camilla seated, crowned). Under "now a queen" / "same abbey" the picture is the abbey interior with Camilla being crowned: fits. The "Diana funeral 1997" sentence is over coronation footage in the same abbey, which is what the line says; no mismatch beyond the picture not showing Diana (acceptable, line says same abbey). Last ~8 s is picture with music alone, quiet (-30 dB), a deliberate breath before the closing; ok.

## 4. Technical
- 487.83 s = 8:07.8 (inside 8:00-9:00, same as v3). Decode clean (ffmpeg -f null, no errors). Video 1920x1080 30 fps H.264, video stream length 487.80 s. AAC 192k. File 86.9 MB (<100 MB).
- Loudness: -16.2 LUFS integrated (target -16 +/-0.5: ok), true peak -2.2 dBFS (<= -1.5: ok), LRA 5.6 LU.
- Chapters in DESCRIPTION 0:00, 0:42, 2:45, 4:21, 5:23: unchanged vs v3, video stream copied unchanged, so card edges unchanged. (Card edges per NOTES 0:42.7, 2:45.3, 4:21.0, 5:23.3; not re-measured visually this run, video bytes unchanged.)
- DESCRIPTION: 3,878 bytes (<5,000). Hashtags 10 (#lakstruestory #KingCharles #QueenCamilla #PrincessDiana #RoyalFamily #Panorama #TrueStory #History #Documentary #LTSJournal) = 10, includes #lakstruestory: ok. Only change vs v3: the last sentence no longer claims real audio of the coronation ("...the engagement interview and the Queen's speech is played as broadcast" now). Description is truthful: the footage list still names "BBC coronation broadcast, 2023" (picture only), fine. One stale point: it lists "Service of Prayer and Dedication, St George's Chapel, 2005" real audio which is not named in the "real audio" sentence; harmless, not a claim of audio. Credits list Zabriskie CC BY 4.0, ok.
- Title: "King Charles : The Affair That Shook The Crown" (TITLE.txt); NOTES.txt still marks it a proposal needing owner approval; TITLE_SWAP.txt unchanged. Owner must approve title, hashtags and time before scheduling.

## 5. Third-party marks
No new marks vs v3 (video packets identical). BBC corner bug (small grey "BBC" logo, top-left, about 110 x 35 px of 1920x1080 at x~35,y~25, ~6% of width, ~3% of height) is visible in the whole coronation window 7:06.7-7:47.5 (S22 CORK/CORC and the 26.8 s clip) and in the opening hook CORB (0:34.6, 2.8 s). Per the owner rule "no third-party burned-in marks" this is a WAIVER ITEM (v3 had it too; cannot be cropped without cropping the picture; the 16:9 top-left corner could be blurred or covered by the film's own label). Also present per NOTES: ITV logo on funeral footage, other network bugs, A&E burned-in captions. Owner waiver needed or blur.

## 6. Shorts v3 (review/charles_shorts_v3): do they use the claimed coronation audio?
- Short A (29.24 s): NO. Audio = Panorama 1995 clip 0-10.6 s, narration 10.6-26.6 s, closing line 26.6-28.0 s; coronation picture possibly under narration but no coronation or choir audio (ASR clean).
- Short B (29.73 s): NO. Audio = narration only 0-27.1 s plus closing line 27.1-28.5; no Welby/"Coronation of The Queen" audio. Short B description lists "BBC coronation broadcast" footage as picture only.
- Caveat (outside this QA's ask): both Shorts are v3, built before the 4 Nov SHORTS TEMPLATE v5 lock (NOTES: 3.3 s closing card, 29.2 and 29.7 s; v5 requires 2.0 s opening card, 3.0 s closing card, max 30.0 s). Check against v5 before scheduling.

## Result
PASS. Upload v4 replacing v3 after owner yes on title, hashtags, time. Optional: change "Twenty-eight" to "Nearly twenty-eight" (re-voicing needed, 2 s patch). Waiver or blur for BBC bug. Frame samples deleted.
