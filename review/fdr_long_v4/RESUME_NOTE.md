# FDR v4 progress (1 Jan 2027 20:40 JKT)
- QA FAIL on v3 (review/fdr_v3_qa/QA.md). v4 rebuild in progress in /home/claude/work_fdr4.
- Recolour/replace jobs: 30 of 47 done (run4.py, resumable; done4.txt). Extra regrade jobs queued: WAR_1, REGRET_0 (run4b.py).
- Blocked by shared /tmp/heavy.lock being held by other workers' builds (Naomi final/shorts); jobs ~1 per 5-10 min meanwhile.
- Ready: build_v4.py (fill-crop for HOOK/C2_0, heavy.lock), final_fdr4.py, shorts_fdr4.py (caption chunk <=3 words, <=2 lines).
- Next: rebuild changed blocks, final encode, shorts A-D, thumbnail regrade, frame verification, ledger with match column.
- Disk 1.6 GB free: critical.
