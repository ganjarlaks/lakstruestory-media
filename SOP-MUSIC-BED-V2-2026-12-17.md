# LTS Journal SOP: music bed and final loudness, v2 (17 Dec 2026)

Why: owner (17 Dec) noticed the backsound volume is inconsistent. This replaces nothing in the 25 Nov standard (voice stem -16 LUFS, bed 15 to 19 LU under, silent under real sound, fades). It pins one number, adds an A-weighted check, and fixes the final-loudness spread found in the audit.

## 1. The standard (every new long)
| Item | Fixed value |
|---|---|
| Voice stem (every narration line, before mix) | -16.0 LUFS integrated |
| Bed under narration, PRIMARY control | A-weighted level = voice A-weighted level minus 19.7 dB (tolerance +/-2). With the Fraser voice at -16 LUFS the voice is -19.6 dBA, so the bed is -39.3 dBA |
| Bed under narration, K-weighted GUARD | at least 14.5 LU and at most 19.5 LU under the voice (the approved Hendrix v4 = 15.1 and Maduro v3 = 19.1 envelope). Bass-heavy beds are held at the 14.5 LU floor |
| Bed gain | one fixed gain per track, solved on the whole used span (first 500 s, looped 2 s equal-power crossfade), NOT on the first 120 s |
| Real-sound windows | bed fully muted from 0.2 s before to 0.2 s after, 0.3 s ramps |
| Fades | 0.5 s in at start, 1.5 s out at end |
| Final mix | integrated -16.0 LUFS (+/-0.5), true peak at or below -1.5 dBTP, LRA about 4 to 6. Method: loudnorm two-pass, linear=true, I=-16 TP=-1.5 LRA=11 (limiter only if peaks force it) |
| Video stream | copied unchanged (-c:v copy) in any audio-only remix, duration identical |
| Track choice | soft, low, warm, steady. 10-second A-weighted spread (p10 to p90) at most 9 dB. No high pitch, no beat. Never classical |
| Shorts | same recipe; final -16 +/-1 LUFS, TP at or below -1.5 dBTP |

Bed gain formula (voice stem -16 LUFS):
- g_A = -39.3 - A(track span) in dB, where A is the A-weighted RMS in dBFS of the used span.
- Bed K guard: the bed must sit at or below -30.5 LUFS (14.5 LU under the voice) and at or above -35.5 LUFS (19.5 LU under).
- Use g = g_A, then check K; if the bed K would be above -30.5 LUFS use g_K = -30.5 - K(track span) instead. Measure (ffmpeg ebur128 plus the IEC A-weighting filter) on the span actually used.

Fixed gains per track (voice stem -16 LUFS):
| Track (Chris Zabriskie, CC BY 4.0) | K of span | A of span | Standard gain | Bed under voice (K / A) |
|---|---|---|---|---|
| Cylinder Four (c4) | -15.0 | -25.4 | -15.5 dB (K floor sets it; A rule alone would give -13.9 dB and break the K floor) | 14.5 / 21.4 LU |
| Cylinder Two (02) | -19.6 | -27.0 | -12.3 dB | 15.9 / 19.7 LU |
| Cylinder Five (05, hot, looped 174 s) | -16.3 | -22.5 | -16.8 dB | 17.1 / 19.7 LU |
| Cylinder Seven (07, dynamic, 10 s spread 8 dB) | -23.5 | -31.9 | -7.4 dB | 14.9 / 19.7 LU |
| Cylinder Eight (08, Smith long) | -17.7 | -20.5 | -17.4 dB (A rule alone gives -18.8 dB, which puts bed K at -36.5, below the -35.5 guard; with the locked-voice stems (voice A -19.8) -17.4 gives A gap 17.9, K gap 19.1) | 19.1 / 17.9 LU overall (per-narration segment K 17.9 to 21.0, the loud outliers are the first line after the opening card and S16) |
| Cylinder Nine (09, Berlusconi long) | -23.1 | -27.2 | -12.4 dB (A rule alone gives -12.6; K floor -35.5 LUFS binds, bed K -35.5) | 19.6 / 19.3 LU (with the locked-voice stems pitched 0.90 and presence-shelved; voice A -20.1) |
| Reappear 04 "Is That You or Are You You" (c3 pool) | -12.9 | -18.1 | -21.2 dB | 18.1 / 19.7 LU |
| Reappear 03 "Out of the Skies, Under the Earth" | -12.9 | -22.6 | -17.6 dB (K floor) | 14.5 / 20.6 LU |
| Reappear 07 "Virtues Inherited, Vices Passed On" | -15.2 | -20.5 | -18.8 dB | 18.0 / 19.7 LU |
| Thoughtless 02 "Another Version of You" | -11.5 | -21.5 | -19.0 dB (K floor) | 14.5 / 20.9 LU |
| Thoughtless 03 "There's a Special Place for Some People" | -12.3 | -19.2 | -20.1 dB | 16.4 / 19.7 LU |
Cylinders has only 9 songs (all taken); see review/music_beds_v3/BEDS_V3.md for sources, CC BY 3.0 credit line and files.
New track: measure K and A of the span, compute g_A, apply the K guard, write the gain here.

