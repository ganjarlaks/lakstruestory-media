# Gate v4 — Heath Ledger, 4-chapter biography (open-archive routes only)

Probed 22 Dec 2026 via archive.org metadata API + HEAD (all URLs below returned HTTP 200 via https://archive.org/download/<id>/<file>). No blocked sites, no mirrors, no yt-dlp. Resolution/duration are from archive.org file metadata (ffprobe-derived). **"Window" = usable Ledger-relevant seconds is an ESTIMATE from titles/descriptions; exact in/out points must be set by a visual pass at build time (not yet done).** Target ~350 s distinct moving footage.

SD flag: SD = below 720p. Most of this story is SD → needs owner SD waiver. Licences shown where archive.org states one (several are CC BY-NC-ND; owner said copyright-claim risk accepted).

## Ch.1 — Perth and early career (Knight's Tale, 10 Things, Patriot)
| Source | Res | Dur | Est. usable | SD? |
|---|---|---|---|---|
| r-73_20251103 / `R73,.mp4` (10 Things I Hate About You, full film) | 1280x688 | 5,857 s | ~60–80 s (Ledger scenes, bleachers/school sequences) | No (688p ≈ HD) |
| AKnightsTaleTrailer / `AKnightsTaleTrailer.mp4` | 848x480 | 150 s | ~60–70 s | SD |
| the-patriot-2000 / `The Patriot 2000.mp4` (full film, PD mark) | 854x356 | 10,506 s | ~40–60 s | SD (letterboxed) |
| dvd-video_20220530 (A Knight's Tale DVD) | 854x480 | feature | ~30 s extra if needed | SD |
Ch.1 est. ~190–230 s. Note: Perth/childhood has no footage found; narrate over movie clips + interview audio.

## Ch.2 — Hollywood breakout / Brokeback
| Source | Res | Dur | Est. usable | SD? |
|---|---|---|---|---|
| brokeback-mountain-2005-720p-trailer | 1280x720 | 137 s | ~60 s | No |
| brokeback-mountain_bts / `09 Trailer.mkv` | 1920x1080 | 143 s | ~40 s (mkv 567 MB; mp4 is 854x480) | No (mkv) |
| brokeback-mountain_bts / `05 On Being a Cowboy.mp4` | 640x480 | 344 s | ~120 s | SD |
| brokeback-mountain_bts / `01 Sharing the Story…mp4` | 640x480 | 1,248 s | ~60–90 s Ledger talking | SD |
| the-oprah-winfrey-show-brokeback-mountain-cast-01.27.2006 | 540x414 | 1,517 s | ~120 s (Ledger segment) | SD |
| Charlie-Rose-2005-12-07 | 720x480 | 3,224 s | ~120 s Ledger | SD |
| ChucktheMovieguy…BrokebackMountain interview (CC BY-NC-ND) | 400x304 | 209 s | ~100 s | SD (low) |
| youtube-qDRUzbAa6lI Blank on Blank "Heath Ledger on Role Playing" | 1280x720 | 324 s | ~150 s (audio interview + animation; audio has Ledger voice) | No |
Ch.2 est. ~450+ s — over-supplied; pick HD items first.

## Ch.3 — Joker / The Dark Knight
| Source | Res | Dur | Est. usable | SD? |
|---|---|---|---|---|
| the-dark-knight-unmasked (CC0, Space TV feature, 26 Oct 2008, cast interviews) | 853x480 | 1,297 s | ~120–180 s | SD |
| youtube-QehZjjwb7-I Joker pencil-trick scene | 640x480 | 222 s | ~60 s | SD |
| LukeLindemeyerEpisodeFiveHeathLedgerIsTheJoker (CC BY-ND) | 400x304 | 706 s | analysis; ≤40 s, low-res | SD (very low) |
| the-dark-knight-end-credits (HBO 2009) | 854x480 | 464 s | credits only, low value | SD |
Ch.3 est. ~200–260 s. No HD Dark Knight footage and no Oscar-night 2009 footage found (OakleyTapes_20090222_2009Academy exists, 2009 Academy Awards broadcast tape, resolution/Ledger-win window not yet probed — candidate to check).

## Ch.4 — 2008 death and aftermath
| Source | Res | Dur | Est. usable | SD? |
|---|---|---|---|---|
| Grouchobeer-HeathLedgerTribute378-2 (CC BY-NC-ND) | 400x304 | 114 s | ~60 s | SD (very low) |
| OakleyTapes_20090222_2009Academy (unprobed) | tape | ? | Ledger posthumous Oscar window, if present | likely SD |
| the-dark-knight-unmasked (post-death cast remarks) | 853x480 | shared | ~30–40 s | SD |
| eecbd62d874ab36afad030523b533222 Inside Reel interview | 320x240 | 139 s | ~60 s | SD (very low) |
| DrinkingWithBob-HeathLedgerDies281-2 | 400x300 | 106 s | **do not use** (comedy vlog) | — |
Ch.4 est. ~100–180 s. No news/ABC/medical-examiner footage reachable; narrate the ruling (NY medical examiner, accidental overdose of prescription medications) over tribute + interview material, no method detail.

## Totals vs ~350 s
| Chapter | Est. usable | HD portion |
|---|---|---|
| 1 | ~190–230 | ~60–80 |
| 2 | ~450 (supply) | ~250 |
| 3 | ~200–260 | 0 |
| 4 | ~100–180 | 0 |
Estimated distinct supply ~940–1,120 s vs ~350 s needed → quantity PASSES on paper, using ~4 min of the 8-min cut from the strongest items. Quality does NOT pass the SOP: roughly 65–75% of usable seconds are SD (480p and below, several 320–400p), and Ch.3–Ch.4 are 100% SD.

## Verdict
**CONDITIONAL — quantity OK, SD waiver required (Ledger), build only as a 4-chapter biography.**
- Plan: favour HD/near-HD (10 Things 688p, Brokeback 720p/1080p trailers, Blank on Blank 720p, Charlie Rose 720x480) and drop the sub-400p items (Inside Reel, Tribute, Luke Lindemeyer) unless chapter 4 needs them.
- Open before build: (a) visual pass to set exact windows; (b) probe OakleyTapes_20090222_2009Academy for the posthumous Oscar window; (c) licences: Chuck, Grouchobeer = CC BY-NC-ND, Lindemeyer = CC BY-ND (owner: claim risk accepted); (d) owner SD waiver for Ledger is NOT yet given.
- Real-sound moments (≥4): Brokeback interviews, Charlie Rose, Oprah, Unmasked interviews — available.
- Footage mix check: movie clips/cards count as moving; stills ≤10%.
