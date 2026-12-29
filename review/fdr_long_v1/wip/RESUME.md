# FDR long build: where it stands (29 Dec 2026 ~20:05 JKT)
Work dir (shared box): /home/claude/work_fdr. Not in git: cuts/ (84 small shot cuts), clips/*.wav (5 real-sound clips), blk/ (cards + 5 clip blocks built), tts/out/.
Done: script (38 blocks incl. CLS), shot plan (shots.py, 84 shots, 22 distinct sources), 5 real-sound clips cut to word boundaries (HOOK 25.0 s Dec 8 address, OATH 19.0, ARSEN 25.6, REGRET 14.6, WAR 29.8 = 114 s), cards (open, ch1-4, close1, refs), thumbnail (review/fdr_thumb_v1).
Blocked: narration TTS. tts_loop.sh is queued on /tmp/tts.lock behind 4 other jobs; only H1 exists. Needs ~118 sentences (~1-2 min each).
Remaining once TTS is DONE (grep ^DONE gen2.log): asr_two.py pronunciation check (Roosevelt, Yamamoto, Nagumo, Kimmel, Akagi); python3 build_video_t.py (nar blocks); build_audio_t.py (MUS=music/bedA.mp3 AGAP=15.7 KGAP=14); mixfinal_t.sh; assemble_t.py; final_k6.py (rename output); ffprobe durations; shorts A/B from block cuts + tts lines; DESCRIPTION/NOTES/SHOT_LEDGER/TITLE; commit.
Music: bed A = Chris Zabriskie "There's a Special Place for Some People" (Thoughtless, CC BY 3.0); preview B = "Virtues Inherited, Vices Passed On" (Reappear, CC BY 3.0).
Known visual mismatches to flag: HOOK/REGRET/WAR audio runs over illustrative footage (no Dec 8 Capitol footage exists); Kaneohe colour film is spring 1942; Yalta-1945 close-ups stand in for FDR dictating.
Disk is ~4 GB free: do not re-download raws; cuts/ already hold every shot.
