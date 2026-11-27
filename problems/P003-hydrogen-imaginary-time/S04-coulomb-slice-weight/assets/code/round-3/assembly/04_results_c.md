### 3.4 Numerical results for (c)

All numbers in this subsection are printed by `make_tables.py` (§4.8) from the stored eigenvalues. None is transcribed by hand.

Values. Tables 1 and 2 give $E_{nl}(\tau) = -\tau^{-1}\ln\lambda_{nl}(\tau)$ for nine values $\tau = 2^{-1}, 2^{-3/2}, \dots, 2^{-5}$ (a factor 16), together with their differences from $E_n = -1/2n^2$. The numerical uncertainty $\Upsilon$ of (C9) is at most $3\times10^{-12}$ hartree for every entry.

[N] {{TABLE1}}

[N] {{TABLE2}}

[N] {{TABLE3}}

Extension to smaller $\tau$ (1s, 2s, 2p only). Over $\tau \in [1/32, 1/2]$ the local exponents of the s and p errors had not settled (Table 6), so $\tau$ was continued down to $1/256$ for the three states that fit in an $R = 40$ box. The overlap with REF at $\tau = 1/16, 1/32$ is $\le 5\times10^{-13}$ (last column of Table 5).

[N] {{TABLE4}}

Grid and box convergence for every reported eigenvalue (Table 5; the full $\tau$-by-$\tau$ breakdown is in the `analyze.py` output, §4.8):
- Changing the radial rule from $n_{\mathrm{pan}} = 14$ to $12$ or $10$ moves every eigenvalue by at most $4\times10^{-14}$.
- Shrinking the box from $R = 80$ to $70$ moves them by at most $1.3\times10^{-13}$. Shrinking to $R = 60$ moves them by at most $3.5\times10^{-11}$, and only for $n = 3$, as expected from the $e^{-r/3}$ tails.
- $n_\varphi = 128$ moves them by at most $4\times10^{-13}$.
- $n_v = 48$ moves them by at most $3.4\times10^{-12}$. This is the dominant term. It is a uniform shift of about $10^{-13}$ in $\lambda$, which becomes $10^{-13}/\tau$ in $E$.

[N] {{TABLE5}}

Order of the error, measured. For each state, the local exponent between neighbouring $\tau$ values is $p_k = \ln(\Delta E_k/\Delta E_{k+1})/\ln\sqrt2$, with $\Delta E = E_{nl}(\tau) - E_n$ (Table 6). Its uncertainty, propagated from $\Upsilon$, is below $10^{-6}$ for the s states over $\tau \ge 1/32$. It grows to $6\times10^{-4}$ for 3d at the smallest pair of the main range, and to $4\times10^{-3}$ for 2p at the smallest $\tau$ (outputs of `analyze.py` and `analyze_small.py`).

[N] {{TABLE6}}

What the data show:

1. Over the requested range $\tau \in [1/32, 1/2]$ the error is not a single power law. The effective exponent rises steadily: from $0.99$–$1.01$ to $1.28$–$1.29$ for 1s, 2s, 3s; from $1.74$–$1.76$ to $1.90$ for 2p, 3p; from $1.954$ to $1.994$ for 3d. The splittings $E_{2s}-E_{2p}$ and $E_{3s}-E_{3p}$ follow the s states, and $E_{3p}-E_{3d}$ follows the p states.

