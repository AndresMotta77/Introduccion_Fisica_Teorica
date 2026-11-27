Coverage note, copied verbatim from answer-3 (= final.md) §4.10 (the text before the first code listing of that subsection).

### 4.10 Round-3 checks: reproducibility and presentation

Two checks are new in round 3. Neither touches the physics.

`compare_r3.py` [N] establishes that round 3 is a re-run of the same computation. (1) Every script of round 2 is byte-identical (SHA-256) in round 3. (2) Every round-2 log has a round-3 counterpart with identical content. The only normalisation is the removal of wall-clock times: the time fields of the two production logs and, from run 2 on, the t[s] column of the B2 table in `check_b.out`. (3) Every spectrum record equals the round-2 and the round-1 record in every field except the two timing fields; eigenvalues and Rayleigh quotients are compared bitwise.
- Would have caught: an edit to any script between rounds; nondeterminism; a missing, truncated or corrupted log; a change in the regenerated diffs.
- Would not catch: anything about correctness, since an error present in both rounds passes; a difference confined to the removed timing fields.

Run 1 failed. It normalised only the production logs, and `check_b.out` differed in lines 14–21. Every differing line differs only in its last field, the t[s] column of B2, which `check_b.py` fills with `time.time()` around the direct quadrature. All numerical columns of those lines are identical. I extended the normalisation to that one column and re-ran. This changes the check, not anything it checks, and it removes nothing but a wall-clock time. Run-1 output, then the change, then the final script and its run-2 output:
