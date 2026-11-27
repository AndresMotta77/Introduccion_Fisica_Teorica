Coverage note, copied verbatim from answer-1 §4.7 (the text before the first code listing of that subsection).

### 4.7 Production runs for (c)

`run_spectrum.py` (main study: 7 configurations × 9 values of $\tau$) and `run_spectrum_small.py` (extension: 5 configurations × 6 values of $\tau$, plus two overlap runs). Before these, one exploratory run, `timing.py`, was made at $\tau = 1/8$. It used an earlier `slice_kernel.py` without the far-field branch, with $R = 60$, $P = 0.5$, $m = 10$, $n_\varphi = 128$, $n_v = 48$. Its energies agree with REF to all printed digits ($E_{1s} = -0.49529226$, $E_{3d} = -0.05555521$). It is an independent cross-check of the far-field branch and of a different grid.