2. Continued to $\tau = 1/256$, the 1s and 2s exponents reach $1.400$ and $1.397$, and 2p reaches $1.960$. The successive increments of $p_k$ shrink by a nearly constant factor per $\sqrt2$ step (the increment ratio, printed as r by `analyze_extrap.py`): $0.884$–$0.887$ for 1s and 2s, $0.876$–$0.881$ for $E_{2s}-E_{2p}$, and $0.85$–$0.89$ for 2p and 3p. That is the behaviour of $p_k = p_\infty - C_p\tau^{\alpha}$ with $\alpha = -2\log_2(\text{ratio}) \approx 0.35$. [N] Aitken $\Delta^2$ extrapolation of the sequences $p_k$ (`analyze_extrap.py`, §4.8), over the last five triples:
   - 1s: $1.4989, 1.5003, 1.5016, 1.5026, 1.5034$; 2s: $1.5021$–$1.5032$; $E_{2s}-E_{2p}$: $1.4938$–$1.5008$.
   - 3s: drifting down, $1.593 \to 1.509$ (data only to $1/32$).
   - 2p: $2.011, 2.008, 2.006, 2.001, 1.994$, the last three with propagated spreads of $0.5$, $0.16$ and $2.7$ (noise-limited).
   - 3p: $2.023 \to 2.017$; 3d: $2.0018 \to 2.0000$; $E_{3p}-E_{3d}$: $2.020 \to 2.016$.
   The exact-free version (exponents from triples of $E$, with no use of $E_n$) gives 1s $1.490 \to 1.499$, 2s $1.495 \to 1.499$, 3s $1.507$, 2p $2.01$, 3p $2.02$, 3d $2.001$.

3. Measured order of the error, as $\tau\to0$: $3/2$ for the s states and for the $ns$–$np$ splittings, and $2$ for $l = 1, 2$ and for the $3p$–$3d$ splitting. The s-state value comes from the 1s and 2s data with an extrapolation spread of about $\pm0.005$; I assign $\pm0.01$ to cover model dependence. The $l\ge1$ value comes from 3d ($\pm0.002$) and 2p ($\pm0.01$). These asymptotic orders rest on an extrapolation of $p_k$ that assumes geometric convergence of its increments. The direct, model-free statement is the table: effective order $1.0$–$1.4$ for s states over $\tau \in [1/256, 1/2]$, and $1.74$–$1.99$ for $l \ge 1$.

4. Coefficients. [N] $(E_{nl}-E_n)/\tau^2$ extrapolated by Aitken gives $1.0006$ (3d), $1.017$ (2p) and $1.071$ (3p, still drifting down from $1.19$) times $\langle r^{-4}\rangle_{nl}/24$. Here $\langle r^{-4}\rangle_{21} = 1/24$, $\langle r^{-4}\rangle_{31} = 10/729$, $\langle r^{-4}\rangle_{32} = 2/3645$, computed in §4.5. The leading $l\ge1$ error is therefore consistent with $\Delta E \simeq (Dq^4\tau^2/12)\langle r^{-4}\rangle_{nl}$. That is the smooth-potential second-cumulant estimate I declared in §1. For s states, $n^3\Delta E_{ns}/\tau^{3/2}$ is nearly $n$-independent: $0.2020$ (1s) and $0.2007$ (2s, $\times8$) at $\tau = 1/256$; $0.1514, 0.1487, 0.1483$ (1s, 2s, 3s) at $\tau = 1/32$. So the s-state error scales as $|\psi_{ns}(0)|^2 = 1/(\pi n^3)$, i.e. it comes from the immediate neighbourhood of the nucleus. The asymptotic coefficient itself is not determined: its Aitken estimate is still drifting ($0.301, 0.291, 0.283, 0.278$ for 1s), so I can only say $\Delta E_{ns} \approx c_s\,\tau^{3/2}/n^3$ with $c_s$ roughly $0.24$–$0.28$.

5. Signs. Every error and every splitting is positive: $E_{ns}(\tau) > E_{np}(\tau) > E_{nd}(\tau) > E_n$. For 1s this is guaranteed by (C10); in all 63 runs the minimum of $E_{1s}+\tfrac12$ is $8.4\times10^{-4}$. For the other states it is observed, not proven.

Extrapolation to $\tau\to0$ (Table 7). [N] Aitken $\Delta^2$ on the three smallest-$\tau$ values of $E_{nl}$ uses only the computed $E(\tau)$. Its uncertainty is taken as the change from the previous triple. The extrapolated values agree with the exact levels to within $0.6$–$1.2$ times that uncertainty, always from below. This is the expected bias, since the effective exponent is still rising. The error drops by a factor of 12 (3s, data only to $\tau = 1/32$) to 330 (3d) relative to the smallest-$\tau$ value.

[N] {{TABLE7}}

---
