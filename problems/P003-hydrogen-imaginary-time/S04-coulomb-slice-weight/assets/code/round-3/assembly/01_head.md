# P003.S04 — The Coulomb slice weight: finiteness and the hydrogen levels

Answer, round 3 (`answer-3.md`): a full rewrite of `answer-2.md` after audit 2, as a final cleanup pass. The response to audit 1 is in §10 and the response to audit 2 in §11.

## 0. Run metadata

- Problem id: `P003.S04`
- Title: `The Coulomb slice weight: finiteness and the hydrogen levels`
- Date: 2026-11-26 (round 1: 2026-11-13; round 2: 2026-11-25)
- Solver: `claude-opus-5-5`, effort: not exposed to the model (to be filled in by the user), tools `code, web`, context `clean` (no project)
- Attachments: `CONVENTIONS.md` (v1.5)
- Templates: prompt0 `v1.3`, conventions `v1.5`
- Round: 3. Audit 1 (Gemini, version unknown, dated 2026-11-25): verdict `ACCEPT-WITH-FIXES`, findings F1.1–F1.6 (five MINOR, one NIT). Audit 2 (Gemini, version unknown, dated 2026-11-26): verdict `ACCEPT`, one finding F2.1 (NIT, three presentation items).
- Code and logs: every script and every log quoted in §4 is also delivered as a separate file (directories `r3/code/`, `r3/out/`). All verification code was re-run for this round into an emptied output directory; no round-1 or round-2 output is carried forward in §4.

---

## 1. Prior-knowledge declaration

1. Do I recognize the problem? Yes, in its general form. The weight $w = \rho_0\, e^{-I_V}$ is the first-cumulant (Jensen) approximation to the Feynman–Kac short-time kernel. The time-integrated potential is averaged over Brownian bridges from $\mathbf x$ to $\mathbf x'$, instead of being evaluated at the end points as in the primitive (Trotter) factorization. I associate its application to attractive Coulomb potentials with Kole and De Raedt, Phys. Rev. E 64, 016704 (2001). The prompt names that paper as off-limits, and I did not retrieve or consult it. What I recall of it is its existence and subject (a path-integral Monte Carlo scheme that is stable for Coulomb attraction because the bridge-averaged potential is finite), and that Jensen's inequality makes the approximate kernel a pointwise lower bound on the exact one. I do not recall any of its numbers: no energies, no table, no claimed order of convergence. I do not know the GitHub repository named in §5.