## 2. Audit of current cuts (17 Dec, measured by rebuilding each stem from its build script)
Bed under narration = narration-active samples only (voice level above 2e-3 smoothed over 0.5 s), voice stem -16.0 LUFS (-19.4 to -19.7 dBA).
| Cut | Track | Bed K under voice (LU) | Bed A under voice (LU) | Final I (LUFS) | True peak (dBTP) | Verdict vs standard |
|---|---|---|---|---|---|---|
| Epstein v6 | Cyl Four | 17.2 | 24.1 | -19.2 | -4.6 | FAIL: bed 4.4 LU too quiet in A (dark, bass-heavy track); final 3.2 LU low |
| Woods v3 | Cyl Five | 17.2 | 19.6 | -19.5 | -4.9 | bed OK; final 3.5 LU low |
| Armstrong v3 | Cyl Seven | 15.2 | 19.6 | -19.2 | -4.0 | bed OK (K 15.2 inside guard); final 3.2 LU low |
| Harding v6 | Cyl Two | 16.0 | 19.8 | -19.3 | -6.2 | bed OK; final 3.3 LU low |
| Arafat v3 | Cyl Four | not measurable (no stems or build folder kept) | expected like Epstein (same track) | -18.0 | -1.2 | bed UNVERIFIED, probable A shortfall; final 2.0 LU low |
Reference films (no stems available; only the full mix): Gaddafi v3 final -16.1 / -1.6; Cobain v3 -17.8 / -0.8; Dahmer v6 -18.4 / -1.2; Maduro v3 bed 19.1 LU K (approved), Hendrix v4 15.1 LU K (approved). Narration-gap sampling of Gaddafi and Cobain is unreliable (gaps hold clip sound), but Gaddafi's quietest-cluster level is 7.6 LU under its mix against 14 to 16 LU for the others, so its bed is likely the hottest of the set. It is public and not to be changed.

What made it inconsistent (findings):
1. Final film loudness spans -16.1 (Gaddafi) to -19.5 LUFS (Woods): 3.4 LU. The four new cuts were mixed at the same -3 dB trim and sit about 3.2 LU under Gaddafi, Maduro and Hendrix. Viewers notice this between videos.
2. The old recipe set the bed by K-weighted level of the first 120 s. K-weighting ignores that a dark track like Cylinder Four sounds 4 dB quieter than Five at equal K (A minus K is -10.4 vs -6.2 dB), so the bed in A terms moved by 4.5 LU.
3. Dynamic tracks (Cylinder Seven, spread 8 dB) drift from the 120 s reading: Armstrong landed 1.8 LU hotter in K than planned.
Shorts: all ten current Shorts are consistent among themselves (-17.5 to -17.8 LUFS, TP -2.5 to -5.8), about 1.6 LU under the -16 Short standard. Not remixed.

## 3. Remixes proposed (NOT applied; owner approval first)
All keep the video stream untouched. Run each under flock /tmp/enc.lock. R = /home/claude/lakstruestory-media/review. Output to a new name, verify duration (ffprobe) equals the source to within 0.05 s, re-measure I and TP, then replace the review file.

