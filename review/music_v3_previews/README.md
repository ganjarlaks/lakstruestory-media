# Music bed v3: audition previews (25 Dec 2026)
Owner ask (25 Dec 11:20 JKT): bed slightly louder, song matched to each story's mood. Each preview is 40 s of the film's own narration (and any real-sound clip in that stretch) over the candidate bed, normalised to about -16.8 LUFS. `optA.mp4`/`optB.mp4` = NEW level (v3). `*_v2level.mp4` = same track at the old level, for comparison. The still image is the film's thumbnail. Not human-listened by the producer: tracks picked by the publisher's mood tags, title and measurement. Raw base: https://raw.githubusercontent.com/ganjarlaks/lakstruestory-media/main/review/music_v3_previews/
Standard: production-house/channels/laks-true-story/pipeline/STANDARD-MUSIC-BED-V3-2026-12-25.md (bed about 4 LU louder under the narration, one broad voice-pocket EQ cut, mood rule).

| Film (window) | Option | Track, artist | Mood tags / why it fits | Licence, source |
|---|---|---|---|---|
| Morrison (4:12-4:52) | A | "Mirage", Kevin MacLeod | Calming, Eerie, Mysterious, Relaxed. A steady, hazy synth pad: dreamlike and unsettled, like the Paris bathtub mystery | CC BY 4.0, incompetech.com |
| Morrison | B | "Lightless Dawn", Kevin MacLeod | Dark, Eerie, Mysterious, Mystical, Somber. Heavier and more mournful, strings and bells | CC BY 4.0, incompetech.com |
| Kobe (0:34-1:14) | A | "Dreams Become Real", Kevin MacLeod | Calming, Somber. Slow piano and soft synth: a tribute with grief | CC BY 4.0, incompetech.com |
| Kobe | B | "Mesmerize", Kevin MacLeod | Somber, Calming. Solo piano, quiet and intimate | CC BY 4.0, incompetech.com |
| Cosby (1:24-2:04) | A | "Stay the Course", Kevin MacLeod | Suspenseful, Dark, Calming. Steady low pulse, slow dread. Dark and bass-heavy, so the loudness floor keeps it at about 22 LU (A-weighted) under the voice: it will sound the quietest of the set | CC BY 4.0, incompetech.com |
| Cosby | B | "Ossuary 1 - A Beginning", Kevin MacLeod | Dark, Relaxed, Calming, Eerie. Sparse and uneasy | CC BY 4.0, incompetech.com |
| Clinton (0:46-1:26) | A | "Ossuary 7 - Resolve", Kevin MacLeod | Mysterious, Relaxed, Suspenseful. Steady, restrained tension. Catalogue lists percussion (90 bpm): the measured level is steady, but listen for any beat | CC BY 4.0, incompetech.com |
| Clinton | B | "Convergence", Scott Buckley | Cinematic ambient, slow build. Mood tags not verified from the page | CC BY 4.0, scottbuckley.com.au/library/convergence/ |

## Measured (bed under narration, voice stem about -16.0 LUFS / -19.5 dBA)
Gap = how far under the voice the bed sits, in LU (K-weighted) / dB (A-weighted); smaller = louder. WER = word error rate against the dry voice, two ASR models (base.en / small.en), 40 s window, lower is better.
| Film, option | v2 gap K / A | v3 gap K / A | WER v2 -> v3 base.en | WER v2 -> v3 small.en |
|---|---|---|---|---|
| Morrison A Mirage | 16.6 / 20.0 | 12.3 / 16.5 | 0.019 -> 0.019 | 0.433 -> 0.298 |
| Morrison B Lightless Dawn | 14.5 / 19.9 | 11.9 / 18.1 | 0.019 -> 0.019 | 0.000 -> 0.000 |
| Kobe A Dreams Become Real | 18.3 / 19.5 | 14.0 / 15.6 | 0.021 -> 0.149 | 0.021 -> 0.021 |
| Kobe B Mesmerize | 15.7 / 19.7 | 11.9 / 16.3 | 0.138 -> 0.149 | 0.084 -> 0.095 |
| Cosby A Stay the Course | 14.6 / 23.8 | 12.0 / 22.0 | 0.020 -> 0.020 | 0.030 -> 0.030 |
| Cosby B Ossuary 1 | 17.5 / 20.6 | 12.9 / 16.6 | 0.020 -> 0.010 | 0.030 -> 0.030 |
| Clinton A Ossuary 7 | 17.5 / 19.9 | 12.7 / 16.2 | 0.037 -> 0.037 | 0.000 -> 0.000 |
| Clinton B Convergence | 17.0 / 19.7 | 11.9 / 15.9 | 0.037 -> 0.037 | 0.000 -> 0.000 |
So the new level is 3.8 to 5.1 LU (K) louder than v2 for six options (A-weighted 3.1 to 4.0 dB), but only 2.6 LU / 1.8 dB for Morrison B Lightless Dawn and 2.6 LU / 1.8 dB for Cosby A Stay the Course: both are dark, bass-heavy tracks held by the 12.0 LU K floor, so they will sound the quietest. Preview loudness after AAC: -16.7 to -17.1 LUFS, true peak -1.9 to -2.4 dBTP (1 dB headroom for AAC; the full films use the film-level -16 +/-0.5 rule).
Honest notes: one 40 s window per film; ASR is noisy (Morrison A small.en drops a phrase at v2; Kobe A base.en drops a phrase at v3 only; small.en is identical). The full-film test in the standard section 2 is still to be run before any remix. Previews are not full films; no film has been re-rendered.

## Not reachable / not used
Free Music Archive file downloads return 403 from here (site pages load, files do not), so no FMA tracks were tried. Kai Engel, Podington Bear, Blue Dot Sessions and Lee Rosevere were not tried (licences vary by album and some are NC); Chris Zabriskie's beds already used (see review/music_beds_v3/BEDS_V3.md) were kept as the reference for the scheduled films.