2. Standard results I believed before deriving:
   (a) The time-$u$ marginal of a Brownian bridge of duration $\tau$ and diffusion constant $D$ is Gaussian with mean $\mathbf x + (u/\tau)(\mathbf x' - \mathbf x)$ and covariance $2D\,u(\tau-u)/\tau$ times the identity.
   (b) The Gaussian average of $1/|\mathbf y|$ is $\operatorname{erf}(|\mathbf m|/\sqrt2\sigma)/|\mathbf m|$ (the potential of a Gaussian charge cloud, as in Ewald summation). Hence $I_V = -q^2\int_0^\tau du\, \operatorname{erf}(|\mathbf m(u)|/\sqrt{2}\sigma(u))/|\mathbf m(u)|$.
   I did not have the value at the origin, the uniform bound, or the small- and large-distance forms memorised. I obtained them while planning this answer and then re-derived them below.
   (c) For (c): for a smooth potential, the second cumulant gives a kernel error of order $\tau^3$ per slice, hence an energy error of order $\tau^2$. While planning, before computing anything, I estimated the coefficient as $(D\tau^2/12)\langle|\nabla V|^2\rangle$. Because $\langle r^{-4}\rangle$ diverges for s states, I expected the s-state error to scale as $\tau^{3/2}$ and the $l \ge 1$ errors as $\tau^2$. I also expected the accidental $n$-degeneracy to be lifted, and the 1s energy to approach the exact value from above (Jensen).

3. Standard routes. For (a): completing the square, as in the derivation of the Chapman–Kolmogorov property of the heat kernel. For (b): the shell (Newton) theorem in spherical coordinates. For (c): Legendre / spherical-harmonic expansion with the addition theorem, then a Nyström discretization of the radial integral operators. The background is the path-integral treatment of the density matrix (Feynman and Hibbs, Quantum Mechanics and Path Integrals, the chapter on statistical mechanics; Ceperley, Rev. Mod. Phys. 67, 279 (1995), for the pair-product idea). I did not consult these, and no locator from them is load-bearing.

4. What I am anchored on. Section 3c of the prompt is empty, so nothing from there. From my own recall and planning I am anchored on: the bridge moments (2a), the erf formula (2b), the expected exponents $3/2$ (s) and $2$ ($l\ge1$) with the coefficient $(D\tau^2/12)\langle|\nabla V|^2\rangle$ (2c), and the sign $E_{1s}(\tau) \ge -1/2$. The linear small-distance coefficient $q^2/2D$ in (b) I first computed by a boundary-layer integral while planning. Only afterwards did I notice that it equals the Kato cusp coefficient. The cusp interpretation is therefore a post-hoc recognition, not a guide to the derivation.

5. Round 2 addendum. Since round 1 I have read audit 1. Its independent recomputations (a separate hydrogen solver agreeing with Table 1 to $5\times10^{-13}$ at $\tau = 1/2$; a one-argument cusp slope of $0.99999590$ against $q^2/2D = 1$) are the auditor's, not mine, and I do not rely on them. Where I now make a related claim (the one-argument cusp, B7 in §4.3), it rests on my own computation. The derivations and numbers carried over from round 1 were not re-derived from scratch. Sections the audit froze are reproduced with only the localized symbol and macro edits that findings F1.5 and F1.6 ask for.

6. Round 3 addendum. Since round 2 I have read audit 2. It reports symbolic re-checks of the new (B16) factorizations and of the convexity derivative in (B20), and a web check of DLMF 18.12.15. Those are the auditor's computations, and I do not rely on them. Round 3 changes no derivation, statement or number: it removes the three presentation defects of F2.1 and re-runs the verification code.

---

## 2. Setup

### 2.1 Conventions

$\hbar = 1$. $\tau$ is an inverse energy, $D$ an energy times a length squared, $q^2$ an energy times a length; $\sqrt{D\tau}$ is a length and $q^2\sqrt{\tau/D}$ is dimensionless. In (a) and (b), $D$ and $q$ are general. In (c), $D = 1/2$, $q = 1$, lengths in bohr, energies in hartree. $\operatorname{erf}$ and $\operatorname{erfc}$ are defined as in DLMF eqs. 7.2.1–7.2.2: $\operatorname{erf} z = (2/\sqrt\pi)\int_0^z e^{-t^2}dt$, $\operatorname{erfc} = 1 - \operatorname{erf}$. $P_l$ is the Legendre polynomial and $Y_{lm}$ the orthonormal spherical harmonic (DLMF §14.30). LaTeX: the document uses `amsmath` and, for $\mathbb R$, $\gtrsim$ and $\lesssim$, `amssymb`; the identity matrix is written $\mathbf 1_3$ and upright subscripts use `\mathrm`.

### 2.2 Symbol table

Round 2 removes the overloads listed in audit finding F1.5. The renamed symbols are marked "(r2)".

| Symbol | Meaning |
|---|---|
| $\mathbf x, \mathbf x', \mathbf y$ | points of $\mathbb R^3$; $r = \vert\mathbf x\vert$, $r' = \vert\mathbf x'\vert$ |
| $\rho_0(\mathbf x,\mathbf x';t)$ | free kernel $(4\pi D t)^{-3/2}e^{-\vert\mathbf x-\mathbf x'\vert^2/4Dt}$ |
| $u \in (0,\tau)$, $s = \tau - u$ | intermediate time and its complement (§3.1 only) |
| $\Pi_u(\mathbf y)$ | (r2, was $P_u$) $\rho_0(\mathbf x,\mathbf y;u)\rho_0(\mathbf y,\mathbf x';s)/\rho_0(\mathbf x,\mathbf x';\tau)$, the bridge marginal |
| $\mathbf m(u)$, $\sigma^2(u)$, $\mathbf Y_u$ | mean, per-component variance and random point with law $\Pi_u$ |
| $\mathcal E(\mathbf y)$ | exponent in (A1) |
| $b(u)$ | $\sqrt2\,\sigma(u) = 2\sqrt{D u(\tau-u)/\tau}$ |
| $t = u/\tau$, $\varphi$ | dimensionless time, and $t = \sin^2(\varphi/2)$ |
| $a$ | $\vert\mathbf m\vert$, distance of the bridge mean from the nucleus |
| $h(z)$ | $\operatorname{erf}(z)/z$, $h(0) = 2/\sqrt\pi$ |
| $z(\varphi)$ | argument of $h$ in (B7) |
| $J(\mathbf x,\mathbf x')$ | $-I_V/(q^2\tau)$ |
| $\Phi(\rho)$, $\mathcal F$, $g(\rho)$ | diagonal function (B13), its numerator, and the remainder in (B13a) |
| $\rho_x, \rho_{x'}, \rho_\Delta$ | $\vert\mathbf x\vert/\sqrt{D\tau}$, $\vert\mathbf x'\vert/\sqrt{D\tau}$, $\vert\mathbf x'-\mathbf x\vert/\sqrt{D\tau}$ |
| $\epsilon$ | $\max(\vert\mathbf x\vert,\vert\mathbf x'\vert)/\sqrt{D\tau}$ in (B15) |
| $\mathcal R$, $R_I$ | remainders in (B13b)–(B13c) and in (B14) |
| $\boldsymbol\Delta$, $\delta$ | $\mathbf x' - \mathbf x$ and $\vert\boldsymbol\Delta\vert$ |
| $S$ | $\vert\mathbf x\vert + \vert\mathbf x'\vert$ in (B16), (B18) |
| $I_{\mathrm{cl}}$, $I_{\mathrm q}$ | classical straight-line part and erfc part of $I_V$, (B16)–(B17) ($I_{\mathrm q}$ was $E_{\mathrm q}$, r2) |
| $y_\parallel(t)$, $g_\pm(t)$, $d_L$ | component along $\boldsymbol\Delta$, the functions $\vert\mathbf y\vert \pm y_\parallel$, and the distance from the origin to the line through $\mathbf x, \mathbf x'$ (B16, r2) |
| $d$ | distance from the origin to the segment $[\mathbf x,\mathbf x']$ |
| $\kappa$ | $\vert\mathbf x\vert/\sqrt{D\tau}$ in (B19) |
| $\gamma_{\mathrm E}$ | Euler's constant (r2, was $\gamma$) |
| $M$, $t_*$, $\varepsilon_{\mathrm c}$, $\Psi_{\mathrm c}$, $\Xi$ | $\min(\vert\mathbf x\vert,\vert\mathbf x'\vert)$, foot parameter, cut, sliding-window integral and bounding function in (B20) |
| $c$, $F(c)$ | $\vert\mathbf x\vert/2\sqrt{D\tau}$ and the auxiliary integral in the diagonal closed form (§3.2.4) |
| dummy variables | $\eta$, $\xi$, $\varsigma$, $\omega$, $\vartheta$, $\theta$ are integration variables local to the line where they appear |
| $Q$, $\mathcal U_Q$ | (r2, was $R$, $U_R$) rotation and its action on functions |
| $\mu$, $\gamma$ | $\mu = \cos\gamma = \hat{\mathbf x}\cdot\hat{\mathbf x}'$; $\gamma$ is this angle only |
| $W(r,r',\mu)$ | $w$ as a function of $r, r', \mu$ (C1) |
| $P_l$, $Y_{lm}$ | Legendre polynomial; orthonormal spherical harmonic ($m$ is the magnetic index only) |
| $\chi(r)$, $\mathsf u(r)$ | (r2, was $R(r)$) radial factor of a partial wave, and the reduced radial function $\mathsf u = r\chi$ |
| $R_{nl}(r)$ | exact hydrogen radial functions (§4.5) |
| $w_l(r,r')$, $K_l(r,r')$, $\mathcal W_l$, $\mathcal K_l$ | Legendre coefficients of $w$; radial kernel $K_l = r r' w_l$; the corresponding radial operators |
| $v$, $v_{\mathrm{cut}}$ | $r r'(1-\mu)/2D\tau \in [0, rr'/D\tau]$; upper limit $\min(rr'/D\tau, 46)$ of its quadrature (r2, was $V_{\max}$) |
| $R$ | box radius (only meaning of $R$ in round 2) |
| $\ell_{\mathrm{pan}}$, $n_{\mathrm{pan}}$ | (r2, were $P$, $m$) panel length and Gauss–Legendre nodes per panel |
| $n_\varphi$, $n_v$ | numbers of Gauss–Legendre nodes in $\varphi$ and $v$ |
| $r_i$, $\omega_i$, $A^{(l)}$ | radial nodes, weights, Nyström matrix (C8) |
| $\Upsilon(\tau;n,l)$ | (r2, was $u$) numerical uncertainty (C9) |
| $T_\tau$, $\lambda_{nl}(\tau)$, $E_{nl}(\tau)$ | integral operator with kernel $w$; its eigenvalue for the state $(n,l)$; $-\tau^{-1}\ln\lambda_{nl}$ |
| $E_n$, $\Delta E$ | $-1/(2n^2)$ hartree (given, trusted); $E_{nl}(\tau) - E_n$ |
| $p_k$, $C_p$, $c_s$ | local exponent; coefficient in its fitted drift; s-state error coefficient (r2, was $C$) |
| $C$ | Schur constant $\sup_{\mathbf x}\int w\,d^3x'$ in §3.3.1 (only meaning) |
| $k$, $\alpha$, $\beta$, $\mathcal N$ | spring constant and the parameters of the oscillator kernel (C12) |
| $\mathcal G$, $\nu$, $\Theta$, $\lambda_{\mathrm G}$, $\zeta$, $\phi_n$ | (r2, were $\kappa_1$, $\gamma$, $\theta$, $\lambda_0$, $s$) one-dimensional oscillator kernel, its frequency parameter, eigenvalue ratio, top eigenvalue, generating-function variable, eigenfunctions |
| $H_n$, $N$, $n_r$, $\Lambda_{l,n_r}$ | Hermite polynomial; oscillator quantum number $n_1+n_2+n_3$; radial quantum number; oscillator eigenvalues (C14) |

### 2.3 The problem restated

For $\tau > 0$, $D > 0$ and a potential $V$, set

$$
I_V(\mathbf x,\mathbf x') = \int_0^\tau du\,\int d^3y\, \Pi_u(\mathbf y)\,V(\mathbf y), \qquad w(\mathbf x,\mathbf x') = \rho_0(\mathbf x,\mathbf x';\tau)\,e^{-I_V(\mathbf x,\mathbf x')}. \tag{0.1}
$$

This is the prompt's definition: the factor $1/\rho_0(\mathbf x,\mathbf x';\tau)$ does not depend on $\mathbf y$ or $u$ and has been moved inside. (a) asks for the law $\Pi_u$. (b) asks, for $V = -q^2/r$, for a one-dimensional representation, a proof of finiteness everywhere, the value at the origin, the asymptotics, and a uniform bound. (c) asks for the spectrum of the operator with kernel $w$ for hydrogen.

[A1] $V(\mathbf y) = -q^2/|\mathbf y|$ with $q^2 > 0$ (attractive) in (b) and (c). This buys $-V \ge 0$, which is what makes Tonelli's theorem applicable without any a-priori finiteness. With a repulsive sign, every bound below holds for $|I_V|$ with the sign of $I_V$ reversed; the finiteness argument is unchanged because it bounds $|V|$.

[A2] $\tau > 0$, $D > 0$, and $u \in (0,\tau)$ strictly inside the $u$-integral. The end points $u = 0, \tau$ have measure zero. At them $\Pi_u$ degenerates to a point mass, which is handled as a limit in §3.2.

---