Final-loudness remix (Woods, Armstrong, Harding, and Arafat; Epstein after the bed fix in 3b):
```
# Woods
flock /tmp/enc.lock ffmpeg -nostdin -y -i $R/woods_long_v3/woods_long_v3_1080p.mp4 -map 0:v -map 0:a -c:v copy -af "loudnorm=I=-16:TP=-1.5:LRA=11:measured_I=-19.52:measured_TP=-4.88:measured_LRA=5.30:measured_thresh=-30.52:offset=0.10:linear=true" -c:a aac -b:a 192k -ar 48000 -ac 2 -movflags +faststart woods_long_v3b_1080p.mp4
# Armstrong
flock /tmp/enc.lock ffmpeg -nostdin -y -i $R/armstrong_long_v3/armstrong_long_v3_1080p.mp4 -map 0:v -map 0:a -c:v copy -af "loudnorm=I=-16:TP=-1.5:LRA=11:measured_I=-19.22:measured_TP=-4.01:measured_LRA=4.60:measured_thresh=-30.16:offset=0.08:linear=true" -c:a aac -b:a 192k -ar 48000 -ac 2 -movflags +faststart armstrong_long_v3b_1080p.mp4
# Harding
flock /tmp/enc.lock ffmpeg -nostdin -y -i $R/harding_long_v6/harding_long_v6_1080p.mp4 -map 0:v -map 0:a -c:v copy -af "loudnorm=I=-16:TP=-1.5:LRA=11:measured_I=-19.34:measured_TP=-6.17:measured_LRA=4.10:measured_thresh=-30.14:offset=0.09:linear=true" -c:a aac -b:a 192k -ar 48000 -ac 2 -movflags +faststart harding_long_v6b_1080p.mp4
# Arafat (final only; its bed needs a stem rebuild first, see 3c)
flock /tmp/enc.lock ffmpeg -nostdin -y -i $R/arafat_long_v3/arafat_long_v3_1080p.mp4 -map 0:v -map 0:a -c:v copy -af "loudnorm=I=-16:TP=-1.5:LRA=11:measured_I=-18.05:measured_TP=-1.22:measured_LRA=4.50:measured_thresh=-28.81:offset=0.69:linear=true" -c:a aac -b:a 192k -ar 48000 -ac 2 -movflags +faststart arafat_long_v3b_1080p.mp4
```
Armstrong needs about 0.8 dB of peak control at -16 (peak -4.0 + 3.2 = -0.8 against -1.5), so loudnorm will fall back to dynamic for a moment; check its LRA stays 4 to 6 and listen to the loudest real-sound clip.

3b. Epstein: bed to standard (+2.7 dB, K 14.5 / A 21.4) then final loudness.
```
cd /home/claude/work_eps
sed -i 's/^gm=(TV-17)-lufs(mus\[:int(120\*SR)\])/gm=(TV-17+2.7)-lufs(mus[:int(120*SR)])/' build_audio.py
flock /tmp/enc.lock python3 build_audio.py          # writes mix_raw.f32 (same timeline, bed +2.7 dB)
flock /tmp/enc.lock bash ../work_arm/b/mixfinal.sh -3.1   # run from work_eps: mix_final.wav
ffmpeg -nostdin -hide_banner -i mix_final.wav -af loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json -f null -   # read measured_* then:
flock /tmp/enc.lock ffmpeg -nostdin -y -i $R/epstein_long_v6/epstein_long_v6_1080p.mp4 -i mix_final.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-16:TP=-1.5:LRA=11:measured_I=<I>:measured_TP=<TP>:measured_LRA=<LRA>:measured_thresh=<T>:offset=<O>:linear=true" -c:a aac -b:a 192k -ar 48000 -ac 2 -movflags +faststart epstein_long_v6b_1080p.mp4
```
Note: the sed edits the 120 s reference line only if it matches exactly; the +2.7 equals the K floor for Cylinder Four. Check the printed bed LU after the build (target 14.5 K, 21.4 A).

3c. Arafat bed: rebuild its stems with the same recipe (Cylinder Four gain -15.5 dB), then loudnorm as above. Until then its bed is unverified.

3d. Checks after any remix: ffprobe duration equals source; I within -16 +/-0.5; TP at or below -1.5; video stream md5 unchanged (compare ffmpeg -map 0:v -f md5 -); producer QA before the owner sees it.

## 4. Builder brief (paste into every long and Short job)
"Music: use the SOP-MUSIC-BED-V2 recipe. Voice stem -16.0 LUFS. Measure the chosen track over its used span (K and A-weighted), take the fixed gain from the table (or compute g_A with the K guard for a new track), mute under real sound, 0.5 s in, 1.5 s out. Final loudnorm two-pass I=-16 TP=-1.5. Report bed K and A under narration, final I and TP in the QA note. Do not tune by ear."

## 5. Shorts hook rule (owner, 17 Dec)
- Every Short opens on the most intriguing, extreme, attractive, catchy or rarest clip of its story, to pull viewers to the long (example: the Embassy attack bomb explosion for Arafat).
- Violence is not censored or blurred. The warning stays on the long's opening card; do not add warning text to the Short.
- The hook clip comes in the first 1 to 2 seconds, real footage only, with its real sound. If the hook clip is also in the long, it still leads the Short.
- Short B must hook with a different clip from Short A. Shorts stay at 30 s or less with the same title as the long.
- The scene order in the Short may differ from the long; the hook is allowed to be the story's climax. Frame contested facts as what the record shows.
