Coverage note, copied verbatim from answer-1 §4.8 (the text before the first code listing of that subsection).

### 4.8 Analysis scripts

`analyze.py` (main study), `analyze_small.py` (merged with the extension), `analyze_extrap.py` (Aitken extrapolations) and `make_tables.py` (the tables of §3.4). [N]

The Aitken procedures assume geometric convergence of the extrapolated sequence. The printed increment ratios show to what extent that holds. This is a model assumption, listed in the Risk register.

The model fits at the end of `analyze_small.py` (three three-term forms with fixed exponents) are descriptive only. None fits to within the numerical uncertainty: residuals are $10^5$–$10^8\,u$, i.e. 1–14 % of $\Delta E$. That is why the order is reported from local exponents and not from these fits.

Run 1 of `analyze.py` divided $\ln\lambda$ by the dictionary key $\tau$ rounded to 12 decimals instead of the exact $\tau$, a relative error of up to $4\times10^{-12}$ in $E$ for irrational $\tau$. I found it when the $E - E_n$ values printed by `analyze.py` and `make_tables.py` differed in the seventh significant digit (3d, $\tau = 2^{-7/2}$). The fix is in the listed code. The changed output lines are given below; they differ at $\le 2\times10^{-12}$ and do not change any exponent at printed precision. An earlier run of `analyze_extrap.py`, before the drift lines in section (4) were added, printed numbers identical to those below.
