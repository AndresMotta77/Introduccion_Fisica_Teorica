## 5. Result

(a) For $0 < u < \tau$, $D, \tau > 0$, and all $\mathbf x, \mathbf x' \in \mathbb R^3$, the normalised inner integrand $\rho_0(\mathbf x,\mathbf y;u)\rho_0(\mathbf y,\mathbf x';\tau-u)/\rho_0(\mathbf x,\mathbf x';\tau)$ is the Gaussian density of $\mathbf y$ with

$$
\text{mean } \mathbf m(u) = \frac{(\tau-u)\,\mathbf x + u\,\mathbf x'}{\tau},\qquad \text{covariance } \frac{2D\,u(\tau-u)}{\tau}\,\mathbb 1_3,
$$

(A6)–(A7). For each $u$, the inner integral divided by $\rho_0(\mathbf x,\mathbf x';\tau)$ is therefore $\mathbb E[V(\mathbf Y_u)]$ with $\mathbf Y_u$ distributed this way. Confidence: high. What would lower it: none of the three independent checks leaves room.

(b) For $V = -q^2/r$ ($q^2 > 0$; for $q^2 < 0$ read $|I_V|$):

- One-dimensional form (B7): $I_V(\mathbf x,\mathbf x') = -\tfrac12q^2\sqrt{\tau/D}\int_0^\pi d\varphi\,h\big(|\cos^2\tfrac\varphi2\,\mathbf x + \sin^2\tfrac\varphi2\,\mathbf x'|/(\sqrt{D\tau}\sin\varphi)\big)$, with $h(z) = \operatorname{erf}(z)/z$ and $h(0) = 2/\sqrt\pi$. The integrand is bounded by $2/\sqrt\pi$ and continuous on $(0,\pi)$.
- Finite everywhere, including $\mathbf x = \mathbf x' = 0$. $I_V$ is continuous, symmetric and rotation invariant.
- Value at the origin (B10): $I_V(0,0) = -q^2\sqrt{\pi\tau/D}$ (hydrogen: $-\sqrt{2\pi\tau}$).
- Uniform bound (B11): $-q^2\sqrt{\pi\tau/D} \le I_V < 0$. It is sharp, with equality only at the origin. Hence $\rho_0 \le w \le e^{q^2\sqrt{\pi\tau/D}}\rho_0$.
- As $|\mathbf x|, |\mathbf x'| \to 0$, (B14)–(B15): $I_V = -q^2\sqrt{\pi\tau/D} + (q^2/2D)(|\mathbf x| + |\mathbf x'|) + O(q^2\sqrt{\tau/D}\,\epsilon^2)$ with $\epsilon = \max(|\mathbf x|,|\mathbf x'|)/\sqrt{D\tau}$. The remainder has the explicit bound (B15), and the diagonal is known in closed form (B13). The linear term is a cusp whose coefficient equals Kato's $q^2/2D$.
- As $|\mathbf x|, |\mathbf x'| \to \infty$: $I_V = I_{\rm cl} + O(e^{-d^2/D\tau})$, with $I_{\rm cl} = -(q^2\tau/|\boldsymbol\Delta|)\ln\frac{|\mathbf x|+|\mathbf x'|+|\boldsymbol\Delta|}{|\mathbf x|+|\mathbf x'|-|\boldsymbol\Delta|}$ (B16)–(B17), where $d$ is the distance from the nucleus to the segment. At fixed $\boldsymbol\Delta$ this is $\simeq -2q^2\tau/(|\mathbf x|+|\mathbf x'|)$ (B18). In general $|I_V| = O(\ln M/M)$ with $M = \min(|\mathbf x|,|\mathbf x'|)$ (B20), and the logarithm is attained for $\mathbf x' = -\mathbf x$ (B19).

Confidence: high. The proofs are complete, and the one-dimensional form agrees with a direct quadrature of the three-dimensional definition to $2\times10^{-13}$ at eight points from the nucleus outwards. What would lower it: an error in the elementary Gaussian representation of $1/r$ that B2 relies on, which is not plausible.

(c) Hydrogen, $D = \tfrac12$, $q = 1$:
- $T_\tau$ is bounded and self-adjoint, $\|T_\tau\| \le e^{\sqrt{2\pi\tau}}$. It reduces to the radial operators $\mathcal K_l$ on $L^2((0,\infty),dr)$ with kernel (C6), each eigenvalue $(2l+1)$-fold degenerate (C5).
- The eigenvalues for $n\le3$ at nine values $\tau\in[1/32,1/2]$ are in Tables 1–2, with numerical uncertainty $\le 3\times10^{-12}$ hartree; 1s, 2s, 2p continue to $\tau = 1/256$ in Table 4.
- All levels lie above the exact ones, with the ordering $E_{ns} > E_{np} > E_{nd}$. The splittings (Table 3) are $2.3\times10^{-3}$ (2s–2p), $6.7\times10^{-4}$ (3s–3p) and $6.6\times10^{-5}$ (3p–3d) hartree at $\tau = 1/2$, falling to $1.0\times10^{-4}$, $3.0\times10^{-5}$ and $4.3\times10^{-7}$ at $\tau = 1/32$.
- Order of the error. In the requested range it is not a single power: effective exponents $1.0$–$1.3$ for s states, $1.74$–$1.90$ for p, $1.95$–$1.99$ for d. Extrapolated from the data, the asymptotic order is $3/2$ for s states and the $ns$–$np$ splittings ($\pm0.01$), and $2$ for $l\ge1$ and the 3p–3d splitting ($\pm0.02$).
- The $l\ge1$ coefficient agrees with $(D\tau^2/12)\langle|\nabla V|^2\rangle$ to $0.06\%$ (3d) and $1.7\%$ (2p). The s-state error scales as $1/n^3$, i.e. as $|\psi_{ns}(0)|^2$.
- Extrapolated levels (Table 7, Aitken, no use of the exact values) reproduce $E_n$ to $1.6\times10^{-6}$ (1s), $2\times10^{-7}$ (2s), $2.6\times10^{-6}$ (3s), $2\times10^{-10}$ (2p), $1.0\times10^{-8}$ (3p) and $7\times10^{-11}$ (3d) hartree, in each case within $1.2$ times the stated extrapolation uncertainty.

Domain of validity:
- $\tau \le 1/2$ (computed range $[1/256, 1/2]$ for 1s, 2s, 2p and $[1/32, 1/2]$ for $n = 3$).
- Box $R = 80$ (40 in the extension).
- The asymptotic orders are statements about the trend of the computed data, extrapolated by Aitken's method. They are not a proof.

Confidence:
- High for the eigenvalues and the effective exponents. They would move only if a systematic discretisation error shared by every variant existed; the harmonic control and the exploratory run with a different grid argue against one.
- Medium for the asymptotic orders $3/2$ and $2$. They would move if the increments of the local exponent stopped decaying geometrically at smaller $\tau$. Data at $\tau < 1/256$, or an analytic derivation of the $\tau^{3/2}$ term, would settle it.
- Low for the s-state coefficient $C \approx 0.24$–$0.28$.

---

## 6. Convergence check

Does the derivation reproduce the declared result?
- (a): yes. The mean and covariance are those declared in §1.
- (b): the erf form declared in §1 is reproduced. The value at the origin, the bound and the asymptotics were not part of my declared prior. They were obtained during planning and re-derived here, so there is no independent prior to compare them with.
- (c): partly.
  - The declared expectation (asymptotic order $3/2$ for s, $2$ for $l\ge1$, coefficient $(D\tau^2/12)\langle|\nabla V|^2\rangle$ for $l\ge1$, $E_{1s}(\tau) > -\tfrac12$) is consistent with the data, but only after extrapolation.
  - In the requested range, $\tau \in [1/32, 1/2]$, the measured effective orders (1.0–1.3 for s, 1.74–1.90 for p) are clearly not the declared ones. I had not anticipated how slowly the asymptotic regime is reached.
  - I report both. I believe the data for what they show directly: the effective exponents. The asymptotic numbers I hold at medium confidence, for the reason in §5.
  - The heuristic behind my expectation is the following, and it is [?] (not derived to the standard of §3). The exact kernel is $\rho = \rho_0\mathbb E e^{-S}$ with $S = \int_0^\tau V(\mathbf B_u)du$. The cumulant expansion gives $\rho = w\,e^{\frac12{\rm Var}S - \dots}$. For smooth $V$, ${\rm Var}\,S \simeq |\nabla V|^2\int_0^\tau\!\int_0^\tau 2D\min(u,u')(\tau-\max(u,u'))/\tau\,du\,du' = D\tau^3|\nabla V|^2/6$. So $w \simeq \rho\,e^{-D\tau^3|\nabla V|^2/12}$, i.e. $T_\tau \simeq e^{-\tau(H + D\tau^2|\nabla V|^2/12)}$, and first-order perturbation theory gives $\Delta E \simeq (D\tau^2/12)\langle|\nabla V|^2\rangle$.
  - For Coulomb, $\langle r^{-4}\rangle$ diverges for s states. Cutting the integral at $r \sim \sqrt{D\tau}$ gives $\tau^2/\sqrt\tau = \tau^{3/2}$, with weight $|\psi(0)|^2$. This is what the data show asymptotically ($1/n^3$ scaling, $p\to3/2$), but the heuristic itself is not a derivation.

Steps that someone who did not know the target might not have chosen as I did:
1. The substitution $t = \sin^2(\varphi/2)$ in (B6). Motivation: $b \propto [t(1-t)]^{1/2}$, and this is the standard substitution that removes inverse-square-root end-point singularities. Any substitution with $dt \propto [t(1-t)]^{1/2}d\varphi$ would do. Not forced, but natural.
2. Craig's identity in the diagonal closed form (B12)–(B13). I recognised $\int e^{-y^2/\sin^2\varphi}d\varphi$ as Craig's integral, and someone who did not would not find the closed form this way. The closed form is not needed for the leading behaviour, though: (B13a) needs only $\mathcal F' = \sqrt\pi\operatorname{erfc}$ and $\mathcal F(0) = 0$, which follow from (B5) by direct differentiation.
3. The decomposition (B13b), comparing $J(\mathbf x,\mathbf x')$ with $\tfrac12J(\mathbf x,\mathbf x) + \tfrac12J(\mathbf x',\mathbf x')$. I chose it because the planning boundary-layer computation had told me that each end of the bridge contributes $-|\mathbf x|/2D\tau$ independently and that the diagonal is exactly solvable. It is engineered for the known form of the answer. Its validity does not depend on that: the bound (B13c) is proven, and B5 checks (B14)–(B15) numerically down to $\epsilon = 10^{-5}$.
4. The variable $v$ in (C6). Motivation: $\rho_0 \propto e^{-|\mathbf x-\mathbf x'|^2/4D\tau}$ concentrates the $\mu$-integral near $\mu = 1$ with width $2D\tau/rr'$, and $v$ makes that weight $e^{-v}$. Not forced; C2 checks it against the plain $\mu$ form.
5. The far-field threshold (36, i.e. $\operatorname{erfc}6$) and the panel length $1.4\sqrt\tau$: tuning, verified by C4 and by the grid variants.
6. Aitken extrapolation of the local exponents. I chose it after seeing that the increments decay geometrically. A person expecting, for example, $\tau^{3/2}\ln\tau$ asymptotics would have fitted a different form and could have reported a different number. The three three-term model fits in `analyze_small.py` all fail by $10^5$–$10^8$ times the numerical uncertainty, so none of them is preferred by the data. This is the least forced step of the answer.
7. The harmonic potential as the control, and the generating-function derivation of its spectrum: standard choices, made because the Gaussian kernel is exactly solvable.

Would the derivation still run if the standard result were slightly different?
- (a), (b): the numerical checks compare with the problem's definition, not with my formulas. B2 compares (B7) with the three-dimensional definition at $10^{-13}$, and A2 and A3 compare the moments with raw kernels and raw paths. A changed power or factor would be caught: doubling the variance gives an 11.5 % discrepancy in B2, and a factor-2 covariance error gives $z = 277$ in A3. A different linear coefficient in (B14) would fail B5's direct slope measurement ($2.56756757$ against $q^2/2D = 2.56756757$).
- (c): the order is measured, not assumed, so a different true order would appear in Table 6. Where the conclusion could break unnoticed is the extrapolation. If the s-state asymptotics were $\tau^{3/2}\ln(1/\tau)$, the local exponents would approach $3/2$ with increment ratios tending to 1. Observed: a steady $0.884$–$0.887$ over six steps, which argues against a leading logarithm but cannot exclude subleading logarithms. If the $l\ge1$ coefficient were $(D\tau^2/24)$ or $(D\tau^2/6)\langle|\nabla V|^2\rangle$, the 3d ratio would come out $2$ or $0.5$ rather than $1.0006$, and I would have noticed.

---

## 7. Risk register

| Item | Tag | What it is | What happens if it is wrong |
|---|---|---|---|
| R1 | [R] | Feynman–Kac representation of $e^{-\tau H}$ for the Coulomb potential (§3.3.4); no locator retrieved. | Only the check (C10) loses its basis. No result changes. |
| R2 | [R] | Partial-wave content $l = N, N-2, \dots$ of the isotropic-oscillator shell, used for the expected values (C14) of the control. | The control would have failed (it passes at $10^{-14}$, and the mislabelled variant fails by 12 %). Low risk. |
| R3 | [S], {ver: tool, number not confirmed} | $\psi(\tfrac12) = -\gamma - 2\ln2$ (DLMF §5.4), in the constant of (B19). | Only the $O(1)$ constant in (B19) changes. B6(ii) confirms the constant numerically to $2.5\times10^{-7}$. |
| R4 | [A3] | Truncation to $[0,R]$, load-bearing for every number in (c). | Eigenvalues would depend on $R$. Measured: $\le 1.3\times10^{-13}$ between $R = 70$ and $80$; $5\times10^{-13}$ between $R = 40$ and $80$ for 1s, 2s, 2p. |
| R5 | [A4] | The top eigenvalues of each $\mathcal K_l$ are the bound states, labelled by node count (the prompt's definition of $n$). | Mislabelled states. Guarded by assertions on node counts in every run. |
| R6 | [A1] | Attractive sign, used to apply Tonelli without a finiteness assumption. | For $q^2 < 0$ every statement holds with $\vert I_V\vert $ and reversed sign. Not load-bearing. |
| R7 | model | Aitken extrapolation assumes geometric convergence of the local-exponent increments; it carries the asymptotic orders $3/2$ and $2$. | The asymptotic orders could differ, e.g. through log corrections at smaller $\tau$. The effective-exponent table stands regardless. |
| R8 | model | The s-state coefficient $C \approx 0.24$–$0.28$ comes from a drifting Aitken sequence. | The coefficient is simply not determined. Nothing else rests on it. |
| R9 | [A] | Numerical cut-offs not varied in the convergence study: band cut $(r-r')^2/4D\tau \le 40$, $v \le 46$, and the series for $h$ at $z < 10^{-4}$. | Analytic bounds: neglected entries $< e^{-40}$ relative and truncated $v$-weight $< e^{-46}$, both far below $u$; the series error is $< 10^{-25}$. A coding error in applying the cuts would not be caught by the variants, but would be caught by the harmonic control (same cuts) and by the exploratory run (different grid). |
| R10 | [?] | That the spectrum of $T_\tau$ above 1 is discrete and corresponds one-to-one to the hydrogen bound states, and that the essential spectrum lies in $[0,1]$. Not proven here. | Conceptual. The box computation does not depend on it, but the phrase "eigenvalue corresponding to a bound state" does. |
| R11 | [?] | The second-cumulant heuristic for the coefficient (§6). | It is used only to interpret the data, not to produce any reported number. |
| R12 | obs. | $E_{nl}(\tau) > E_n$ and $E_{ns} > E_{np} > E_{nd}$ for excited states are observed, not proven. Only 1s is covered by (C10). | Statement downgraded to an observation. |
| R13 | [R] | $\int_{-1}^1e^{z\mu}P_l(\mu)d\mu = 2i_l(z)$, used only as a reference value in C1. | C1's Bessel reference would be wrong. Its agreement with the direct $\mu$-sum at $10^{-12}$ makes this unlikely, and nothing in the result depends on it. |

No result rests on an [R] alone.

---

## 8. Sources

### Used

- NIST Digital Library of Mathematical Functions (DLMF), eqs. 7.2.1 and 7.2.2 (definitions of $\operatorname{erf}$ and $\operatorname{erfc}$). {ver: tool} Retrieval note: dlmf.nist.gov itself is not on this session's fetch allowlist. A web search returned the DLMF search page (dlmf.nist.gov/search), which quotes "7.2.1 erf z = 2/√π ∫₀^z e^{−t²} dt" and "7.2.2 erfc z = 2/√π ∫_z^∞ e^{−t²} dt = 1 − erf z" and states that erf z → 1 as z → ∞. The MaRDI portal page "DLMF:7.2.E2" gives the same formula for erfc.
- DLMF eq. 14.17.6 (orthogonality of Ferrers functions; with $m = 0$, $\int_{-1}^1P_lP_n\,dx = \delta_{ln}/(n+\tfrac12)$). {ver: tool} Retrieval note: MaRDI portal item Q5584, "DLMF:14.17.E6", read via search result. It gives $\int_{-1}^1\mathsf P^m_l\mathsf P^m_n\,dx = \frac{(n+m)!}{(n-m)!(n+1/2)}\delta_{l,n}$.
- DLMF eq. 14.30.8 (orthonormality of $Y_{lm}$). {ver: tool} Retrieval note: MaRDI portal item Q5667, "DLMF:14.30.E8": $\int_0^{2\pi}\int_0^\pi\overline{Y_{l_1,m_1}}Y_{l_2,m_2}\sin\theta\,d\theta\,d\phi = \delta_{l_1,l_2}\delta_{m_1,m_2}$.
- DLMF eq. 14.30.9 (addition theorem). {ver: tool} Retrieval note: fetched portal.mardi4nfdi.de/wiki/Formula:5668, labelled DLMF 14.30.E9: $\mathsf P_l(\cos\theta_1\cos\theta_2 + \sin\theta_1\sin\theta_2\cos(\phi_1-\phi_2)) = \frac{4\pi}{2l+1}\sum_{m=-l}^l\overline{Y_{l,m}(\theta_1,\phi_1)}Y_{l,m}(\theta_2,\phi_2)$.
- DLMF §5.4(ii), special values of $\psi$: $\psi(\tfrac12) = -\gamma - 2\ln2$. {ver: tool for the content; equation number not confirmed} Retrieval note: a mirror of the DLMF special-values page (web.mit.edu, Axiom documentation "Special Values and Extrema", Psi Function) lists $\psi(\tfrac12) = -\gamma - 2\ln 2$ without an equation number. I do not give one.
- Feynman–Kac formula for Coulomb-type potentials (§3.3.4). [R] {ver: no}. No locator. Used only for the check (C10).
- Shell structure of the isotropic harmonic oscillator ($N = 2n_r + l$). [R] {ver: no}. No locator. Used only for the expected values of the control, and tested by it.

### Consulted

- "Fonctions spéciales et polynômes orthogonaux: cours et exercices corrigés", arXiv:2011.06410, §5.1.5, eq. (5.11) (Legendre orthogonality); the author was not shown in the retrieved snippet and I do not supply one. {ver: tool} It appeared in a search result quoting eq. (5.11), $\int_{-1}^1P_lP_m\,dx = 2/(2l+1)$ for $l=m$ and $0$ otherwise. I read it only as corroboration of DLMF 14.17.6.
- Not retrieved and not consulted, per §5 of the prompt: Kole and De Raedt, Phys. Rev. E 64, 016704 (2001), arXiv:physics/0102015, and the GitHub repository AndresMotta77/Introduccion_Fisica_Teorica.

---

## 9. Open questions

1. An analytic derivation of the $\tau^{3/2}$ s-state term, and of its coefficient $C$ (data: roughly $0.24$–$0.28$, i.e. $\Delta E_{ns} \approx C\tau^{3/2}/n^3$). This needs a boundary-layer analysis of $w$ against the exact short-time Coulomb kernel within $r \lesssim \sqrt{D\tau}$ of the nucleus. Method: matched asymptotics with the known small-$r$ structure of the exact density matrix; check against the numbers in Tables 2 and 4.
2. A proof of the asymptotic orders, $3/2$ for s and $2$ for $l\ge1$, at the level of an operator estimate on $T_\tau - e^{-\tau H}$ restricted to angular momentum $l$. Method: Kato-class perturbation estimates; possibly the second-cumulant bound with a cut-off near the nucleus.
3. Data for $n = 3$ at $\tau < 1/32$. This needs $R \gtrsim 60$ and $N \sim 10^4$ radial nodes, i.e. a banded shift-invert eigensolver instead of dense `eigh`. It would turn the drifting 3s and 3p Aitken limits ($1.509$, $2.017$) into settled numbers.
4. An independent discretisation of $\mathcal K_l$, e.g. Galerkin in a Laguerre basis. All Nyström variants share the band cut, the $v$-cut and the same kernel routine, so this would remove the residual possibility (R9) of a systematic error common to all of them.
5. Spectral theory of $T_\tau$ (R10): that the essential spectrum is $[0,1]$ (or contained in it), and that the eigenvalues above 1 are in one-to-one correspondence with the hydrogen levels for small $\tau$.
6. Whether the observed ordering $E_{ns}(\tau) > E_{np}(\tau) > E_{nd}(\tau) > E_n$ can be proven, for example by a Perron–Frobenius argument in each partial wave (the $l\ge1$ kernels are not positive, so (C10) does not extend directly).
7. (B14) is proven for both arguments small. Whether the non-analytic part of $I_V$ near $\mathbf x = 0$ is exactly $(q^2/2D)|\mathbf x|$ for arbitrary fixed $\mathbf x'$ (the Kato cusp in one argument) would need a version of the bound (B13c) with $\mathbf x'$ large. The structure of the proof suggests it holds; I have not shown it.
