Coverage note, copied verbatim from answer-3 (= final.md) §4.8 (the text before the first code listing of that subsection).

### 4.8 Analysis scripts

`analyze.py` (main study), `analyze_small.py` (merged with the extension), `analyze_extrap.py` (Aitken extrapolations) and `make_tables.py` (the tables of §3.4) [N]. All were re-run on the round-3 data. All four outputs are identical to round 2, and the outputs of the first three are also identical to round 1. `make_tables.py` differs from round 1 only in captions and headers (round 2, F1.6), and every data row is identical.

Coverage notes:
- Node-count assertions (all scripts). Would have caught a mislabelled state. Would not catch a wrong eigenvalue that happens to have the right node count.
- Inequality checks in `analyze.py` T8, now NaN-guarded: $E_{1s}(\tau) \ge -\tfrac12$ in 63 runs, minimum margin $8.4\times10^{-4}$; Rayleigh bound in 189 cases. Would have caught a kernel computed too large (1s), or an eigensolver ordering error. Would not catch an error that leaves $E_{1s}$ above $-\tfrac12$ and the eigensolver consistent; the Rayleigh bound holds for any symmetric matrix (§3.3.4).
- Local exponents, fits and tables. These are arithmetic on stored eigenvalues, and their uncertainties assume that $\Upsilon$ bounds the numerical error. Would not catch a systematic error shared by every convergence variant (R9). Such an error would bias the small-$\tau$ exponents, where $\Delta E$ is smallest.
- Aitken extrapolations. They assume geometric convergence of the sequence (R7). Would not detect a change of asymptotic behaviour (for example a logarithm) below the smallest computed $\tau$.
- Descriptive model fits (`analyze_small.py`). None fits within $\Upsilon$; residuals are $10^5$–$10^8\,\Upsilon$, i.e. 1–14 % of $\Delta E$. That is why the order is reported from local exponents and not from these fits.
