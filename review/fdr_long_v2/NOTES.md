# FDR / Pearl Harbor long v2: build notes (1 Jan 2027, owner request "improve quality, all in colour")
v1 files are untouched in review/fdr_long_v1. Same audio mix (mix_final.wav, -16.1 LUFS, true peak -4.8 dBFS after AAC) and identical timeline: runtime 528.3 s (8:48.3), chapters 0:50 / 2:50 / 4:20 / 6:48, closing 8:38, references 8:43-8:48. 1920x1080 30 fps, two-pass x264 1250k + AAC 192k, 95.8 MB (under the 100 MB GitHub limit). Decodes clean.
Title unchanged: Franklin D. Roosevelt : The Pearl Harbor Story. Thumbnail unchanged (channel template fixed).

## What changed in the picture
- All 86 shots re-pulled from the best original on the Internet Archive (640x480 / 704x480 MPEG-2 masters of the FDR Library items instead of the 320x240 derivatives), deflickered, denoised, levels fixed on dark/washed-out shots, upscaled with Lanczos, lightly sharpened.
- 13 shots (66 s of 523 s of shot time, 13%) replaced by better footage: the Japan-captured film (B1-B7) is now from 1080p US National Archives scans of The Battle of China (1944) and Know Your Enemy: Japan (1945) plus Universal Newsreel "President Proclaims National Defense Week" (1941, FDR); D6_3 is colour Navy carrier footage (NPC-11588).
- 78 shots (475 s, 91% of shot time) colourised locally with DDColor (free, offline, no paid credits); the rest are native colour film. Colours are tempered (saturation x0.62, warm bias, temporal smoothing) and approximate. Disclosed in the description credits ("Black-and-white film was colourised by computer; colours are approximate"). Not stated on screen (references card carries no note, per owner).
- References card: source list updated (24 source films now: added The Battle of China, Know Your Enemy: Japan, Defense Week, NPC-11588; the Japanese Navy newsreel is no longer used). No grey note paragraph.
- Footage: 100% moving film, no stills, no graphics, no burned-in marks added.

## Known weak spots (honest)
- A few shots stay dim or muted because the source is dark or grey: ~114 s, ~135 s (B&W-looking despite tint), 188 s (peach cast), 82 s and 167 s (very dark doorway/plane shots), the 1933 inauguration shots. The model finds little colour in smoke, steel and concrete scenes (Pearl Harbor wreckage is grey-toned, which is realistic).
- Narration for the Japanese carrier force (B5) and the B6/B7 diplomacy passages still runs over illustrative footage (Japanese sailors/ship, FDR broadcast, officials); hook, regret and war-declaration audio run over illustrative footage (no film of the 8 Dec 1941 session exists).
- Source resolution: most FDR Library and newsreel shots are 640x480 at best (upscaled); Battle of China / Know Your Enemy scans are 1080p but dark (levels normalised).
- Licence status: US War Department and FDR Library / National Archives films are US federal works; Castle Films and Universal newsreels rest on Internet Archive public-domain labels.
- Producer QA not run by the fork (a fork cannot spawn agents). Nothing uploaded.
