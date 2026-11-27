Coverage note, copied verbatim from answer-3 (= final.md) §4.7 (the text before the first code listing of that subsection).

### 4.7 Production runs for (c)

`run_spectrum.py` (main study: 7 configurations × 9 values of $\tau$) and `run_spectrum_small.py` (extension: 5 configurations × 6 values of $\tau$, plus two overlap runs) were re-run unchanged in round 3. `compare_runs.py` [N] compares the records in `../out` with the round-1 data behind the frozen Tables 1–7. In this run `../out` is the round-3 directory; the label "round-2" in the script's printed lines dates from when it was written, and the frozen script was not edited. Result: 95 records, 916 eigenvalues, all bitwise identical, together with identical node counts, grid sizes and Rayleigh quotients. `compare_r3.py` (§4.10) also compares every record with round 2.
- Would have caught: any change in the computation since round 1, nondeterminism, or a corrupted data file.
- Would not catch: anything about correctness. It shows reproducibility only; correctness rests on §§4.3–4.6 and the convergence study (Table 5).
