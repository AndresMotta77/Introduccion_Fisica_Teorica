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

## 3. Derivation

### 3.1 Part (a): the bridge marginal

Fix $u \in (0,\tau)$ and write $s = \tau - u > 0$. The two free kernels in the numerator of $\Pi_u$ have exponents whose sum is

$$
\mathcal E(\mathbf y) = -\frac{|\mathbf x - \mathbf y|^2}{4Du} - \frac{|\mathbf y - \mathbf x'|^2}{4Ds}. \tag{A1}
$$

[D] Expand both squares:

$$
\mathcal E(\mathbf y) = -\frac{1}{4D}\left[\frac{|\mathbf y|^2 - 2\mathbf x\cdot\mathbf y + |\mathbf x|^2}{u} + \frac{|\mathbf y|^2 - 2\mathbf x'\cdot\mathbf y + |\mathbf x'|^2}{s}\right]
= -\frac{1}{4D}\left[|\mathbf y|^2\Big(\frac1u + \frac1s\Big) - 2\mathbf y\cdot\Big(\frac{\mathbf x}{u} + \frac{\mathbf x'}{s}\Big) + \frac{|\mathbf x|^2}{u} + \frac{|\mathbf x'|^2}{s}\right]. \tag{A2}
$$

[D] Use $1/u + 1/s = (u+s)/(us) = \tau/(us)$ and $\mathbf x/u + \mathbf x'/s = (s\mathbf x + u\mathbf x')/(us)$, and define

$$
\mathbf m = \frac{s\,\mathbf x + u\,\mathbf x'}{\tau} = \frac{(\tau-u)\mathbf x + u\,\mathbf x'}{\tau}. \tag{A3}
$$

Then $\mathbf x/u + \mathbf x'/s = (\tau/(us))\,\mathbf m$, and the first two terms of (A2) are

$$
-\frac{\tau}{4Dus}\big(|\mathbf y|^2 - 2\mathbf y\cdot\mathbf m\big) = -\frac{\tau}{4Dus}|\mathbf y - \mathbf m|^2 + \frac{\tau}{4Dus}|\mathbf m|^2 .
$$

[D] The $\mathbf y$-independent remainder is

$$
\frac{\tau}{4Dus}|\mathbf m|^2 - \frac{1}{4D}\Big(\frac{|\mathbf x|^2}{u} + \frac{|\mathbf x'|^2}{s}\Big)
= \frac{1}{4Dus\tau}\Big[\,|s\mathbf x + u\mathbf x'|^2 - s\tau|\mathbf x|^2 - u\tau|\mathbf x'|^2\Big].
$$

Insert $\tau = u + s$ in the last two terms and expand the first:

$$
s^2|\mathbf x|^2 + 2us\,\mathbf x\cdot\mathbf x' + u^2|\mathbf x'|^2 - s(u+s)|\mathbf x|^2 - u(u+s)|\mathbf x'|^2
= -us|\mathbf x|^2 + 2us\,\mathbf x\cdot\mathbf x' - us|\mathbf x'|^2 = -us|\mathbf x - \mathbf x'|^2 .
$$

So the remainder equals $-|\mathbf x - \mathbf x'|^2/(4D\tau)$, which is exactly the exponent of $\rho_0(\mathbf x,\mathbf x';\tau)$. Collecting:

$$
\mathcal E(\mathbf y) = -\frac{|\mathbf y - \mathbf m|^2}{2\sigma^2} - \frac{|\mathbf x - \mathbf x'|^2}{4D\tau}, \qquad \sigma^2 = \frac{2Dus}{\tau} = \frac{2D\,u(\tau-u)}{\tau}. \tag{A4}
$$

[D] The prefactors combine as

$$
\frac{(4\pi Du)^{-3/2}(4\pi Ds)^{-3/2}}{(4\pi D\tau)^{-3/2}} = \Big(\frac{4\pi D\,us}{\tau}\Big)^{-3/2} = (2\pi\sigma^2)^{-3/2}. \tag{A5}
$$

Dividing the numerator of $\Pi_u$ by $\rho_0(\mathbf x,\mathbf x';\tau)$ cancels the second term of (A4). Hence

$$
\Pi_u(\mathbf y) = (2\pi\sigma^2)^{-3/2}\exp\!\Big(-\frac{|\mathbf y - \mathbf m(u)|^2}{2\sigma^2(u)}\Big), \tag{A6}
$$

the normalised Gaussian density with

$$
\text{mean } \mathbf m(u) = \mathbf x + \frac{u}{\tau}(\mathbf x' - \mathbf x), \qquad \text{covariance } \Sigma(u) = \frac{2D\,u(\tau-u)}{\tau}\,\mathbf 1_3 . \tag{A7}
$$

So, for each $u$, the inner integral divided by $\rho_0(\mathbf x,\mathbf x';\tau)$ is $\int d^3y\,\Pi_u(\mathbf y)V(\mathbf y) = \mathbb E[V(\mathbf Y_u)]$ with $\mathbf Y_u \sim \mathcal N(\mathbf m(u),\Sigma(u))$, as claimed. Integrating (A6) over $\mathbf y$ gives 1, which is the Chapman–Kolmogorov identity $\int d^3y\,\rho_0(\mathbf x,\mathbf y;u)\rho_0(\mathbf y,\mathbf x';\tau-u) = \rho_0(\mathbf x,\mathbf x';\tau)$; here it is a by-product, not an input. The mean moves linearly from $\mathbf x$ to $\mathbf x'$. The variance vanishes at both ends, peaks at $u = \tau/2$ with value $D\tau/2$, and is independent of $\mathbf x$ and $\mathbf x'$. As $u \to 0$ or $u \to \tau$, $\Pi_u$ tends weakly to a point mass at $\mathbf x$ or $\mathbf x'$ respectively.

Checks: A1 (symbolic identity of (A4)–(A5)), A2 (quadrature of the raw kernel product), A3 (importance-weighted free Brownian paths). See §4.2.

### 3.2 Part (b): the Coulomb potential

#### 3.2.1 Reduction to a $u$-integral of a Gaussian average

[D] Under [A1] the integrand $\Pi_u(\mathbf y)\,(-V(\mathbf y))$ is non-negative and measurable on $(0,\tau)\times\mathbb R^3$. By Tonelli's theorem the double integral in (0.1) equals the iterated integral in either order, as an element of $[0,\infty]$, with no finiteness assumed:

$$
-I_V(\mathbf x,\mathbf x') = q^2\int_0^\tau du\; \mathbb E\big[|\mathbf Y_u|^{-1}\big] \in [0,\infty]. \tag{B1}
$$

Lemma 1 (the function $h$). [D] Define $h(z) = \operatorname{erf}(z)/z$ for $z > 0$ and $h(0) = 2/\sqrt\pi$. Substituting $\eta = z\varsigma$ in $\operatorname{erf} z = (2/\sqrt\pi)\int_0^z e^{-\eta^2}d\eta$ gives

$$
h(z) = \frac{2}{\sqrt\pi}\int_0^1 e^{-z^2\varsigma^2}\,d\varsigma, \qquad z \ge 0. \tag{B2}
$$

From (B2):
(i) $0 < h(z) \le h(0) = 2/\sqrt\pi$, and $h$ is strictly decreasing on $[0,\infty)$, because the integrand is strictly decreasing in $z$ for every $\varsigma \in (0,1]$.
(ii) $h(z) \ge (2/\sqrt\pi)(1 - z^2/3)$, from $e^{-\xi} \ge 1 - \xi$.
(iii) $h'(z) = -(4z/\sqrt\pi)\int_0^1\varsigma^2e^{-z^2\varsigma^2}d\varsigma$ (differentiation under the integral; the $z$-derivative of the integrand is bounded by $2z$ on $[0,1]$), so $|h'(z)| \le 4z/(3\sqrt\pi)$.
(iv) $h(z) \le 1/z$, since $\operatorname{erf} \le 1$. (End of proof.)

Lemma 2 (Gaussian average of $1/|\mathbf y|$). [D] Let $\mathbf Y \sim \mathcal N(\mathbf m, \sigma^2\mathbf 1_3)$, $\sigma > 0$, $a = |\mathbf m|$. Then

$$
\mathbb E\big[|\mathbf Y|^{-1}\big] = \frac{\operatorname{erf}\!\big(a/(\sqrt2\sigma)\big)}{a}\quad (a > 0), \qquad \mathbb E\big[|\mathbf Y|^{-1}\big] = \sqrt{\frac{2}{\pi}}\,\frac1\sigma \quad (a = 0). \tag{B3}
$$

Proof. Rotate coordinates (an orthogonal change of variables, Jacobian 1) so that $\mathbf m = a\hat{\mathbf z}$, and use spherical coordinates $\mathbf y = r(\sin\theta\cos\phi,\sin\theta\sin\phi,\cos\theta)$, so that $|\mathbf y - \mathbf m|^2 = r^2 - 2ar\cos\theta + a^2$. For $a > 0$, with $c = \cos\theta$:

$$
\mathbb E\big[|\mathbf Y|^{-1}\big] = (2\pi\sigma^2)^{-3/2}\int_0^\infty r^2dr\,\frac1r\,e^{-(r^2+a^2)/2\sigma^2}\int_0^{2\pi}d\phi\int_{-1}^{1}dc\,e^{arc/\sigma^2}.
$$

The angular integral is $2\pi\,(\sigma^2/ar)\,(e^{ar/\sigma^2} - e^{-ar/\sigma^2})$. The factor $r^2\cdot r^{-1}\cdot r^{-1}$ leaves no power of $r$, and $-(r^2+a^2)/2\sigma^2 \pm ar/\sigma^2 = -(r \mp a)^2/2\sigma^2$. Therefore

$$
\mathbb E\big[|\mathbf Y|^{-1}\big] = \frac{(2\pi\sigma^2)^{-3/2}\,2\pi\sigma^2}{a}\int_0^\infty dr\,\Big[e^{-(r-a)^2/2\sigma^2} - e^{-(r+a)^2/2\sigma^2}\Big].
$$

Substitute $\xi = r - a$ in the first term and $\xi = r + a$ in the second:

$$
\int_0^\infty dr\,[\dots] = \int_{-a}^{\infty}e^{-\xi^2/2\sigma^2}d\xi - \int_{a}^{\infty}e^{-\xi^2/2\sigma^2}d\xi = \int_{-a}^{a}e^{-\xi^2/2\sigma^2}d\xi = 2\int_0^a e^{-\xi^2/2\sigma^2}d\xi .
$$

With $\xi = \sqrt2\sigma\,\eta$, $2\int_0^a e^{-\xi^2/2\sigma^2}d\xi = 2\sqrt2\sigma\int_0^{a/\sqrt2\sigma}e^{-\eta^2}d\eta = \sqrt{2\pi}\,\sigma\operatorname{erf}(a/\sqrt2\sigma)$ by DLMF 7.2.1. The prefactor is $(2\pi\sigma^2)^{-1/2}/a$, and the product is (B3). For $a = 0$ the angular integral is $4\pi$ and $\mathbb E = (2\pi\sigma^2)^{-3/2}\,4\pi\int_0^\infty r e^{-r^2/2\sigma^2}dr = (2\pi\sigma^2)^{-3/2}\,4\pi\sigma^2 = \sqrt{2/\pi}/\sigma$. This is also the $a\to0$ limit of the first expression, by Lemma 1. All integrands are non-negative, so every step is an identity in $[0,\infty]$; the results are finite. (End of proof.)

Write $a(u) = |\mathbf m(u)|$ and $b(u) = \sqrt2\,\sigma(u) = 2\sqrt{Du(\tau-u)/\tau}$. Lemma 2 in the form $\operatorname{erf}(a/b)/a = h(a/b)/b$, which also covers $a = 0$, turns (B1) into

$$
I_V(\mathbf x,\mathbf x') = -q^2\int_0^\tau du\;\frac{h\big(a(u)/b(u)\big)}{b(u)}. \tag{B4}
$$

#### 3.2.2 The one-dimensional integral

[D] First substitution: $u = \tau t$, $t \in (0,1)$, $du = \tau\,dt$. Then $\mathbf m = (1-t)\mathbf x + t\mathbf x'$ and $b = 2\sqrt{D\tau\,t(1-t)}$:

$$
I_V = -q^2\tau\int_0^1 dt\;\frac{h(a/b)}{b} = -q^2\tau\int_0^1 dt\;\frac{\operatorname{erf}\big(|(1-t)\mathbf x + t\mathbf x'|/b\big)}{|(1-t)\mathbf x + t\mathbf x'|}. \tag{B5}
$$

[D] Second substitution: $t = \sin^2(\varphi/2)$, $\varphi \in (0,\pi)$. Then $1 - t = \cos^2(\varphi/2)$, $dt = \sin(\varphi/2)\cos(\varphi/2)\,d\varphi = \tfrac12\sin\varphi\,d\varphi$, $t(1-t) = \sin^2(\varphi/2)\cos^2(\varphi/2) = \tfrac14\sin^2\varphi$, and since $\sin\varphi > 0$ on $(0,\pi)$,

$$
b = 2\sqrt{D\tau}\cdot\tfrac12\sin\varphi = \sqrt{D\tau}\,\sin\varphi, \qquad \frac{\tau\,dt}{b} = \frac{\tau\cdot\tfrac12\sin\varphi\,d\varphi}{\sqrt{D\tau}\,\sin\varphi} = \frac12\sqrt{\frac\tau D}\,d\varphi. \tag{B6}
$$

The Jacobian of $t\mapsto\varphi$ cancels the $1/b$ singularity at both ends exactly, leaving

$$
\boxed{\;I_V(\mathbf x,\mathbf x') = -\frac{q^2}{2}\sqrt{\frac\tau D}\int_0^\pi d\varphi\; h\big(z(\varphi)\big),\qquad z(\varphi) = \frac{\big|\cos^2(\varphi/2)\,\mathbf x + \sin^2(\varphi/2)\,\mathbf x'\big|}{\sqrt{D\tau}\,\sin\varphi}\;} \tag{B7}
$$

The integrand lies in $(0, 2/\sqrt\pi]$ for every $\varphi \in (0,\pi)$ and every $\mathbf x,\mathbf x'$. At $\varphi \to 0$ it tends to $0$ (like $\sqrt{D\tau}\,\varphi/|\mathbf x|$) if $\mathbf x \ne 0$, and to $2/\sqrt\pi$ if $\mathbf x = 0$; the end $\varphi\to\pi$ behaves in the same way with $\mathbf x'$. This is the form used for all numerical work below: Gauss–Legendre in $\varphi$, or adaptive quadrature with break points where $h$ switches from $2/\sqrt\pi$ to $1/z$.

#### 3.2.3 Finiteness, value at the origin, uniform bound

[D] From (B7) and Lemma 1(i),

$$
0 \le -I_V(\mathbf x,\mathbf x') \le \frac{q^2}{2}\sqrt{\frac\tau D}\cdot\pi\cdot\frac{2}{\sqrt\pi} = q^2\sqrt{\frac{\pi\tau}{D}} \qquad\text{for all }\mathbf x,\mathbf x'\in\mathbb R^3. \tag{B8}
$$

Every inequality used is justified as follows. Equation (B1) is an identity in $[0,\infty]$ by Tonelli (non-negative integrand, [A1]). Lemma 2 is an identity of finite numbers for each $u \in (0,\tau)$. Equations (B4)–(B7) are changes of variables in an integral of a non-negative function. The bound $h \le 2/\sqrt\pi$ is Lemma 1(i). Hence $I_V$ is finite for every $(\mathbf x,\mathbf x')$, including $\mathbf x = \mathbf x' = 0$, where $V$ itself is singular. In the original variables the same bound reads

$$
0 \le \frac{-1}{\rho_0(\mathbf x,\mathbf x';\tau)}\int d^3y\,\rho_0(\mathbf x,\mathbf y;u)V(\mathbf y)\rho_0(\mathbf y,\mathbf x';\tau-u) \le q^2\sqrt{\frac2\pi}\frac{1}{\sigma(u)} = \frac{q^2}{\sqrt{\pi D}}\sqrt{\frac{\tau}{u(\tau-u)}},\qquad \int_0^\tau\frac{du}{\sqrt{u(\tau-u)}} = \pi \tag{B9}
$$

(the last integral by $u = \tau\sin^2\theta$). So the only possible divergences of the $u$-integrand, at $u \to 0$ and $u \to \tau$ when an end point sits on the nucleus, are integrable inverse-square-root singularities. (B7) is that statement after the substitution.

[D] Value at the origin. If $\mathbf x = \mathbf x' = 0$ then $z(\varphi) \equiv 0$ and $h \equiv 2/\sqrt\pi$, so (B8) holds with equality:

$$
I_V(0,0) = -q^2\sqrt{\frac{\pi\tau}{D}} \qquad\big(\text{hydrogen: } -\sqrt{2\pi\tau}\big). \tag{B10}
$$

[D] Uniform bound, and where it is attained. (B8) is the uniform bound

$$
-q^2\sqrt{\frac{\pi\tau}{D}} \le I_V(\mathbf x,\mathbf x') < 0\quad\text{for all }\mathbf x,\mathbf x', \qquad\text{with equality on the left only at }\mathbf x = \mathbf x' = 0, \tag{B11}
$$

which by (B10) is sharp. If $(\mathbf x,\mathbf x') \ne (0,0)$, the segment $\varphi \mapsto \cos^2(\varphi/2)\mathbf x + \sin^2(\varphi/2)\mathbf x'$ meets the origin for at most one $\varphi$. Then $z > 0$ for almost every $\varphi$, so $h < 2/\sqrt\pi$ almost everywhere (Lemma 1(i)) and the inequality is strict. The maximum of $|I_V|$ is attained only at $\mathbf x = \mathbf x' = 0$. Consequences: $1 \le e^{-I_V} \le e^{q^2\sqrt{\pi\tau/D}}$ and $\rho_0 \le w \le e^{q^2\sqrt{\pi\tau/D}}\rho_0$. The integrand of (B7) is bounded by $2/\sqrt\pi$ and, for each $\varphi\in(0,\pi)$, continuous in $(\mathbf x,\mathbf x')$, so by dominated convergence $I_V$ is continuous on $\mathbb R^3\times\mathbb R^3$. By $t \leftrightarrow 1-t$ in (B5), $I_V(\mathbf x,\mathbf x') = I_V(\mathbf x',\mathbf x)$. Since $|(1-t)Q\mathbf x + tQ\mathbf x'| = |(1-t)\mathbf x + t\mathbf x'|$ for $Q \in O(3)$, $I_V(Q\mathbf x,Q\mathbf x') = I_V(\mathbf x,\mathbf x')$.

#### 3.2.4 Behaviour as $|\mathbf x|, |\mathbf x'| \to 0$

Diagonal, closed form. [D] For $\mathbf x' = \mathbf x \ne 0$, $a(t) = |\mathbf x|$ is constant, and (B5) with $c = |\mathbf x|/(2\sqrt{D\tau})$ reads $I_V(\mathbf x,\mathbf x) = -(q^2\tau/|\mathbf x|)\int_0^1dt\,\operatorname{erf}\big(c/\sqrt{t(1-t)}\big)$. The substitution $t = \sin^2(\varphi/2)$ followed by the symmetry $\varphi \to \pi - \varphi$ gives $\int_0^1 dt\,(\dots) = F(c) := \int_0^{\pi/2}\sin\varphi\,\operatorname{erf}(2c/\sin\varphi)\,d\varphi$. $F(0) = 0$, and differentiating under the integral (the derivative of the integrand is bounded by $4/\sqrt\pi$):

$$
F'(c) = \frac{4}{\sqrt\pi}\int_0^{\pi/2}e^{-4c^2/\sin^2\varphi}\,d\varphi .
$$

Craig's identity. [D] For $y \ge 0$,

$$
\int_0^{\pi/2}e^{-y^2/\sin^2\varphi}\,d\varphi = \frac\pi2\operatorname{erfc}(y). \tag{B12}
$$

Proof: $\pi^{-1}\iint_{\xi_1 > y}e^{-\xi_1^2-\xi_2^2}d\xi_1d\xi_2 = \pi^{-1/2}\int_y^\infty e^{-\xi^2}d\xi = \tfrac12\operatorname{erfc}(y)$. In polar coordinates the half-plane $\xi_1 > y$ is $\{|\vartheta| < \pi/2,\ r > y/\cos\vartheta\}$, and $\int_{y/\cos\vartheta}^\infty e^{-r^2}r\,dr = \tfrac12e^{-y^2/\cos^2\vartheta}$, so the same integral equals $\pi^{-1}\int_0^{\pi/2}e^{-y^2/\cos^2\vartheta}d\vartheta$. Setting $\vartheta = \pi/2 - \varphi$ completes the proof. (End of proof.)

Hence $F'(c) = 2\sqrt\pi\operatorname{erfc}(2c)$. Integrating by parts, $\int_0^Y\operatorname{erfc}(\eta)\,d\eta = Y\operatorname{erfc}Y + (1 - e^{-Y^2})/\sqrt\pi$, so $F(c) = \sqrt\pi\int_0^{2c}\operatorname{erfc} = 1 - e^{-4c^2} + 2\sqrt\pi\,c\,\operatorname{erfc}(2c)$. With $\rho = 2c = |\mathbf x|/\sqrt{D\tau}$, and using $q^2\tau/|\mathbf x| = q^2\sqrt{\tau/D}/\rho$,

$$
I_V(\mathbf x,\mathbf x) = -\frac{q^2\tau}{|\mathbf x|}\Big[1 - e^{-\rho^2} + \sqrt\pi\,\rho\,\operatorname{erfc}\rho\Big] = -q^2\sqrt{\frac\tau D}\;\Phi(\rho),\qquad \Phi(\rho) = \frac{1 - e^{-\rho^2} + \sqrt\pi\rho\operatorname{erfc}\rho}{\rho}. \tag{B13}
$$

[D] Bounds on $\Phi$. Let $\mathcal F(\rho) = 1 - e^{-\rho^2} + \sqrt\pi\rho\operatorname{erfc}\rho$. Then $\mathcal F'(\rho) = 2\rho e^{-\rho^2} + \sqrt\pi\operatorname{erfc}\rho - 2\rho e^{-\rho^2} = \sqrt\pi\operatorname{erfc}\rho$, and $\mathcal F(0) = 0$. So $\Phi(\rho) = \sqrt\pi - (\sqrt\pi/\rho)\int_0^\rho\operatorname{erf}(\eta)\,d\eta$. From $1 - \eta^2 \le e^{-\eta^2} \le 1$ follows $(2/\sqrt\pi)(\eta - \eta^3/3) \le \operatorname{erf}\eta \le (2/\sqrt\pi)\eta$, hence $\rho - \rho^3/6 \le (\sqrt\pi/\rho)\int_0^\rho\operatorname{erf} \le \rho$, and

$$
\Phi(\rho) = \sqrt\pi - \rho + g(\rho), \qquad 0 \le g(\rho) \le \rho^3/6 \quad (\rho \ge 0). \tag{B13a}
$$

Off the diagonal. [D] Let $J = -I_V/(q^2\tau) = \int_0^1 dt\,h(a/b)/b$ from (B5). Because $b(t) = b(1-t)$, $J(\mathbf x,\mathbf x) = 2\int_0^{1/2}dt\,h(|\mathbf x|/b)/b$. Hence

$$
J(\mathbf x,\mathbf x') - \tfrac12J(\mathbf x,\mathbf x) - \tfrac12J(\mathbf x',\mathbf x') = \int_0^{1/2}\frac{dt}{b}\Big[h\big(\tfrac ab\big) - h\big(\tfrac{|\mathbf x|}{b}\big)\Big] + \int_{1/2}^1\frac{dt}{b}\Big[h\big(\tfrac ab\big) - h\big(\tfrac{|\mathbf x'|}{b}\big)\Big] =: \mathcal R. \tag{B13b}
$$

On $[0,\tfrac12]$, $a(t) = |\mathbf x + t\boldsymbol\Delta|$, so $|a - |\mathbf x|| \le t|\boldsymbol\Delta|$ and $\max(a,|\mathbf x|) \le |\mathbf x| + t|\boldsymbol\Delta|$ (triangle inequality). By the mean value theorem and Lemma 1(iii),

$$
\Big|h\big(\tfrac ab\big) - h\big(\tfrac{|\mathbf x|}b\big)\Big| \le \frac{4}{3\sqrt\pi}\,\frac{|\mathbf x| + t|\boldsymbol\Delta|}{b}\cdot\frac{t|\boldsymbol\Delta|}{b}.
$$

With $b^3 = 8(D\tau)^{3/2}[t(1-t)]^{3/2}$ and the two integrals (substitute $t = \sin^2\theta$, $\theta \in [0,\pi/4]$)

$$
\int_0^{1/2}t^{-1/2}(1-t)^{-3/2}dt = \int_0^{\pi/4}\frac{2\,d\theta}{\cos^2\theta} = 2, \qquad \int_0^{1/2}t^{1/2}(1-t)^{-3/2}dt = \int_0^{\pi/4}2\tan^2\theta\,d\theta = 2 - \frac\pi2,
$$

the first half of (B13b) is bounded by $(4/3\sqrt\pi)\,(8(D\tau)^{3/2})^{-1}\,[2|\mathbf x||\boldsymbol\Delta| + (2-\pi/2)|\boldsymbol\Delta|^2]$. The second half gives the same with $|\mathbf x'|$, using $a = |\mathbf x' + (1-t)(\mathbf x - \mathbf x')|$. Adding,

$$
|\mathcal R| \le \frac{|\boldsymbol\Delta|\,\big(|\mathbf x| + |\mathbf x'| + (2-\tfrac\pi2)|\boldsymbol\Delta|\big)}{3\sqrt\pi\,(D\tau)^{3/2}}. \tag{B13c}
$$

[D] Combine (B13)–(B13c): $J(\mathbf x,\mathbf x) = \Phi(\rho_x)/\sqrt{D\tau}$, and $q^2\tau\,\rho_x/(2\sqrt{D\tau}) = q^2|\mathbf x|/(2D)$. Therefore

$$
\boxed{\;I_V(\mathbf x,\mathbf x') = -q^2\sqrt{\frac{\pi\tau}{D}} + \frac{q^2}{2D}\big(|\mathbf x| + |\mathbf x'|\big) + R_I\;} \tag{B14}
$$

$$
|R_I| \le q^2\sqrt{\frac\tau D}\left[\frac{\rho_x^3 + \rho_{x'}^3}{12} + \frac{\rho_\Delta\big(\rho_x + \rho_{x'} + (2-\tfrac\pi2)\rho_\Delta\big)}{3\sqrt\pi}\right] = O\!\Big(q^2\sqrt{\tfrac\tau D}\,\epsilon^2\Big),\quad \epsilon = \frac{\max(|\mathbf x|,|\mathbf x'|)}{\sqrt{D\tau}}. \tag{B15}
$$

The correction is linear in $|\mathbf x|$ and $|\mathbf x'|$, with no term analytic in the components, so $e^{-I_V}$ has a cusp at the nucleus in each argument. To first order, $e^{-I_V} = e^{q^2\sqrt{\pi\tau/D}}\big[1 - (q^2/2D)(|\mathbf x| + |\mathbf x'|) + O(\epsilon^2)\big]$. On the diagonal, $\rho_\Delta = 0$ and the remainder is $O(\epsilon^3)$.

Remark (interpretation, [D] for the cusp relation itself). An s-wave eigenfunction of $H = -D\nabla^2 - q^2/r$ that is regular at the origin satisfies $-D(\chi'' + 2\chi'/r) - q^2\chi/r = E\chi$, with $\chi$ its radial factor. Multiplying by $r$ and letting $r \to 0$ gives $\chi'(0)/\chi(0) = -q^2/(2D)$, which is Kato's cusp condition. The coefficient in (B14) is the same: the approximate kernel carries the exact eigenfunctions' cusp in each argument. For hydrogen this is $-1$, confirmed for $R_{10}, R_{20}, R_{30}$ in §4.5. As declared in §1, I noticed this after computing the coefficient. Nothing below depends on the interpretation.

#### 3.2.5 Behaviour as $|\mathbf x|, |\mathbf x'| \to \infty$

Segment far from the nucleus. [D] Split $\operatorname{erf} = 1 - \operatorname{erfc}$ in (B5):

$$
I_V = I_{\mathrm{cl}} + I_{\mathrm q},\qquad I_{\mathrm{cl}} = -q^2\tau\int_0^1\frac{dt}{|\mathbf x + t\boldsymbol\Delta|},\qquad I_{\mathrm q} = q^2\tau\int_0^1dt\,\frac{\operatorname{erfc}(a/b)}{a} \ge 0.
$$

[D] $I_{\mathrm{cl}}$ in closed form (round 2: rewritten to cover the collinear case of audit finding F1.2(1)). Assume the origin is not on the closed segment $[\mathbf x,\mathbf x']$, so that $f(t) := |\mathbf x + t\boldsymbol\Delta| > 0$ on $[0,1]$. If $\boldsymbol\Delta = 0$ the integrand is constant and $I_{\mathrm{cl}} = -q^2\tau/|\mathbf x|$. Otherwise let $\delta = |\boldsymbol\Delta| > 0$, $\mathbf y(t) = \mathbf x + t\boldsymbol\Delta$, and $y_\parallel(t) = \mathbf y(t)\cdot\boldsymbol\Delta/\delta$, the signed component of $\mathbf y$ along $\boldsymbol\Delta$. Define

$$
g_\pm(t) = f(t) \pm y_\parallel(t) \ge 0,\qquad g_+(t)\,g_-(t) = f^2 - y_\parallel^2 = d_L^2,
$$

where $d_L$ is the distance from the origin to the line through $\mathbf x$ and $\mathbf x'$. From $f' = \mathbf y\cdot\boldsymbol\Delta/f = \delta y_\parallel/f$ and $y_\parallel' = \delta$,

$$
g_\pm' = \frac{\delta y_\parallel}{f} \pm \delta = \pm\frac{\delta}{f}\,(f \pm y_\parallel) = \pm\frac{\delta}{f}\,g_\pm .
$$

This linear equation gives $g_\pm(t) = g_\pm(0)\exp\big(\pm\int_0^t\delta\,dt'/f\big)$. So either $g_\pm \equiv 0$ on $[0,1]$, or $g_\pm > 0$ on all of $[0,1]$, according to whether $g_\pm(0) = 0$. Where $g_\pm > 0$, $\frac{d}{dt}\ln g_\pm = \pm\delta/f$, and integrating over $[0,1]$:

$$
\int_0^1\frac{dt}{f} = \frac1\delta\ln\frac{g_+(1)}{g_+(0)}\quad\text{if } g_+(0) > 0,\qquad \int_0^1\frac{dt}{f} = \frac1\delta\ln\frac{g_-(0)}{g_-(1)}\quad\text{if } g_-(0) > 0.
$$

The end values follow from $r = |\mathbf x|$, $r' = |\mathbf x'|$ and $2\mathbf x\cdot\mathbf x' = r^2 + r'^2 - \delta^2$. These give $\delta y_\parallel(1) = \boldsymbol\Delta\cdot\mathbf x' = r'^2 - \mathbf x\cdot\mathbf x' = (r'^2 - r^2 + \delta^2)/2$ and $\delta y_\parallel(0) = \boldsymbol\Delta\cdot\mathbf x = \mathbf x\cdot\mathbf x' - r^2 = (r'^2 - r^2 - \delta^2)/2$. Hence

$$
\begin{aligned}
2\delta\,g_+(1) &= 2\delta r' + r'^2 - r^2 + \delta^2 = (r'+\delta)^2 - r^2 = (r' - r + \delta)(r' + r + \delta),\\
2\delta\,g_+(0) &= 2\delta r + r'^2 - r^2 - \delta^2 = r'^2 - (r-\delta)^2 = (r' - r + \delta)(r' + r - \delta),\\
2\delta\,g_-(0) &= 2\delta r - r'^2 + r^2 + \delta^2 = (r+\delta)^2 - r'^2 = (r - r' + \delta)(r + r' + \delta),\\
2\delta\,g_-(1) &= 2\delta r' - r'^2 + r^2 - \delta^2 = r^2 - (r'-\delta)^2 = (r - r' + \delta)(r + r' - \delta).
\end{aligned}
$$

Let $S = r + r'$. By the triangle inequality, $r' - r + \delta \ge 0$, $r - r' + \delta \ge 0$, and $S - \delta > 0$, the last strictly because the origin is not on the segment. The two factors $r' - r + \delta$ and $r - r' + \delta$ cannot both vanish, since their sum is $2\delta > 0$.
- If $r' - r + \delta > 0$, then $g_+(0) > 0$, the first form applies, and the factor $(r' - r + \delta)$ cancels.
- If $r' - r + \delta = 0$, i.e. $\mathbf x'$ lies on the segment from $0$ to $\mathbf x$ (same ray, $|\mathbf x'| < |\mathbf x|$), then $g_+ \equiv 0$. This is exactly where the round-1 single-antiderivative form became $0/0$. Here $r - r' + \delta = 2\delta > 0$, so $g_-(0) > 0$, the second form applies, and the factor $(r - r' + \delta)$ cancels.

Both cases give the same result:

$$
I_{\mathrm{cl}}(\mathbf x,\mathbf x') = -\frac{q^2\tau}{|\boldsymbol\Delta|}\ln\frac{|\mathbf x| + |\mathbf x'| + |\boldsymbol\Delta|}{|\mathbf x| + |\mathbf x'| - |\boldsymbol\Delta|}\qquad(\to -q^2\tau/|\mathbf x| \text{ as } \boldsymbol\Delta\to0). \tag{B16}
$$

If the origin lies on the closed segment, then $S = \delta$ and $I_{\mathrm{cl}} = -\infty$: the classical straight-line integral diverges logarithmically. $I_V$ itself stays finite by (B11), because $I_{\mathrm q}$ then compensates; this is the case treated in (B19). The collinear cases are checked numerically in B6(iii), including the round-1 $0/0$ configuration.

[D] The quantum correction. For $z > 0$, $\operatorname{erfc}z = (2/\sqrt\pi)\int_z^\infty e^{-\eta^2}d\eta \le (2/\sqrt\pi)\int_z^\infty(\eta/z)e^{-\eta^2}d\eta = e^{-z^2}/(\sqrt\pi z)$. Let $d = \min_t a(t) > 0$ be the distance from the origin to the segment. Since $b^2 = 4D\tau t(1-t) \le D\tau$:

$$
0 \le I_{\mathrm q} \le q^2\tau\int_0^1dt\,\frac{b\,e^{-a^2/b^2}}{\sqrt\pi\,a^2} \le \frac{q^2\tau\sqrt{D\tau}}{\sqrt\pi\,d^2}\,e^{-d^2/D\tau}. \tag{B17}
$$

So once the segment is a few $\sqrt{D\tau}$ from the nucleus, $I_V$ equals the classical straight-line average (B16) up to exponentially small terms. The Gaussian smearing produces no power-law correction there because $1/r$ is harmonic off the origin (Newton's theorem: the smeared potential at distance $a$ is the unsmeared one minus the erfc tail). For $|\mathbf x|,|\mathbf x'| \to \infty$ at fixed $\boldsymbol\Delta$, expanding (B16) in $\delta/S$ with $S = |\mathbf x| + |\mathbf x'|$ (using $\ln\frac{1+\xi}{1-\xi} = 2\xi + 2\xi^3/3 + \dots$) gives

$$
I_V(\mathbf x,\mathbf x') = -\frac{2q^2\tau}{S}\Big[1 + \frac{\delta^2}{3S^2} + O\Big(\frac{\delta^4}{S^4}\Big)\Big] + O\big(e^{-d^2/D\tau}\big) \to 0. \tag{B18}
$$

The free factor $\rho_0$ in $w$ restricts $\delta$ to a few $\sqrt{D\tau}$, so this is the relevant regime for the kernel at large distances, where $w \simeq \rho_0\,e^{-\tau V(\bar{\mathbf x})}$ with $\bar{\mathbf x}$ the midpoint.

Segment through the nucleus. [D] If $\mathbf x' = -\mathbf x$, then $a(t) = |\mathbf x||1-2t|$. By the symmetry $t \leftrightarrow 1-t$ and $\varsigma = 1 - 2t$ (so $t(1-t) = (1-\varsigma^2)/4$, $b = \sqrt{D\tau(1-\varsigma^2)}$, $dt = d\varsigma/2$ with orientation absorbed), with $\kappa = |\mathbf x|/\sqrt{D\tau}$,

$$
I_V(\mathbf x,-\mathbf x) = -\frac{q^2\tau}{|\mathbf x|}\int_0^1\frac{d\varsigma}{\varsigma}\operatorname{erf}\Big(\frac{\kappa\varsigma}{\sqrt{1-\varsigma^2}}\Big).
$$

Write the integral as $\int_0^\kappa\frac{d\eta}{\eta}\operatorname{erf}\eta + \int_0^\kappa\frac{d\eta}{\eta}\big[\operatorname{erf}(\eta/\sqrt{1-\eta^2/\kappa^2}) - \operatorname{erf}\eta\big]$ with $\eta = \kappa\varsigma$. The second term tends to $0$ as $\kappa\to\infty$ by dominated convergence. For each fixed $\eta$ the bracket tends to $0$. It is non-negative and bounded by $\operatorname{erfc}\eta$. For $\eta \le \kappa/2$, the mean value theorem with $\operatorname{erf}' \le (2/\sqrt\pi)e^{-\eta^2}$ on $[\eta,\infty)$, together with $1/\sqrt{1-\xi} - 1 \le \xi$ for $0 \le \xi \le 1/4$, bounds it by $(2/\sqrt\pi)e^{-\eta^2}\eta^3/\kappa^2$. So for $\kappa \ge 2$ the integrand $[\dots]/\eta$ is dominated by the $\kappa$-independent integrable function $(2/\sqrt\pi)e^{-\eta^2}\eta^2/4 + \operatorname{erfc}(\eta)\,\mathbf 1_{\eta\ge1}$. The first term, integrated by parts, is $\operatorname{erf}(\kappa)\ln\kappa - (2/\sqrt\pi)\int_0^\kappa e^{-\eta^2}\ln\eta\,d\eta \to \ln\kappa - (2/\sqrt\pi)\int_0^\infty e^{-\eta^2}\ln\eta\,d\eta$. With $\eta^2 = \omega$, $\int_0^\infty e^{-\eta^2}\ln\eta\,d\eta = \tfrac14\Gamma'(\tfrac12) = \tfrac14\sqrt\pi\,\psi(\tfrac12)$, and [S] $\psi(\tfrac12) = -\gamma_{\mathrm E} - 2\ln2$, with $\gamma_{\mathrm E}$ Euler's constant (specialfunctionswiki, page "Digamma at 1/2"; the DLMF equation number could not be retrieved, see §8). The constant is also checked numerically in B6(ii). Hence

$$
I_V(\mathbf x,-\mathbf x) = -\frac{q^2\tau}{|\mathbf x|}\Big[\ln\frac{|\mathbf x|}{\sqrt{D\tau}} + \frac{\gamma_{\mathrm E}}2 + \ln2 + o(1)\Big]. \tag{B19}
$$

General decay. [D] Let $M = \min(|\mathbf x|,|\mathbf x'|)$ and assume $\boldsymbol\Delta \ne 0$ (for $\boldsymbol\Delta = 0$, $a \equiv |\mathbf x| = M$ and Lemma 1(iv) gives $|I_V| \le q^2\tau\int_0^1dt/a = q^2\tau/M$ directly). From (B5), $|I_V| = q^2\tau\int_0^1dt\,h(a/b)/b$. Lemma 1(iv) gives $h(a/b)/b \le 1/a$, and Lemma 1(i) gives $h(a/b)/b \le (2/\sqrt\pi)/b$. Hence

$$
|I_V| \le q^2\tau\int_0^1dt\,\min\Big\{\frac1{a(t)},\ \frac{2}{\sqrt\pi\,b(t)}\Big\}.
$$

Let $t_*$ be the parameter of the foot of the perpendicular from $0$ to the line $t\mapsto\mathbf x + t\boldsymbol\Delta$, and $d_L$ the distance from $0$ to that line. Then $a(t)^2 = d_L^2 + \delta^2(t-t_*)^2$, with $|\mathbf x|^2 = a(0)^2$ and $|\mathbf x'|^2 = a(1)^2$.

(i) $t_* \notin [0,1]$. Then $a(t)^2$ is monotonic on $[0,1]$, so $a(t) \ge \min(a(0),a(1)) = M$ there, and $|I_V| \le q^2\tau\int_0^1dt/M = q^2\tau/M$.

(ii) $t_* \in [0,1]$ and $d_L \ge M/2$. Then $a(t) \ge d_L \ge M/2$, and $|I_V| \le 2q^2\tau/M$.

(iii) $t_* \in [0,1]$ and $d_L < M/2$. From $|\mathbf x|^2 = d_L^2 + \delta^2t_*^2 \ge M^2$ and $d_L^2 < M^2/4$ follows $\delta^2t_*^2 > \tfrac34M^2$, i.e. $\delta t_* > \tfrac{\sqrt3}2M$. In the same way $|\mathbf x'|^2 = d_L^2 + \delta^2(1-t_*)^2$ gives $\delta(1-t_*) > \tfrac{\sqrt3}2M$. Adding, $\delta > \sqrt3\,M$.
Now assume $M \ge 2\sqrt{D\tau/3}$ and set $\varepsilon_{\mathrm c} = D\tau/\delta^2$. Then $\delta > \sqrt3M \ge 2\sqrt{D\tau}$, so $\varepsilon_{\mathrm c} < \tfrac14$. Moreover

$$
t_* - \varepsilon_{\mathrm c} > \frac{\sqrt3M}{2\delta} - \frac{D\tau}{\delta^2} = \frac1\delta\Big[\frac{\sqrt3}{2}M - \frac{D\tau}{\delta}\Big] > \frac1\delta\Big[\frac{\sqrt3}{2}M - \frac{D\tau}{\sqrt3M}\Big] \ge 0,
$$

because $\tfrac{\sqrt3}2M \ge D\tau/(\sqrt3M) \iff M^2 \ge \tfrac23D\tau$, which holds since $M^2 \ge \tfrac43D\tau$. The same argument with $1 - t_*$ gives $t_* + \varepsilon_{\mathrm c} < 1$. Hence $A := [t_* - \varepsilon_{\mathrm c},\,t_* + \varepsilon_{\mathrm c}] \subset [0,1]$; let $B = [0,1]\setminus A$.

On $A$, use the second entry of the minimum. The function $1/b(t) = [4D\tau\,t(1-t)]^{-1/2}$ is symmetric about $t = \tfrac12$ and convex on $(0,1)$, since $\frac{d^2}{dt^2}[t(1-t)]^{-1/2} = \tfrac34[t(1-t)]^{-5/2}(1-2t)^2 + [t(1-t)]^{-3/2} > 0$. For $\Psi_{\mathrm c}(t_0) = \int_{t_0}^{t_0+2\varepsilon_{\mathrm c}}dt/b$ on $t_0 \in [0, 1-2\varepsilon_{\mathrm c}]$, $\Psi_{\mathrm c}''(t_0) = (1/b)'(t_0+2\varepsilon_{\mathrm c}) - (1/b)'(t_0) \ge 0$, since $(1/b)'$ is increasing. So $\Psi_{\mathrm c}$ is convex and attains its maximum at an end point, and $\Psi_{\mathrm c}(0) = \Psi_{\mathrm c}(1 - 2\varepsilon_{\mathrm c})$ by symmetry. Therefore $\int_A dt/b \le \Psi_{\mathrm c}(0) = \int_0^{2\varepsilon_{\mathrm c}}dt/b$. For $t \le 2\varepsilon_{\mathrm c} < \tfrac12$ we have $1 - t > \tfrac12$, hence $b(t) \ge 2\sqrt{D\tau\,t/2} = \sqrt{2D\tau t}$, and

$$
\int_A\frac{2\,dt}{\sqrt\pi\,b} \le \frac{2}{\sqrt\pi}\int_0^{2\varepsilon_{\mathrm c}}\frac{dt}{\sqrt{2D\tau t}} = \frac{2}{\sqrt\pi}\cdot\frac{2\sqrt{2\varepsilon_{\mathrm c}}}{\sqrt{2D\tau}} = \frac{4}{\sqrt\pi}\sqrt{\frac{\varepsilon_{\mathrm c}}{D\tau}} = \frac{4}{\sqrt\pi\,\delta}.
$$

On $B$, use the first entry: $a(t) \ge \delta|t - t_*|$, so

$$
\int_B\frac{dt}{a} \le \frac1\delta\Big[\int_0^{t_*-\varepsilon_{\mathrm c}}\frac{dt}{t_* - t} + \int_{t_*+\varepsilon_{\mathrm c}}^1\frac{dt}{t - t_*}\Big] = \frac1\delta\Big[\ln\frac{t_*}{\varepsilon_{\mathrm c}} + \ln\frac{1-t_*}{\varepsilon_{\mathrm c}}\Big] = \frac1\delta\ln\frac{t_*(1-t_*)}{\varepsilon_{\mathrm c}^2} \le \frac1\delta\ln\frac{1}{4\varepsilon_{\mathrm c}^2},
$$

using $t_*(1-t_*) \le \tfrac14$. With $\varepsilon_{\mathrm c} = D\tau/\delta^2$, $\ln\big(1/(4\varepsilon_{\mathrm c}^2)\big) = 4\ln(\delta/\sqrt{D\tau}) - 2\ln2$. Adding the two pieces:

$$
|I_V| \le \frac{4q^2\tau}{\delta}\Big[\ln\frac{\delta}{\sqrt{D\tau}} + \frac{1}{\sqrt\pi} - \frac{\ln2}{2}\Big] \le q^2\tau\,\Xi(\delta),\qquad \Xi(\delta) := \frac4\delta\Big[\ln\frac{\delta}{\sqrt{D\tau}} + \frac1{\sqrt\pi}\Big].
$$

$\Xi'(\delta) = (4/\delta^2)\big[1 - 1/\sqrt\pi - \ln(\delta/\sqrt{D\tau})\big] < 0$ for $\delta > e^{1-1/\sqrt\pi}\sqrt{D\tau} = 1.546\sqrt{D\tau}$. Since $\delta > \sqrt3M \ge 2\sqrt{D\tau}$, $\Xi(\delta) \le \Xi(\sqrt3M) = \frac{1}{M}\frac{4}{\sqrt3}\big[\ln(\sqrt3M/\sqrt{D\tau}) + 1/\sqrt\pi\big]$.

Collecting (i)–(iii), for $M \ge 2\sqrt{D\tau/3}$,

$$
|I_V(\mathbf x,\mathbf x')| \le \frac{q^2\tau}{M}\max\Big\{2,\ \frac{4}{\sqrt3}\Big[\ln\frac{\sqrt3M}{\sqrt{D\tau}} + \frac1{\sqrt\pi}\Big]\Big\} \xrightarrow[M\to\infty]{} 0, \tag{B20}
$$

and (B19) shows that the logarithm cannot be removed.

Checks: B1–B7 in §4.3. B2 compares (B7) with a direct quadrature of the three-dimensional definition (0.1) at eight points, from the nucleus out to $\sim 7\sqrt{D\tau}$.

---

### 3.3 Part (c): hydrogen

From here on $D = 1/2$, $q = 1$ (atomic units). The formulas are written for general $D$, $q$ where that costs nothing.

#### 3.3.1 The operator $T_\tau$

[D] Symmetry and positivity: $w(\mathbf x,\mathbf x') = w(\mathbf x',\mathbf x) > 0$, because $\rho_0$ and $I_V$ are symmetric (§3.2.3).

Boundedness (Schur test, derived here): by (B11), $0 < w \le e^{q^2\sqrt{\pi\tau/D}}\rho_0$, and $\int d^3x'\,\rho_0(\mathbf x,\mathbf x';\tau) = 1$ (product of three one-dimensional Gaussian integrals). So $C := \sup_{\mathbf x}\int w\,d^3x' \le e^{q^2\sqrt{\pi\tau/D}}$, and the same holds for $\int w\,d^3x$. For $f, g \in L^2$,

$$
|\langle f, T_\tau g\rangle| \le \iint w\,|f(\mathbf x)||g(\mathbf x')| \le \iint w\,\tfrac12\big(|f(\mathbf x)|^2 + |g(\mathbf x')|^2\big) \le \tfrac C2\big(\|f\|^2 + \|g\|^2\big).
$$

Hence $\|T_\tau\| \le C \le e^{q^2\sqrt{\pi\tau/D}}$, which is $e^{\sqrt{2\pi\tau}}$ for hydrogen. So $T_\tau$ is a bounded self-adjoint operator on $L^2(\mathbb R^3)$ and its spectrum is real.

Rotations: for $Q \in SO(3)$, $w(Q\mathbf x,Q\mathbf x') = w(\mathbf x,\mathbf x')$ (§3.2.3), so $T_\tau$ commutes with $(\mathcal U_Qf)(\mathbf x) = f(Q^{-1}\mathbf x)$.

#### 3.3.2 Partial-wave reduction and its normalisation

[D] By rotation invariance, $w$ depends only on $r$, $r'$ and $\mu = \hat{\mathbf x}\cdot\hat{\mathbf x}'$ (any two pairs with equal $r, r', \mu$ are related by a rotation):

$$
w(\mathbf x,\mathbf x') = W(r,r',\mu). \tag{C1}
$$

[S] Legendre orthogonality, $\int_{-1}^1P_lP_{l'}\,d\mu = 2\delta_{ll'}/(2l+1)$ (DLMF 14.17.6 with $m = 0$), gives the expansion

$$
W(r,r',\mu) = \sum_{l=0}^\infty\frac{2l+1}{4\pi}\,w_l(r,r')\,P_l(\mu),\qquad w_l(r,r') = 2\pi\int_{-1}^1d\mu\,P_l(\mu)\,W(r,r',\mu). \tag{C2}
$$

[D] Check of the coefficient: multiply the first equation by $P_{l'}$ and integrate. This gives $\int P_{l'}W\,d\mu = \frac{2l'+1}{4\pi}w_{l'}\frac{2}{2l'+1} = w_{l'}/(2\pi)$, which is the second equation. $W$ is continuous in $\mu$, so the series converges in $L^2(d\mu)$. Numerically it reconstructs $w$ to $10^{-13}$ with 31 terms (check C3).

[S] Addition theorem (DLMF 14.30.9) and orthonormality (DLMF 14.30.8):

$$
P_l(\hat{\mathbf x}\cdot\hat{\mathbf x}') = \frac{4\pi}{2l+1}\sum_{m=-l}^lY_{lm}(\hat{\mathbf x})\,\overline{Y_{lm}(\hat{\mathbf x}')}, \qquad \int d\Omega\,\overline{Y_{l_1m_1}}\,Y_{l_2m_2} = \delta_{l_1l_2}\delta_{m_1m_2}.
$$

[D] Apply $T_\tau$ to $f(\mathbf x') = \chi(r')Y_{lm}(\hat{\mathbf x}')$, with $\chi$ a radial function such that $f \in L^2(\mathbb R^3)$. With $d^3x' = r'^2dr'\,d\Omega'$ and (C2),

$$
(T_\tau f)(\mathbf x) = \int_0^\infty r'^2dr'\,\chi(r')\sum_{l'}\frac{2l'+1}{4\pi}w_{l'}(r,r')\int d\Omega'\,P_{l'}(\hat{\mathbf x}\cdot\hat{\mathbf x}')\,Y_{lm}(\hat{\mathbf x}')
= Y_{lm}(\hat{\mathbf x})\int_0^\infty r'^2dr'\,w_l(r,r')\,\chi(r'), \tag{C3}
$$

because $\int d\Omega' P_{l'}(\hat{\mathbf x}\cdot\hat{\mathbf x}')Y_{lm}(\hat{\mathbf x}') = \frac{4\pi}{2l'+1}\sum_{m'}Y_{l'm'}(\hat{\mathbf x})\delta_{l'l}\delta_{m'm}$ by the addition theorem and orthonormality.

[D] Justification of the two interchanges in (C3) (round 2, audit finding F1.2(3)).
(1) Splitting $\int d^3x'$ into $\int r'^2dr'\int d\Omega'$ is Fubini's theorem. The integrand is absolutely integrable: $\int|w(\mathbf x,\mathbf x')f(\mathbf x')|\,d^3x' \le \|w(\mathbf x,\cdot)\|_{L^2}\|f\|_{L^2}$, and $\|w(\mathbf x,\cdot)\|_{L^2} \le e^{q^2\sqrt{\pi\tau/D}}\|\rho_0(\mathbf x,\cdot;\tau)\|_{L^2} < \infty$ by (B11).
(2) Exchanging $\sum_{l'}$ with $\int d\Omega'$ needs $L^2$ convergence. For fixed $r, r'$, $W(r,r',\cdot)$ is continuous on $[-1,1]$, so its Legendre series (C2) converges to it in $L^2([-1,1])$. The Legendre polynomials span all polynomials, which are dense in $C([-1,1])$ by the Weierstrass approximation theorem [R], hence in $L^2([-1,1])$. For fixed $\hat{\mathbf x}$, the map $g \mapsto g(\hat{\mathbf x}\cdot\,\cdot\,)$ takes $L^2([-1,1])$ into $L^2(S^2,d\Omega')$ with $\|g(\hat{\mathbf x}\cdot\,\cdot\,)\|^2_{L^2(S^2)} = 2\pi\|g\|^2_{L^2([-1,1])}$ (polar axis along $\hat{\mathbf x}$). So the partial sums $W_L := \sum_{l'\le L}\frac{2l'+1}{4\pi}w_{l'}P_{l'}(\hat{\mathbf x}\cdot\hat{\mathbf x}')$ converge to $W(r,r',\hat{\mathbf x}\cdot\hat{\mathbf x}')$ in $L^2(S^2,d\Omega')$. By Cauchy–Schwarz, $\big|\int d\Omega'\,(W - W_L)\,Y_{lm}\big| \le \|W - W_L\|_{L^2(S^2)}\|Y_{lm}\|_{L^2(S^2)} \to 0$. Hence $\int d\Omega'\,W\,Y_{lm} = \lim_{L\to\infty}\sum_{l'\le L}\frac{2l'+1}{4\pi}w_{l'}\int d\Omega'\,P_{l'}Y_{lm}$, which is the termwise integration used in (C3). Check C3 (§4.4) tests the resulting normalisation numerically.

Write $\chi(r) = \mathsf u(r)/r$, where $\mathsf u$ is the reduced radial function (sans-serif to distinguish it from the time $u$). Then,
with $(\mathcal W_l\chi)(r) := \int_0^\infty r'^2dr'\,w_l(r,r')\chi(r')$ the radial factor in (C3),

$$
(\mathcal K_l\mathsf u)(r) := r\,(\mathcal W_l\chi)(r) = \int_0^\infty dr'\,K_l(r,r')\,\mathsf u(r'),\qquad K_l(r,r') = r\,r'\,w_l(r,r') = 2\pi\,r\,r'\int_{-1}^1d\mu\,P_l(\mu)\,W(r,r',\mu). \tag{C4}
$$

[D] Normalisation: $\|\chi Y_{lm}\|^2_{L^2(\mathbb R^3)} = \int_0^\infty r^2|\chi|^2dr = \int_0^\infty|\mathsf u|^2dr$. So $\chi Y_{lm} \mapsto \mathsf u$ is unitary from the $(l,m)$ subspace onto $L^2((0,\infty),dr)$, and

$$
T_\tau \cong \bigoplus_{l\ge0}\big(\mathcal K_l\otimes\mathbf 1_{2l+1}\big),\qquad \operatorname{spec}T_\tau = \bigcup_l\operatorname{spec}\mathcal K_l, \tag{C5}
$$

with every eigenvalue of $\mathcal K_l$ appearing $(2l+1)$ times in $T_\tau$. $K_l(r,r') = K_l(r',r)$, so $\mathcal K_l$ is self-adjoint on $L^2(dr)$.

[D] The form actually computed. Substitute $v = rr'(1-\mu)/(2D\tau)$, so $\mu = 1 - 2D\tau v/(rr')$, $d\mu = -(2D\tau/rr')\,dv$, $v \in [0, rr'/D\tau]$, and $|\mathbf x - \mathbf x'|^2 = r^2 + r'^2 - 2rr'\mu = (r - r')^2 + 4D\tau v$. Then $\rho_0 = (4\pi D\tau)^{-3/2}e^{-(r-r')^2/4D\tau}e^{-v}$, and the prefactor of (C4) becomes $2\pi rr'\cdot(2D\tau/rr')\cdot(4\pi D\tau)^{-3/2} = (4\pi D\tau)^{-1/2}$:

$$
\boxed{\;K_l(r,r') = \frac{e^{-(r-r')^2/4D\tau}}{\sqrt{4\pi D\tau}}\int_0^{rr'/D\tau}dv\;e^{-v}\,P_l\Big(1 - \frac{2D\tau\,v}{rr'}\Big)\,e^{-I_V(r,r',v)}\;} \tag{C6}
$$

In $I_V$ from (B5)/(B7), the only geometric input is $a^2 = |(1-t)\mathbf x + t\mathbf x'|^2 = (1-t)^2r^2 + 2t(1-t)rr'\mu + t^2r'^2$. With $2t(1-t)rr'\mu = 2t(1-t)rr' - 4D\tau\,t(1-t)\,v = 2t(1-t)rr' - b^2v$, this becomes

$$
a^2 = \big((1-t)r + tr'\big)^2 - b^2v,\qquad b^2 = 4D\tau\,t(1-t),\qquad t = \sin^2(\varphi/2). \tag{C7}
$$

The code evaluates $I_V = \tau\int_0^\pi d\varphi\,\tfrac12\sin\varphi\,\langle V\rangle(a,b)$, where $\langle V\rangle(a,b) = -q^2h(a/b)/b$ is the Gaussian average of Lemma 2. This is (B4) after $u = \tau t$ and $t = \sin^2(\varphi/2)$. The same routine with $\langle V\rangle = \tfrac k2(a^2 + \tfrac32b^2)$ serves the harmonic control in §3.3.5.

[D] Free check: for $V = 0$ and $l = 0$, (C6) gives $(4\pi D\tau)^{-1/2}e^{-(r-r')^2/4D\tau}(1 - e^{-rr'/D\tau}) = (4\pi D\tau)^{-1/2}[e^{-(r-r')^2/4D\tau} - e^{-(r+r')^2/4D\tau}]$, the Dirichlet heat kernel on the half line. This is the expected s-wave free radial kernel and fixes the normalisation independently (check C1).

[D] Far-field shortcut. If $\min(r,r')^2/D\tau - v_{\mathrm{cut}} \ge 36$, where $v_{\mathrm{cut}} = \min(rr'/D\tau, 46)$ is the upper limit of the $v$-quadrature, then by (C7), for all $t$ and all quadrature $v$ (using $(1-t)r + tr' \ge \min(r,r')$, $b^2 \le D\tau$, $v \le v_{\mathrm{cut}}$): $a^2/b^2 \ge \min(r,r')^2/D\tau - v \ge 36$, and $a^2 \ge \min(r,r')^2 - D\tau\,v_{\mathrm{cut}} \ge 36D\tau$. Hence, as in the derivation of (B17), $|I_V - I_{\mathrm{cl}}| = q^2\tau\int_0^1dt\,\operatorname{erfc}(a/b)/a \le q^2\tau\operatorname{erfc}(6)/(6\sqrt{D\tau}) \approx 3.6\times10^{-18}\,q^2\tau/\sqrt{D\tau}$. (In round 1 the docstring of `radial_kernels` wrote this bound with $\min(r,r')$ in the denominator, which is not a lower bound for $a$. The docstring is corrected in round 2; the executable code is unchanged, verified by comparing the syntax trees with docstrings stripped.) There the code uses (B16) with $|\boldsymbol\Delta|^2 = (r-r')^2 + 4D\tau v$, written as $-q^2\tau\,\mathrm{log1p}\big(2|\boldsymbol\Delta|/(r+r'-|\boldsymbol\Delta|)\big)/|\boldsymbol\Delta|$ for numerical stability (check C4: agreement with the $\varphi$-quadrature to $4\times10^{-16}$).

#### 3.3.3 Discretisation

[A3] Truncation of the radial half-line to $[0,R]$, i.e. $\mathcal K_l$ is replaced by its compression to $L^2(0,R)$. This buys a finite matrix. It is valid for the bound states because their $\mathsf u_{nl}$ decay like $r^ne^{-r/n}$; what it gets wrong is controlled by the box test ($R = 60, 70, 80$; $R = 30, 40$ in the extension). It discretises the continuum, which is irrelevant here. If it were inadequate, the eigenvalues would move with $R$, and they do not, beyond $3\times10^{-11}$ (3s, $R = 60$) and $1.3\times10^{-13}$ ($R = 70$).

[D] Nyström method. Composite $n_{\mathrm{pan}}$-point Gauss–Legendre rules on panels of length $\ell_{\mathrm{pan}}$ covering the box $[0,R]$ give nodes $r_i$ and weights $\omega_i$. The symmetric matrix

$$
A^{(l)}_{ij} = \sqrt{\omega_i}\,K_l(r_i,r_j)\,\sqrt{\omega_j} \tag{C8}
$$

has eigenvalues that converge to those of the compressed operator as the rule is refined. Eigenvector components divided by $\sqrt{\omega_i}$ give $\mathsf u(r_i)$, which is used to count radial nodes.

Near $r'\to0$ the kernel (C6) behaves as $r'^{\,l+1}$ times a function of $r'$ that is bounded with a finite limit at $r' = 0$. The isotropic cusp of (B14), $\propto|\mathbf x'|$, enters only $l = 0$ and appears there as a term linear in $r'$ inside that factor. Linear terms are harmless for Gauss–Legendre on the half line. I have not proven that this factor is smooth (round 1 called it "a polynomial", which overstated what is known; audit F1.6). What supports the Nyström accuracy is empirical: changing $n_{\mathrm{pan}}$ from 14 to 12 or 10 moves no eigenvalue by more than $4\times10^{-14}$ (Table 5), the behaviour of a rule that resolves its integrand at spectral accuracy. The kernel varies on the scale $\sqrt{D\tau}$, so the panel length is $\ell_{\mathrm{pan}}(\tau) = \min(0.5, 1.4\sqrt\tau)$ bohr, rounded so that $R/\ell_{\mathrm{pan}}$ is an integer. Other parameters:
- Band cut: entries with $(r_i - r_j)^2/4D\tau > 40$ are set to zero (they are below $e^{-40}(4\pi D\tau)^{-1/2}e^{\sqrt{2\pi\tau}}$).
- $v$-quadrature: $n_v$-point Gauss–Legendre on $[0,\min(rr'/D\tau,46)]$.
- $\varphi$-quadrature: $n_\varphi$-point Gauss–Legendre on $[0,\pi]$.
- Eigenvalues: LAPACK `syevr` via `scipy.linalg.eigh`, top 5/4/3 eigenvalues for $l = 0/1/2$.

Configurations:

| name | $R$ | $n_{\mathrm{pan}}$ | $n_\varphi$ | $n_v$ | role |
|---|---|---|---|---|---|
| REF | 80 | 14 | 192 | 64 | reported values, $\tau \ge 1/32$ |
| G10, G12 | 80 | 10, 12 | 192 | 64 | radial grid convergence |
| B60, B70 | 60, 70 | 14 | 192 | 64 | box convergence |
| F128 | 80 | 14 | 128 | 64 | $\varphi$-quadrature convergence |
| V48 | 80 | 14 | 192 | 48 | $v$-quadrature convergence |
| XREF | 40 | 10 | 192 | 64 | 1s, 2s, 2p for $1/256 \le \tau < 1/32$ |
| XG12, XB30, XF128, XV48 | as named | | | | convergence of XREF |

The numerical uncertainty assigned to a REF value is (the symbol $\Upsilon$ is used to keep $u$ for the intermediate time)

$$
\Upsilon(\tau; n,l) = \max_{\mathrm{G12,\,B70,\,F128,\,V48}}\big|E^{\mathrm{variant}}_{nl}(\tau) - E^{\mathrm{REF}}_{nl}(\tau)\big|. \tag{C9}
$$

G10 and B60 are shown as well, to exhibit the trend. For XREF it is the maximum over XG12, XF128, XV48, plus a box term equal to $|E_{\mathrm{XREF}} - E_{\mathrm{REF}}|$ at the two overlap values $\tau = 1/16, 1/32$, since XREF has $R = 40$ against REF's $R = 80$. XB30 ($R = 30$) is printed but not used: it is too small for 2s at this precision and would overstate the $R = 40$ error.

[A4] Identification of states. The eigenvalue of $\mathcal K_l$ whose eigenvector has $k$ radial nodes is assigned to $n = l + 1 + k$. This is the prompt's definition of $n$ (§2 of the prompt), so it is a convention, not an assumption about the physics. What is assumed is that the top eigenvalues of each $\mathcal K_l$ are the discrete (bound) ones, ordered by node number. Every run confirms this: node counts $0,1,2,3,4$ for the top five $l=0$ eigenvalues, $0,1,2,3$ for $l=1$, $0,1,2$ for $l=2$, asserted in the analysis scripts. The values lie close to $e^{\tau/2n^2}$. If it failed, a node-count assertion would abort the analysis.

#### 3.3.4 Two exact inequalities used as checks

[R] Feynman–Kac. The exact kernel of $e^{-\tau H}$ is $\rho(\mathbf x,\mathbf x';\tau) = \rho_0(\mathbf x,\mathbf x';\tau)\,\mathbb E_{\mathrm{bridge}}\big[\exp\big(-\int_0^\tau V(\mathbf B_u)\,du\big)\big]$ for this potential. No locator was retrieved; see the Risk register. [D] By (A6), the time-$u$ marginal of the bridge is $\Pi_u$, so by Fubini $\mathbb E_{\mathrm{bridge}}[\int_0^\tau V(\mathbf B_u)du] = I_V$. Jensen's inequality ($\mathbb E e^{-X} \ge e^{-\mathbb E X}$) then gives $w \le \rho$ pointwise. For non-negative symmetric kernels $0 \le w \le \rho$: $\sup_f\langle f,T_\tau f\rangle/\|f\|^2 \le \sup_f\langle|f|,T_\tau|f|\rangle/\|f\|^2 \le \sup_f\langle|f|,e^{-\tau H}|f|\rangle/\|f\|^2 = e^{-\tau E_1}$. Compression to $[0,R]$ only lowers the left side. Hence

$$
\lambda_{1s}(\tau) \le e^{\tau/2}\quad\Longleftrightarrow\quad E_{1s}(\tau) \ge -\tfrac12 . \tag{C10}
$$

This inequality is a rigorous check on the ground state only. It can fail if the kernel is computed too large, for instance through a wrong prefactor or a sign error in $I_V$. Nothing in the result rests on it.

[D] Rayleigh bound. For the exact $\mathsf u_{10}, \mathsf u_{21}, \mathsf u_{32}$ (verified symbolically, §4.5), the top eigenvalue of the matrix $A^{(l)}$ satisfies

$$
\lambda_{\mathrm{top}}\big(A^{(l)}\big) \ge \frac{\tilde{\mathsf u}^{T}A^{(l)}\tilde{\mathsf u}}{\tilde{\mathsf u}^{T}\tilde{\mathsf u}},\qquad \tilde{\mathsf u}_i = \sqrt{\omega_i}\,\mathsf u_{l+1,l}(r_i). \tag{C11}
$$

This holds for any symmetric matrix, so it tests only the eigensolver call and the ordering. It is reported for completeness, with that limitation stated.

#### 3.3.5 The control: harmonic potential, exact spectrum of $T_\tau$

[D] For $V = \tfrac k2|\mathbf y|^2$, (A6) gives $\mathbb E[V(\mathbf Y_u)] = \tfrac k2(|\mathbf m|^2 + 3\sigma^2)$. With $u = \tau t$ the integrals are $\int_0^1(1-t)^2dt = \int_0^1 2t(1-t)\,dt = \int_0^1t^2dt = \tfrac13$ and $3\int_0^\tau\sigma^2du = 6D\int_0^\tau u(\tau-u)\,du/\tau = D\tau^2$. Hence

$$
I_V = \frac{k\tau}{6}\big(|\mathbf x|^2 + \mathbf x\cdot\mathbf x' + |\mathbf x'|^2\big) + \frac{kD\tau^2}{2},\qquad
w = \mathcal N\,e^{-\alpha(|\mathbf x|^2 + |\mathbf x'|^2) + \beta\,\mathbf x\cdot\mathbf x'}, \tag{C12}
$$

with $\alpha = \frac{1}{4D\tau} + \frac{k\tau}{6}$, $\beta = \frac{1}{2D\tau} - \frac{k\tau}{6}$, $\mathcal N = (4\pi D\tau)^{-3/2}e^{-kD\tau^2/2}$. The kernel factorises over Cartesian components into the one-dimensional kernel $\mathcal G(x,x') = e^{-\alpha(x^2+x'^2) + \beta xx'}$. Assume $2\alpha > \beta > 0$. Since $2\alpha - \beta = k\tau/2 > 0$ always, this means $\beta > 0$, i.e. $\tau^2 < 3/(Dk)$; for $D = \tfrac12$, $k = 1$, $\tau < \sqrt6$. Then $4\alpha^2 - \beta^2 = (2\alpha-\beta)(2\alpha+\beta) > 0$.

[D] Spectrum of $\mathcal G$ (symbols renamed in round 2 to avoid clashes, audit F1.5). Let $\nu = \sqrt{4\alpha^2 - \beta^2}$, $\Theta = \beta/(2\alpha+\nu)$, and $\lambda_{\mathrm G} = \sqrt{\pi/(\alpha + \nu/2)}$. [S] Use the Hermite generating function $e^{2\xi\zeta - \zeta^2} = \sum_{n\ge0}\frac{\zeta^n}{n!}H_n(\xi)$ (DLMF 18.12.15). With $\xi = \sqrt\nu\,x$ it gives $g_\zeta(x) := \exp(2\sqrt\nu\,x\zeta - \zeta^2 - \nu x^2/2) = \sum_n\frac{\zeta^n}{n!}H_n(\sqrt\nu x)e^{-\nu x^2/2}$. The Gaussian integral gives

$$
\int dx'\,\mathcal G(x,x')\,g_\zeta(x') = \lambda_{\mathrm G}\exp\Big(-\alpha x^2 - \zeta^2 + \frac{(\beta x + 2\sqrt\nu\,\zeta)^2}{4\alpha + 2\nu}\Big).
$$

Using $\beta^2 = (2\alpha-\nu)(2\alpha+\nu)$:
- the coefficient of $x^2$ is $-\alpha + (2\alpha - \nu)/2 = -\nu/2$;
- that of $x\zeta$ is $2\sqrt\nu\,\beta/(2\alpha+\nu) = 2\sqrt\nu\,\Theta$;
- that of $\zeta^2$ is $-1 + 2\nu/(2\alpha+\nu) = -(2\alpha-\nu)/(2\alpha+\nu) = -\Theta^2$.

So $\mathcal G g_\zeta = \lambda_{\mathrm G}\,g_{\Theta\zeta}$. Comparing powers of $\zeta$ on both sides requires applying $\mathcal G$ term by term to the series for $g_\zeta$. This is justified by dominated convergence, with a Gaussian-integrable majorant of the form $e^{2|\xi||\zeta| + |\zeta|^2 - \nu x^2/2}$ for $\sum_n|\zeta|^n|H_n(\xi)|e^{-\nu x^2/2}/n!$. That majorant rests on the sign pattern of the coefficients of $H_n$, which I have not looked up [R]. The comparison gives

$$
\mathcal G\phi_n = \lambda_{\mathrm G}\,\Theta^n\,\phi_n,\qquad \phi_n = H_n(\sqrt\nu x)\,e^{-\nu x^2/2}. \tag{C13}
$$

[R] The functions $\phi_n$, $n = 0,1,2,\dots$, form a complete orthogonal set in $L^2(\mathbb R)$ (completeness of the Hermite functions). This is what makes (C13) the whole spectrum of $\mathcal G$, rather than a part of it. The control's pass/fail verdict does not depend on it. If $\mathcal G$ had further eigenvalues above the predicted ones, the numerical top three would not match (C14) and the control would fail, not pass. Completeness is needed only to say that nothing is missing below the compared levels.

In three dimensions the eigenvalues are $\mathcal N\lambda_{\mathrm G}^3\Theta^{N}$ with $N = n_1 + n_2 + n_3$, on the isotropic-oscillator eigenfunctions with frequency parameter $\nu$.

[R] The $N$-quantum shell of the isotropic oscillator contains $l = N, N-2, \dots \ge 0$, so in partial wave $l$ the eigenvalues are

$$
\Lambda_{l,n_r} = \mathcal N\lambda_{\mathrm G}^3\,\Theta^{\,l + 2n_r},\qquad n_r = 0,1,2,\dots \tag{C14}
$$

This is standard; no locator was retrieved. It is not laundered: a wrong $l$-assignment would make the control fail, and the deliberately mislabelled comparison in the control does fail by 12 %.

Equations (C12)–(C14) use none of the code under test. The control runs `build_matrices` unchanged with `Harmonic(k=1)` in place of `Coulomb(q2=1)`.

---

### 3.4 Numerical results for (c)

All numbers in this subsection are printed by `make_tables.py` (§4.8) from the stored eigenvalues. None is transcribed by hand.

Values. Tables 1 and 2 give $E_{nl}(\tau) = -\tau^{-1}\ln\lambda_{nl}(\tau)$ for nine values $\tau = 2^{-1}, 2^{-3/2}, \dots, 2^{-5}$ (a factor 16), together with their differences from $E_n = -1/2n^2$. The numerical uncertainty $\Upsilon$ of (C9) is at most $3\times10^{-12}$ hartree for every entry.

[N] Table 1. $E_{nl}(\tau)$ in hartree (REF: $R = 80$, $n_{\mathrm{pan}} = 14$, $n_\varphi = 192$, $n_v = 64$); $\Upsilon$ is the largest numerical uncertainty (C9) over the six states.

| $\tau$ | 1s | 2s | 3s | 2p | 3p | 3d | $\Upsilon$ |
|---|---|---|---|---|---|---|---|
| 0.500000 | -0.478746265792 | -0.122489779604 | -0.054817762003 | -0.124772052729 | -0.055483784355 | -0.055550196865 | 3e-13 |
| 0.353553 | -0.485028195271 | -0.123220840710 | -0.055032282887 | -0.124876094239 | -0.055516335727 | -0.055552832892 | 4e-13 |
| 0.250000 | -0.489649821005 | -0.123762621754 | -0.055191375362 | -0.124933330705 | -0.055534348077 | -0.055554177496 | 4e-13 |
| 0.176777 | -0.492965887992 | -0.124154231588 | -0.055306456584 | -0.124964446991 | -0.055544195124 | -0.055554860115 | 6e-13 |
| 0.125000 | -0.495292262030 | -0.124430938178 | -0.055387836142 | -0.124981189552 | -0.055549520708 | -0.055555205396 | 8e-13 |
| 0.088388 | -0.496892009268 | -0.124622501521 | -0.055444221001 | -0.124990117049 | -0.055552373558 | -0.055555379555 | 1e-12 |
| 0.062500 | -0.497972864787 | -0.124752727694 | -0.055482582701 | -0.124994839617 | -0.055553888880 | -0.055555467210 | 2e-12 |
| 0.044194 | -0.498691932720 | -0.124839841511 | -0.055508264120 | -0.124997320283 | -0.055554687714 | -0.055555511254 | 2e-12 |
| 0.031250 | -0.499163886400 | -0.124897294528 | -0.055525213413 | -0.124998615225 | -0.055555106027 | -0.055555533356 | 3e-12 |
| exact | -0.500000000000 | -0.125000000000 | -0.055555555556 | -0.125000000000 | -0.055555555556 | -0.055555555556 | |

[N] Table 2. $E_{nl}(\tau) - E_n$ in hartree.

| $\tau$ | 1s | 2s | 3s | 2p | 3p | 3d |
|---|---|---|---|---|---|---|
| 0.500000 | 2.125373e-02 | 2.510220e-03 | 7.377936e-04 | 2.279473e-04 | 7.177120e-05 | 5.358691e-06 |
| 0.353553 | 1.497180e-02 | 1.779159e-03 | 5.232727e-04 | 1.239058e-04 | 3.921983e-05 | 2.722664e-06 |
| 0.250000 | 1.035018e-02 | 1.237378e-03 | 3.641802e-04 | 6.666930e-05 | 2.120748e-05 | 1.378059e-06 |
| 0.176777 | 7.034112e-03 | 8.457684e-04 | 2.490990e-04 | 3.555301e-05 | 1.136043e-05 | 6.954407e-07 |
| 0.125000 | 4.707738e-03 | 5.690618e-04 | 1.677194e-04 | 1.881045e-05 | 6.034848e-06 | 3.501591e-07 |
| 0.088388 | 3.107991e-03 | 3.774985e-04 | 1.113346e-04 | 9.882951e-06 | 3.181998e-06 | 1.760006e-07 |
| 0.062500 | 2.027135e-03 | 2.472723e-04 | 7.297285e-05 | 5.160383e-06 | 1.666676e-06 | 8.834589e-08 |
| 0.044194 | 1.308067e-03 | 1.601585e-04 | 4.729144e-05 | 2.679717e-06 | 8.678412e-07 | 4.430193e-08 |
| 0.031250 | 8.361136e-04 | 1.027055e-04 | 3.034214e-05 | 1.384775e-06 | 4.495281e-07 | 2.219906e-08 |

[N] Table 3. Splittings in hartree (exact value $0$).

| $\tau$ | $E_{2s} - E_{2p}$ | $E_{3s} - E_{3p}$ | $E_{3p} - E_{3d}$ |
|---|---|---|---|
| 0.500000 | 2.282273e-03 | 6.660224e-04 | 6.641251e-05 |
| 0.353553 | 1.655254e-03 | 4.840528e-04 | 3.649716e-05 |
| 0.250000 | 1.170709e-03 | 3.429727e-04 | 1.982942e-05 |
| 0.176777 | 8.102154e-04 | 2.377385e-04 | 1.066499e-05 |
| 0.125000 | 5.502514e-04 | 1.616846e-04 | 5.684689e-06 |
| 0.088388 | 3.676155e-04 | 1.081526e-04 | 3.005997e-06 |
| 0.062500 | 2.421119e-04 | 7.130618e-05 | 1.578330e-06 |
| 0.044194 | 1.574788e-04 | 4.642359e-05 | 8.235393e-07 |
| 0.031250 | 1.013207e-04 | 2.989261e-05 | 4.273290e-07 |

Extension to smaller $\tau$ (1s, 2s, 2p only). Over $\tau \in [1/32, 1/2]$ the local exponents of the s and p errors had not settled (Table 6), so $\tau$ was continued down to $1/256$ for the three states that fit in an $R = 40$ box. The overlap with REF at $\tau = 1/16, 1/32$ is $\le 5\times10^{-13}$ (last column of Table 5).

[N] Table 4. Extension (XREF: $R = 40$, $n_{\mathrm{pan}} = 10$, $n_\varphi = 192$, $n_v = 64$), 1s, 2s, 2p only.

| $\tau$ | $E_{1s}$ | $E_{1s} - E_1$ | $E_{2s}$ | $E_{2s} - E_2$ | $E_{2p}$ | $E_{2p} - E_2$ | $\Upsilon$ |
|---|---|---|---|---|---|---|---|
| 0.0220971 | -0.499470008813 | 5.299912e-04 | -0.124934716340 | 6.528366e-05 | -0.124999287480 | 7.125201e-07 | 5e-12 |
| 0.0156250 | -0.499666525713 | 3.334743e-04 | -0.124958825738 | 4.117426e-05 | -0.124999634773 | 3.652270e-07 | 7e-12 |
| 0.0110485 | -0.499791542869 | 2.084571e-04 | -0.124974210095 | 2.578991e-05 | -0.124999813415 | 1.865846e-07 | 1e-11 |
| 0.0078125 | -0.499870444196 | 1.295558e-04 | -0.124983944554 | 1.605545e-05 | -0.124999904958 | 9.504240e-08 | 1e-11 |
| 0.0055243 | -0.499919893375 | 8.010662e-05 | -0.124990058565 | 9.941435e-06 | -0.124999951710 | 4.828995e-08 | 2e-11 |
| 0.0039062 | -0.499950693601 | 4.930640e-05 | -0.124993873685 | 6.126315e-06 | -0.124999975517 | 2.448295e-08 | 3e-11 |

Grid and box convergence for every reported eigenvalue (Table 5; the full $\tau$-by-$\tau$ breakdown is in the `analyze.py` output, §4.8):
- Changing the radial rule from $n_{\mathrm{pan}} = 14$ to $12$ or $10$ moves every eigenvalue by at most $4\times10^{-14}$.
- Shrinking the box from $R = 80$ to $70$ moves them by at most $1.3\times10^{-13}$. Shrinking to $R = 60$ moves them by at most $3.5\times10^{-11}$, and only for $n = 3$, as expected from the $e^{-r/3}$ tails.
- $n_\varphi = 128$ moves them by at most $4\times10^{-13}$.
- $n_v = 48$ moves them by at most $3.4\times10^{-12}$. This is the dominant term. It is a uniform shift of about $10^{-13}$ in $\lambda$, which becomes $10^{-13}/\tau$ in $E$.

[N] Table 5. Convergence: maximum over the nine values of $\tau$ of $\vert E^{\mathrm{variant}} - E^{\mathrm{REF}}\vert$ in hartree.

| state | G10 | G12 | B60 | B70 | F128 | V48 |
|---|---|---|---|---|---|---|
| 1s | 2.9e-14 | 3.8e-14 | 4.9e-15 | 4.9e-15 | 4.0e-13 | 3.0e-12 |
| 2s | 1.5e-14 | 1.5e-14 | 5.0e-15 | 5.0e-15 | 5.3e-14 | 3.3e-12 |
| 3s | 1.4e-14 | 1.4e-14 | 3.5e-11 | 1.3e-13 | 1.6e-14 | 3.3e-12 |
| 2p | 1.4e-14 | 1.4e-14 | 0.0e+00 | 3.5e-15 | 1.2e-15 | 3.4e-12 |
| 3p | 1.4e-14 | 1.4e-14 | 1.7e-11 | 5.7e-14 | 8.6e-16 | 3.4e-12 |
| 3d | 1.4e-14 | 1.4e-14 | 4.3e-12 | 1.5e-14 | 5.0e-15 | 3.4e-12 |

| state (extension) | XG12 | XF128 | XV48 | XB30 (not used) | XREF $-$ REF at $\tau = 1/16, 1/32$ |
|---|---|---|---|---|---|
| 1s | 5.7e-14 | 5.7e-14 | 2.7e-11 | 8.0e-14 | 6.9e-15, 1.4e-14 |
| 2s | 5.7e-14 | 5.7e-14 | 2.7e-11 | 3.4e-09 | 5.0e-13, 5.2e-13 |
| 2p | 2.0e-14 | 2.0e-14 | 2.7e-11 | 1.3e-09 | 1.8e-13, 2.0e-13 |

Order of the error, measured. For each state, the local exponent between neighbouring $\tau$ values is $p_k = \ln(\Delta E_k/\Delta E_{k+1})/\ln\sqrt2$, with $\Delta E = E_{nl}(\tau) - E_n$ (Table 6). Its uncertainty, propagated from $\Upsilon$, is below $10^{-6}$ for the s states over $\tau \ge 1/32$. It grows to $6\times10^{-4}$ for 3d at the smallest pair of the main range, and to $4\times10^{-3}$ for 2p at the smallest $\tau$ (outputs of `analyze.py` and `analyze_small.py`).

[N] Table 6. Local exponents $p_k = \ln(\Delta E_k/\Delta E_{k+1})/\ln\sqrt2$, with $\Delta E = E_{nl}(\tau) - E_n$, at the geometric-mean $\tau$ of each pair.

| $\tau$ | 1s | 2s | 3s | 2p | 3p | 3d | 2s-2p | 3s-3p | 3p-3d |
|---|---|---|---|---|---|---|---|---|---|
| 0.42045 | 1.0109 | 0.9932 | 0.9913 | 1.7589 | 1.7436 | 1.9537 | 0.9268 | 0.9208 | 1.7273 |
| 0.29730 | 1.0652 | 1.0478 | 1.0458 | 1.7883 | 1.7740 | 1.9648 | 0.9993 | 0.9941 | 1.7603 |
| 0.21022 | 1.1144 | 1.0979 | 1.0959 | 1.8141 | 1.8011 | 1.9733 | 1.0620 | 1.0574 | 1.7895 |
| 0.14865 | 1.1587 | 1.1434 | 1.1413 | 1.8369 | 1.8253 | 1.9798 | 1.1164 | 1.1124 | 1.8155 |
| 0.10511 | 1.1981 | 1.1842 | 1.1823 | 1.8570 | 1.8468 | 1.9849 | 1.1638 | 1.1602 | 1.8385 |
| 0.07433 | 1.2331 | 1.2207 | 1.2189 | 1.8749 | 1.8659 | 1.9887 | 1.2050 | 1.2019 | 1.8589 |
| 0.05256 | 1.2640 | 1.2532 | 1.2516 | 1.8908 | 1.8829 | 1.9916 | 1.2410 | 1.2383 | 1.8770 |
| 0.03716 | 1.2913 | 1.2820 | 1.2805 | 1.9049 | 1.8980 | 1.9937 | 1.2725 | 1.2701 | 1.8930 |
| 0.02628 | 1.3155 | 1.3074 |  | 1.9173 |  |  | 1.2999 |  |  |
| 0.01858 | 1.3368 | 1.3300 |  | 1.9283 |  |  | 1.3240 |  |  |
| 0.01314 | 1.3556 | 1.3499 |  | 1.9379 |  |  | 1.3451 |  |  |
| 0.00929 | 1.3724 | 1.3675 |  | 1.9464 |  |  | 1.3637 |  |  |
| 0.00657 | 1.3872 | 1.3831 |  | 1.9537 |  |  | 1.3800 |  |  |
| 0.00465 | 1.4003 | 1.3969 |  | 1.9599 |  |  | 1.3944 |  |  |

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

[N] Table 7. Extrapolation to $\tau \to 0$ by Aitken $\Delta^2$ on the last three values of $E(\tau)$ (exact value not used); drift is the difference from the estimate one step earlier, taken as the extrapolation uncertainty.

| state | $\tau_{\min}$ | $E(\tau_{\min})$ | $E_0$ (Aitken) | drift | $E_0 - E_n$ | $E(\tau_{\min}) - E_n$ |
|---|---|---|---|---|---|---|
| 1s | 0.0039062 | -0.499950693601 | -0.500001562614 | 1.4e-06 | -1.56e-06 | +4.93e-05 |
| 2s | 0.0039062 | -0.124993873685 | -0.125000205058 | 1.8e-07 | -2.05e-07 | +6.13e-06 |
| 3s | 0.0312500 | -0.055525213413 | -0.055558112450 | 2.2e-06 | -2.56e-06 | +3.03e-05 |
| 2p | 0.0039062 | -0.124999975517 | -0.125000000218 | 2.9e-10 | -2.18e-10 | +2.45e-08 |
| 3p | 0.0312500 | -0.055555106027 | -0.055555565886 | 1.2e-08 | -1.03e-08 | +4.50e-07 |
| 3d | 0.0312500 | -0.055555533356 | -0.055555555622 | 1.1e-10 | -6.68e-11 | +2.22e-08 |

---

## 4. Verification

All code below was re-run in round 3 (2026-11-26), into an output directory emptied first. No round-1 or round-2 output is carried forward. No script used in rounds 1–2 was edited in round 3. `compare_r3.py` (§4.10) checks that every script is byte-identical to round 2 and that every log equals its round-2 counterpart apart from wall-clock timings. The round-1 runs, including the failed and revised ones, are documented in `answer-1.md` §4 and in the round-1 archive; the round-2 runs in `answer-2.md` §4.9. §4.9 lists every round-3 run and its outcome. Descriptions below of what changed in round 2 are kept, since they remain true of the code.

### 4.1 Self-check battery

1. Dimensions. With $\hbar = 1$:
   - $\sigma^2 = 2Du(\tau-u)/\tau$ has units $[EL^2][E^{-1}] = L^2$, so (A6) is a density in $L^{-3}$.
   - $q^2\sqrt{\tau/D}$ has units $[EL]\,[E^{-1}]^{1/2}/[EL^2]^{1/2} = 1$, so (B7)–(B11) are dimensionless, as $I_V$ must be.
   - $(q^2/2D)|\mathbf x|$ has units $[EL]/[EL^2]\cdot L = 1$, consistent in (B14). In (B15), $\rho_x, \rho_\Delta$ are dimensionless.
   - $q^2\tau/|\mathbf x|$ in (B13), (B16), (B19) is dimensionless.
   - $K_l$ in (C6) carries $(4\pi D\tau)^{-1/2}$, an inverse length, as a kernel on $L^2(dr)$ must. The HO quantities in (C12)–(C14): $\alpha, \beta$ are inverse squared lengths and $\mathcal N\lambda_{\mathrm G}^3$ is dimensionless.
   - $E_{nl}(\tau) = -\ln\lambda/\tau$ is an energy.
   All consistent.
2. Limiting cases.
   - $\tau \to 0$: $|I_V| \le q^2\sqrt{\pi\tau/D} \to 0$ and $w \to \rho_0 \to \delta$. The data give $E_{nl}(\tau) \to E_n$ (Table 7).
   - $D \to \infty$: $I_V \to 0$, the free limit.
   - $D \to 0$ at fixed $\mathbf x, \mathbf x'$ off the nucleus: $z \to \infty$ in (B7) and $I_V \to I_{\mathrm{cl}}$, the classical straight-line action (B16).
   - $q \to 0$: $I_V \to 0$.
   - $|\mathbf x|, |\mathbf x'| \to \infty$: $I_V \to 0$ (B18), (B20).
   - $\tau\to\infty$ is outside the purpose of a short-time kernel. (B11) still holds, so nothing diverges.
3. Reduction to known simpler cases.
   - $V = 0$: (C6) reduces to the half-line image kernel (C1 check) and, for $l = 1, 2$, to the modified-spherical-Bessel form.
   - Harmonic potential: the full pipeline reproduces the exact spectrum of $T_\tau$ to $10^{-14}$ (control).
   - For $l\ge1$ the energy error approaches the smooth-potential estimate $(Dq^4\tau^2/12)\langle r^{-4}\rangle$ ($3d$: ratio $1.0006$).
   - The diagonal closed form (B13) tends to $\tau V(\mathbf x)$ at large $|\mathbf x|$.
4. Symmetries.
   - $I_V(\mathbf x,\mathbf x') = I_V(\mathbf x',\mathbf x)$ and $O(3)$ invariance are proven in §3.2.3 and used in (C1). Each $\lambda$ of $\mathcal K_l$ is $(2l+1)$-fold degenerate by (C5).
   - The accidental $SO(4)$ degeneracy of hydrogen is broken, as it should be for an approximate kernel: the splittings are nonzero and vanish as $\tau \to 0$ (Table 3).
5. Signs. $V < 0$ gives $I_V < 0$ and $w > \rho_0$: the kernel is enhanced near the nucleus. The energy errors are positive, consistent with (C10) for 1s. The cusp coefficient in (B14) has the sign that makes $e^{-I_V}$ decrease away from the nucleus, as $|\psi_{ns}|$ does.
6. Order of magnitude, realistic parameters. At $\tau = 1/16$ hartree$^{-1}$ (a typical path-integral slice for hydrogen):
   - $I_V(0,0) = -\sqrt{2\pi/16} = -0.627$, so the kernel at the nucleus is enhanced by $e^{0.627} = 1.87$;
   - the 1s energy error is $2.0\times10^{-3}$ hartree (55 meV);
   - the 2s–2p splitting is $2.4\times10^{-4}$ hartree.
   These are plausible magnitudes for a first-order short-time approximation.
7. Boundary conditions. The radial eigenvectors behave as $r^{l+1}$ at the origin because the kernel does ($K_l \propto r'^{\,l+1}$). They decay at the box edge: box convergence in Table 5. The radial node counts are $n - l - 1$ in every run (asserted).
8. Degenerate and special cases.
   - $u \to 0, \tau$ ($\sigma \to 0$): handled in (B9) as integrable singularities and by the $\varphi$-substitution.
   - $a = 0$ in $\operatorname{erf}(a/b)/a$: replaced by $h(0)$ (Lemma 1); the code uses a series for $z < 10^{-4}$.
   - Segment through the nucleus: (B19).
   - $\mathbf x = 0$ or $\mathbf x' = 0$: end points of (B7).
   - $rr' \to 0$ in $\mu(v)$: never at Gauss nodes; $v_{\max}\to0$ is handled by the rule on $[0, v_{\max}]$.
   - $|\boldsymbol\Delta| \to 0$ in (B16): log1p form in the production code; the collinear configurations, including the one where round 1's intermediate form was $0/0$, are covered by the round-2 derivation (B16) and checked in B6(iii).
   - Exchanges of limit and integral: Tonelli (non-negative integrands) in (B1); dominated convergence with explicit majorants for continuity, for $F'(c)$, and in (B19); Fubini and $L^2(S^2)$ convergence in (C3) (round 2).
   - Division by $d^2$ in (B17): only for $d > 0$.
   - $2\alpha > \beta > 0$ in the HO control: holds for $\tau < \sqrt6$.

### 4.2 Checks of part (a)

`check_a.py`. [N]

- A1 (symbolic). Tests the completing-the-square identity (A4) and the prefactor identity (A5) for one Cartesian component. The 3D statement is the product over components.
  It would have caught a wrong $\mathbf m$, $\sigma^2$, constant term or prefactor.
  It would not catch a misreading of the problem's kernel (both sides use my transcription of $\rho_0$). It is the same algebra done by sympy, so it is an algebra check, not a physics check.
  [A] No sympy assumptions are declared. `cancel` acts on rational functions and is unconditional away from $u, s, D = 0$, which [A2] excludes. The prefactor is compared as squares to avoid choosing a branch; both sides are positive under [A2].
  A deliberately wrong $\sigma^2$ is shown to fail.
- A2 (quadrature). Starts from the raw product of free kernels: one Cartesian factor, adaptive quadrature. Tests normalisation, mean and variance at 8 random parameter sets and at $u/\tau = 10^{-6}, 10^{-3}, 1 - 10^{-3}, 1 - 10^{-6}$. Tolerance $10^{-8}$ relative.
  It would have caught errors in (A6)–(A7) and in the Chapman–Kolmogorov normalisation.
  It would not catch off-diagonal covariance, since one factor at a time is integrated; A3 covers that.
  [A] Truncation of the $y$-range at $\pm40\sqrt{D\tau}$ beyond the end points (neglected weight below $e^{-400}$).
  Run 1 failed 2 of 12 cases, the two closest to the end points: adaptive quadrature saw only half of a peak of width $5\times10^{-4}$ that sat on a break point. I changed the check, not the derivation: break points at multiples of the widths $\sqrt{2Du}$, $\sqrt{2D(\tau-u)}$ of the individual free kernels, which are properties of the problem data, not of the claimed result. Run 2 passes all 12 at $\le 8\times10^{-14}$. The run-1 code diff and run-1 output are in `answer-1.md` §4.2 (not repeated here, since round-1 output is no longer carried forward).
- A3 (sampled paths). Free Brownian paths with Gaussian increments of variance $2D\,dt$ per component (the definition of $\rho_0$), started at $\mathbf x$ and weighted by $\rho_0(\mathbf W(u),\mathbf x';\tau-u)$. The weight is the exact conditional endpoint density by the Markov property, so this does not use the completed square. Tests the 3D mean and the full $3\times3$ covariance at five times. Seed 20261113, $4\times10^5$ paths.
  It would have caught errors of order $1\%$: a factor-2 error in $\sigma^2$ gives $z = 277$.
  It would not catch errors below the statistical resolution: the standard errors are $0.2$–$1\%$ (effective sample size $2\times10^4$–$3\times10^5$).

`code/check_a.py`:

```python
"""
check_a.py -- checks for part (a) of P003.S04.

Claim under test (eq. (A5)-(A7) of the answer):
  rho0(x,y;u) rho0(y,x';tau-u) / rho0(x,x';tau) = N(y; m(u), sigma2(u) * 1_3),
  m(u)      = ((tau-u) x + u x') / tau,
  sigma2(u) = 2 D u (tau-u) / tau.

Three independent checks:
  A1  symbolic: the completing-the-square identity of the exponent and of the
      prefactor (tests algebra only).
  A2  quadrature: normalisation, mean and variance of the 1D factor computed by
      adaptive quadrature of the RAW product of free kernels (no completed
      square used), at random parameters and near u -> 0, u -> tau.
  A3  sampled paths: free Brownian paths (Gaussian increments of variance
      2 D dt per component, i.e. the definition of rho0) started at x, weighted
      by rho0(W(u), x'; tau-u) (Markov property); weighted mean and full 3x3
      covariance compared to m(u), sigma2(u) * 1 with statistical error bars.

Library versions used: python 3.13.18, numpy 2.5.3, scipy 1.18.1, sympy 1.14.0
Seed: 20261113.  Run (from this directory):  python3 check_a.py
"""
import numpy as np
import sympy as sp
from scipy.integrate import quad

rng = np.random.default_rng(20261113)

# ---------------------------------------------------------------- A1 symbolic
print("=== A1: symbolic completing-the-square (one Cartesian component) ===")
x, xp, y, u, s, D = sp.symbols('x xp y u s D')   # no assumptions declared
tau = u + s
m = (s*x + u*xp)/tau
sig2 = 2*D*u*s/tau
lhs = -(x - y)**2/(4*D*u) - (y - xp)**2/(4*D*s)
rhs = -(y - m)**2/(2*sig2) - (x - xp)**2/(4*D*tau)
diff = sp.cancel(sp.together(lhs - rhs))
print("exponent identity: cancel(lhs - rhs) =", diff)
# prefactor (one component): (4 pi D u)^(-1/2) (4 pi D s)^(-1/2) / (4 pi D tau)^(-1/2)
# compare squares to avoid any branch choice for the square root
pref_sq = (4*sp.pi*D*tau)/((4*sp.pi*D*u)*(4*sp.pi*D*s))
target_sq = 1/(2*sp.pi*sig2)
print("prefactor^2 identity: cancel(pref^2 - 1/(2 pi sigma2)) =",
      sp.cancel(pref_sq - target_sq))
# a deliberately wrong variance must NOT pass (shows the test can fail)
wrong = -(y - m)**2/(2*(D*u*s/tau)) - (x - xp)**2/(4*D*tau)
print("control with wrong sigma2 = D u s/tau: cancel(lhs - wrong) == 0 ?",
      sp.cancel(sp.together(lhs - wrong)) == 0)

# ---------------------------------------------------------------- A2 quadrature
print("\n=== A2: quadrature of the raw 1D product (rel tol 1e-8) ===")
def p0(a, b, t, D):
    """1D free kernel (4 pi D t)^(-1/2) exp(-(a-b)^2/(4 D t))."""
    return np.exp(-(a - b)**2/(4*D*t))/np.sqrt(4*np.pi*D*t)

def moments_1d(xa, xb, uu, tt, D):
    f = lambda yy: p0(xa, yy, uu, D)*p0(yy, xb, tt - uu, D)
    lo = min(xa, xb) - 40*np.sqrt(D*tt)
    hi = max(xa, xb) + 40*np.sqrt(D*tt)
    # Break points from the problem data only: the two kernel centres and
    # multiples of the widths sqrt(2 D u), sqrt(2 D (tau-u)) of the two INDIVIDUAL
    # free kernels.  (Run 1 used only {xa, xb}; adaptive quad then missed half of
    # the peak at u/tau = 1e-6 and 1 - 1e-6.  This is a change to the check.)
    w1 = np.sqrt(2*D*uu); w2 = np.sqrt(2*D*(tt - uu))
    pts = sorted({xa, xb} | {xa + j*w1 for j in (-8, -4, -2, -1, 1, 2, 4, 8)}
                          | {xb + j*w2 for j in (-8, -4, -2, -1, 1, 2, 4, 8)})
    pts = [p_ for p_ in pts if lo < p_ < hi]
    opts = dict(points=pts, limit=400, epsabs=0, epsrel=1e-13)
    Z = quad(f, lo, hi, **opts)[0]
    M1 = quad(lambda yy: yy*f(yy), lo, hi, **opts)[0]/Z
    M2 = quad(lambda yy: (yy - M1)**2*f(yy), lo, hi, **opts)[0]/Z
    return Z, M1, M2

worst = 0.0
nfail = 0
cases = []
for k in range(8):                                      # random interior cases
    D_ = rng.uniform(0.1, 2.0); tt = rng.uniform(0.05, 2.0)
    xa, xb = rng.normal(0, 1.5, 2); uu = rng.uniform(0.02, 0.98)*tt
    cases.append((D_, tt, xa, xb, uu))
for frac in (1e-6, 1e-3, 1 - 1e-3, 1 - 1e-6):          # near the boundaries u->0, u->tau
    cases.append((0.5, 0.25, 0.3, -0.7, frac*0.25))
print(" D       tau     x       x'      u/tau      relerr(Z)  relerr(mean)  relerr(var)")
for (D_, tt, xa, xb, uu) in cases:
    Z, M1, M2 = moments_1d(xa, xb, uu, tt, D_)
    Zth = p0(xa, xb, tt, D_)
    mth = ((tt - uu)*xa + uu*xb)/tt
    vth = 2*D_*uu*(tt - uu)/tt
    eZ = abs(Z/Zth - 1)
    em = abs(M1 - mth)/max(abs(mth), np.sqrt(vth))      # scale: the larger of |m| and sigma
    ev = abs(M2/vth - 1)
    errs = [eZ, em, ev]
    if any((not np.isfinite(e)) or e > 1e-8 for e in errs):
        nfail += 1
    worst = max(worst, *errs)
    print(f"{D_:7.4f} {tt:7.4f} {xa:7.3f} {xb:7.3f} {uu/tt:10.3e}   {eZ:9.2e}  {em:11.2e}  {ev:10.2e}")
print(f"A2 worst relative error = {worst:.2e}; cases failing tol 1e-8: {nfail} of {len(cases)}")

# ---------------------------------------------------------------- A3 sampled paths
print("\n=== A3: importance-weighted free Brownian paths (3D) ===")
D_ = 0.5; tt = 1.0
xa = np.array([0.4, -0.3, 0.2]); xb = np.array([-0.5, 0.6, 0.1])
M = 64                       # time steps
P = 400_000                  # paths
dt = tt/M
inc = rng.normal(0.0, np.sqrt(2*D_*dt), size=(P, M, 3)).astype(np.float64)
W = xa + np.cumsum(inc, axis=1)          # W[:, k-1] = position at time k*dt
def rho0_3d(a, b, t):
    return np.exp(-np.sum((a - b)**2, axis=-1)/(4*D_*t))/(4*np.pi*D_*t)**1.5
print(" u/tau   ESS/P   max|mean-m|/se   max|var-s2|/se   max|offdiag|/se")
fails3 = 0
for k in (8, 19, 32, 45, 56):
    uu = k*dt
    Y = W[:, k - 1]
    w = rho0_3d(Y, xb, tt - uu)
    w = w/np.sum(w)
    ess = 1.0/np.sum(w**2)
    mean = w @ Y
    C = (Y - mean).T @ ((Y - mean)*w[:, None])
    mth = ((tt - uu)*xa + uu*xb)/tt
    s2 = 2*D_*uu*(tt - uu)/tt
    # standard errors from the effective sample size
    se_mean = np.sqrt(s2/ess)
    se_var = s2*np.sqrt(2.0/ess)
    se_off = s2/np.sqrt(ess)
    zm = np.max(np.abs(mean - mth))/se_mean
    zv = np.max(np.abs(np.diag(C) - s2))/se_var
    zo = np.max(np.abs(C[np.triu_indices(3, 1)]))/se_off
    if max(zm, zv, zo) > 5 or not np.isfinite(max(zm, zv, zo)):
        fails3 += 1
    print(f" {uu/tt:5.3f}  {ess/P:6.3f}   {zm:12.2f}   {zv:14.2f}   {zo:14.2f}")
print(f"A3: cases with any |z| > 5: {fails3} of 5")
# a wrong covariance (factor 2 off) must be detected by the same statistic:
uu = 32*dt; Y = W[:, 31]; w = rho0_3d(Y, xb, tt - uu); w /= w.sum(); ess = 1/np.sum(w**2)
mean = w @ Y; C = (Y - mean).T @ ((Y - mean)*w[:, None])
s2wrong = D_*uu*(tt - uu)/tt
print("control: z for wrong sigma2 = D u(tau-u)/tau at u=tau/2:",
      f"{np.max(np.abs(np.diag(C) - s2wrong))/(s2wrong*np.sqrt(2/ess)):.1f}")
```

Output (round-3 re-run; identical to round 1's run 2 and to round 2). Note on audit finding F1.3(2), which did not list this script: A3 combines three z-scores with Python's built-in `max`, which would hide a NaN in the second or third position. Each printed entry is itself a numpy maximum over components, which does propagate NaN, and all fifteen printed values are finite. So this run is unaffected. The script is frozen and was not edited (R16).

`out/check_a.out`:

```text
=== A1: symbolic completing-the-square (one Cartesian component) ===
exponent identity: cancel(lhs - rhs) = 0
prefactor^2 identity: cancel(pref^2 - 1/(2 pi sigma2)) = 0
control with wrong sigma2 = D u s/tau: cancel(lhs - wrong) == 0 ? False

=== A2: quadrature of the raw 1D product (rel tol 1e-8) ===
 D       tau     x       x'      u/tau      relerr(Z)  relerr(mean)  relerr(var)
 0.4496  1.6834  -0.345   0.565  5.450e-01    2.22e-16     4.53e-17    0.00e+00
 1.4490  1.0163  -0.718  -1.122  1.838e-01    0.00e+00     0.00e+00    0.00e+00
 1.6277  0.6385  -0.296   0.960  7.514e-01    1.11e-16     1.71e-16    1.11e-16
 0.9870  1.5694  -2.284  -0.894  8.931e-01    2.22e-16     4.26e-16    2.22e-16
 0.4044  0.6479  -1.794  -0.345  1.983e-01    5.55e-16     5.90e-16    0.00e+00
 1.1229  1.3833  -2.527   0.578  6.462e-01    1.11e-16     2.63e-16    0.00e+00
 0.8848  0.9112  -1.584  -1.712  8.304e-01    2.22e-16     0.00e+00    1.11e-16
 0.6216  0.2294   0.096   0.718  2.639e-01    0.00e+00     0.00e+00    2.22e-16
 0.5000  0.2500   0.300  -0.700  1.000e-06    1.27e-14     5.55e-16    7.89e-14
 0.5000  0.2500   0.300  -0.700  1.000e-03    0.00e+00     3.71e-16    0.00e+00
 0.5000  0.2500   0.300  -0.700  9.990e-01    7.77e-16     3.18e-16    2.22e-15
 0.5000  0.2500   0.300  -0.700  1.000e+00    3.33e-15     1.59e-16    5.86e-14
A2 worst relative error = 7.89e-14; cases failing tol 1e-8: 0 of 12

=== A3: importance-weighted free Brownian paths (3D) ===
 u/tau   ESS/P   max|mean-m|/se   max|var-s2|/se   max|offdiag|/se
 0.125   0.815           1.83             1.25             1.54
 0.297   0.600           0.89             0.84             0.30
 0.500   0.377           1.30             1.67             0.83
 0.703   0.183           1.33             0.89             0.71
 0.875   0.053           0.97             0.48             1.08
A3: cases with any |z| > 5: 0 of 5
control: z for wrong sigma2 = D u(tau-u)/tau at u=tau/2: 276.6
```

### 4.3 Checks of part (b)

The code under test is `slice_kernel.py`: (B7) by adaptive and by Gauss–Legendre quadrature, (B13), (B16), and the radial kernel (C6) used in (c). Its executable code is unchanged from round 1; only the `radial_kernels` docstring was corrected (`ast_compare.py`, below). The checks are in `check_b.py` [N], revised in round 2 for audit findings F1.2 and F1.3. The diff against round 1 is given after the output.

Pass/fail hygiene (round 2). Every pass/fail comparison is guarded with `np.isfinite`, and NaN counts as failure. Every warning raised anywhere in the script is counted per section; round 1 relied on Python's default filter, which prints only the first warning per source line. Every call of the code under test that raised a warning is re-evaluated by an independent mpmath tanh-sinh quadrature of (B7) at 30 and 40 digits. In B5 and B7, the verdict is re-taken with the mpmath value.

- B1. Tests Lemma 2 (equation (B3)) against a tensor Gauss–Legendre quadrature in spherical coordinates centred on the nucleus, and against Monte Carlo, at $|\mathbf m|/\sigma \in \{0, 0.01, 0.3, 1, 2.5, 5\}$ in random directions.
  Would have caught: a wrong prefactor or argument scaling in (B3), e.g. $|\mathbf m|/\sigma$ for $|\mathbf m|/\sqrt2\sigma$.
  Would not catch: a misuse of the lemma downstream (B2 covers that), or an error in my transcription of the Gaussian density, which both sides use.
  [A] Radial range truncated at $|\mathbf m| + 12\sigma$.
- B2 (the main check of (b)). Starts from the definition (0.1) with raw free kernels and $1/|\mathbf y| = (2/\sqrt\pi)\int_0^\infty e^{-k^2|\mathbf y|^2}dk$, then adaptive quadrature in $k$ and $u$. Eight points from the nucleus out to $\sim7\sqrt{D\tau}$.
  Would have caught: any error in (A6)–(A7), in Lemma 2, in the substitutions (B5)–(B7), or in the prefactor $\tfrac12q^2\sqrt{\tau/D}$. The negative control (variance doubled) is off by $11.5\%$.
  Would not catch: an error in the Gaussian representation of $1/r$ (an elementary identity), or an error shared by both sides. They share only the constant $\sqrt\pi$; `I_direct` uses none of the module's functions.
- B3. The diagonal closed form (B13), and with it Craig's identity (B12), against (B7) at $|\mathbf x|/\sqrt{D\tau} = 10^{-4}$–$20$.
  Would have caught: an error in (B12)–(B13).
  Would not catch: an error in (B7) itself (B2 covers it), or an error common to scipy's `erf` and `erfc`, which the two sides use separately.
- B4. Value at the origin (B10) at three parameter sets with a $10^{-13}$ criterion (new in round 2), and the bound (B11) on 400 random points.
  Would have caught: a sign error, a wrong origin value, or a bound violation by the implementation of (B7).
  Would not catch: an error in (B7) itself, since the bound is derived from (B7) and a wrong (B7) could still satisfy it (B2 covers that); or a violation confined to a region the 400 log-uniform points miss.
- B5. The small-distance expansion (B14) against the remainder bound (B15) at $\epsilon = 10^{-1}$ down to $10^{-3}$, and the linear coefficient measured at $\epsilon = 10^{-5}$ in three configurations.
  Would have caught: a wrong linear coefficient, or a bound that fails.
  Would not catch: an error in the proof that yields a different but still valid bound.
  All 15 table calls raised scipy's roundoff `IntegrationWarning` (requested tolerance $\epsilon_{\mathrm{rel}} = 10^{-14}$, $\epsilon_{\mathrm{abs}} = 10^{-17}$, near machine precision). The mpmath values differ from scipy's by at most $2.7\times10^{-15}$. The bound margins are $5\times10^{-7}$ to $10^{-2}$, so the re-taken verdicts are unchanged. Three further warned calls belong to the slope lines; the slope printed at $\epsilon = 10^{-5}$ is from scipy, and its mpmath re-evaluation differs at the same $10^{-15}$ level (listed at the end of the output).
- B6. (i) Classical form (B16) and the erfc bound (B17) at $d/\sqrt{D\tau} = 2$–$66$, with a roundoff allowance of $10^{-14}|I_V|$. Four calls warned. Their mpmath values differ by at most $2.2\times10^{-16}$, and adding that to the printed $I_V - I_{\mathrm{cl}}$ leaves every case inside its window: for example $-1.11\times10^{-16} - 2.8\times10^{-17}$ against an allowance of $1.7\times10^{-15}$ at $d/\sqrt{D\tau} = 16.4$.
  Would have caught: a wrong classical form, a wrong sign of $I_{\mathrm q}$, or a violated erfc bound where the bound exceeds roundoff (the first two rows).
  Would not catch: an error common to `I_coulomb_quad` and `I_classical` (they share only numpy). For $d/\sqrt{D\tau} \ge 8$ the bound is below roundoff, so those rows test only $I_V = I_{\mathrm{cl}}$ to roundoff.
  (ii) Through-nucleus asymptotics (B19), now with a pass criterion. The bracket difference decays as $\approx 1/(4\kappa^2)$, from $2.6\times10^{-2}$ at $\kappa = 3$ to $2.5\times10^{-7}$ at $\kappa = 1000$.
  Would have caught: a wrong constant $\gamma_{\mathrm E}/2 + \ln2$ (hence a wrong cited $\psi(\tfrac12)$), or a wrong power of the logarithm.
  Would not catch: anything about the subleading term, which is observed but not claimed.
  (iii) New in round 2 (F1.2(1)). The closed form (B16) against adaptive quadrature of $\int_0^1dt/|\mathbf x + t\boldsymbol\Delta|$ in four configurations, printing the round-1 intermediate numerator and denominator. In the same-ray case $|\mathbf x'| < |\mathbf x|$ they are $1.4\times10^{-17}$ and $0$, i.e. $0/0$ in floating point, while (B16) agrees with the quadrature exactly.
  Result: 1 of 4 failed. The case $\mathbf x' = 10^{-6}\mathbf x$ differs by $4.8\times10^{-12}$ against the tolerance $10^{-12}$. I report it as a failure and did not change the check. The diagnostic `diag_b6iii.py` (below) computes the exact value in two independent ways with mpmath at 50 digits, which agree to $10^{-45}$. It shows that the inaccurate side is the reference (scipy `quad`, relative error $5.3\times10^{-12}$, on an integrand that is nearly log-singular at $t = 1$). The code under test, `I_classical`, is off by $4.8\times10^{-13}$, the result of cancellation in $S - \delta = 2\times10^{-6}\,r$. The diagnostic also shows the cancellation-free form $S - \delta = 2(rr' + \mathbf x\cdot\mathbf x')/(S + \delta)$ (error $10^{-16}$). `I_classical` is used only in these checks; the production far-field branch uses its own log1p form in a regime with no such cancellation, and is checked by C4.
  Would have caught: an error in (B16) in the collinear configurations.
  Would not catch: an error in the split (B5) $\to I_{\mathrm{cl}} + I_{\mathrm q}$ itself, which (i) covers.
- B7. New in round 2, as evidence for Open question 7. At fixed $\mathbf x' = (2, 0.5, -0.3)\sqrt{D\tau}$, the symmetrised slope tends to $q^2/2D$ with deviation $-4\times10^{-6}$ to $-6\times10^{-6}$ at $\epsilon = 10^{-5}$, decreasing linearly in $\epsilon$. All 24 calls at $\pm\mathbf x$ (12 direction–$\epsilon$ pairs) and the call at $\mathbf x = 0$ raised the roundoff warning, so every printed value was recomputed with mpmath, as marked with $*$.
  Would have caught: a one-argument cusp coefficient different from $q^2/2D$ at this $\mathbf x'$.
  Would not catch: a different behaviour at other $\mathbf x'$ or directions not tested, or a correction such as $|\mathbf x|^2\ln|\mathbf x|$ that is invisible at this precision. It is evidence, not a proof.

Warnings summary: 47 calls of the code under test warned (B5: 18, B6: 4, B7: 25), all with the same message (roundoff prevents the requested tolerance). The largest difference between scipy and mpmath(30) is $2.7\times10^{-15}$, and mpmath(30) and mpmath(40) agree to $\le 8\times10^{-31}$. No warnings were raised in B1–B4, including the check side of B2.

`code/slice_kernel.py`:

```python
"""
slice_kernel.py -- the code UNDER TEST for P003.S04 (parts (b) and (c)).

Everything here implements formulas derived in the answer:
  (B7)  I_V(x,x') = -(q^2/2) sqrt(tau/D) * int_0^pi dphi h(z(phi)),
        z(phi) = |cos^2(phi/2) x + sin^2(phi/2) x'| / (sqrt(D tau) sin phi),
        h(z) = erf(z)/z,  h(0) = 2/sqrt(pi).
  (B13) diagonal closed form.
  (B16) classical (straight-line) form.
  (C6)  radial kernel K_l(r,r') via the variable v.
The check scripts compare these against computations that start from the
problem statement.

Library versions: python 3.13.18, numpy 2.5.3, scipy 1.18.1
"""
import numpy as np
from scipy.special import erf, erfc, eval_legendre
from scipy.integrate import quad
from numpy.polynomial.legendre import leggauss

SQPI = np.sqrt(np.pi)


def h(z):
    """erf(z)/z for z >= 0, with the removable singularity at z = 0."""
    z = np.asarray(z, dtype=float)
    out = np.empty_like(z)
    small = z < 1e-4
    zs = z[small]
    out[small] = (2/SQPI)*(1 - zs**2/3 + zs**4/10)   # truncation error < z^6/21 < 1e-25
    zl = z[~small]
    out[~small] = erf(zl)/zl
    return out


# ------------------------------------------------------------------ part (b)
def _z_of_phi(phi, x, xp, D, tau):
    c2 = np.cos(phi/2)**2
    s2 = np.sin(phi/2)**2
    y0 = c2*np.asarray(x, float) + s2*np.asarray(xp, float)
    return np.linalg.norm(y0)/(np.sqrt(D*tau)*np.sin(phi))


def I_coulomb_quad(x, xp, D, q2, tau, epsabs=1e-15, epsrel=1e-13):
    """(B7) evaluated by adaptive quadrature in phi.
    Break points at phi ~ |x|/sqrt(D tau) and pi - |x'|/sqrt(D tau) (times 0.1, 1, 10),
    where h(z) switches from 2/sqrt(pi) to 1/z near the end points.  Added after
    check_b run 1, in which quad missed this feature for |x|/sqrt(D tau) = 1e-5."""
    f = lambda phi: float(h(np.array([_z_of_phi(phi, x, xp, D, tau)]))[0])
    L = np.sqrt(D*tau)
    fx = np.linalg.norm(x)/L; fxp = np.linalg.norm(xp)/L
    pts = set()
    for c in (0.1, 1.0, 10.0):
        if 0 < c*fx < 1.0:
            pts.add(c*fx)
        if 0 < c*fxp < 1.0:
            pts.add(np.pi - c*fxp)
    pts = sorted(pts)
    val = quad(f, 0.0, np.pi, epsabs=epsabs, epsrel=epsrel, limit=500,
               points=pts if pts else None)[0]
    return -0.5*q2*np.sqrt(tau/D)*val


def I_coulomb_gl(x, xp, D, q2, tau, nphi=200):
    """(B7) evaluated by nphi-point Gauss-Legendre in phi."""
    xg, wg = leggauss(nphi)
    phi = 0.5*np.pi*(xg + 1)
    w = 0.5*np.pi*wg
    x = np.asarray(x, float); xp = np.asarray(xp, float)
    y0 = np.cos(phi/2)[:, None]**2*x + np.sin(phi/2)[:, None]**2*xp
    z = np.linalg.norm(y0, axis=1)/(np.sqrt(D*tau)*np.sin(phi))
    return -0.5*q2*np.sqrt(tau/D)*np.sum(w*h(z))


def I_diag_closed(r, D, q2, tau):
    """(B13): I_V(x,x) for |x| = r > 0."""
    rho = r/np.sqrt(D*tau)
    F = 1 - np.exp(-rho**2) + SQPI*rho*erfc(rho)
    return -q2*tau*F/r


def I_classical(x, xp, D, q2, tau):
    """(B16): -q^2 tau int_0^1 dt / |x + t (x'-x)|, closed form."""
    p = np.linalg.norm(x); pp = np.linalg.norm(xp)
    d = np.linalg.norm(np.asarray(xp, float) - np.asarray(x, float))
    if d == 0:
        return -q2*tau/p
    return -q2*tau*np.log((p + pp + d)/(p + pp - d))/d


# ------------------------------------------------------------------ part (c)
class Coulomb:
    """Gaussian average <V> for V = -q2/|y|: -q2 erf(a/b)/a, with b^2 = 2 sigma^2."""
    def __init__(self, q2=1.0):
        self.q2 = q2

    def avg(self, a, b2):
        b = np.sqrt(b2)
        return -self.q2*h(a/b)/b


class Harmonic:
    """Gaussian average <V> for V = (k/2)|y|^2: (k/2)(a^2 + 3 sigma^2), 3 sigma^2 = 1.5 b^2."""
    def __init__(self, k=1.0):
        self.k = k

    def avg(self, a, b2):
        return 0.5*self.k*(a**2 + 1.5*b2)


def radial_grid(R, panel, m):
    """Composite m-point Gauss-Legendre on [0, R] with panels of length `panel`."""
    npan = int(round(R/panel))
    xg, wg = leggauss(m)
    edges = np.linspace(0.0, R, npan + 1)
    r = (0.5*(edges[1:, None] - edges[:-1, None])*(xg[None, :] + 1) + edges[:-1, None]).ravel()
    w = (0.5*(edges[1:, None] - edges[:-1, None])*wg[None, :]).ravel()
    return r, w


def radial_kernels(r1, r2, pot, D, tau, ls=(0, 1, 2), nphi=64, nv=48,
                   vcut=46.0, chunk=1500, far_closed_form=True):
    """
    (C6): K_l(r,r') = (4 pi D tau)^(-1/2) exp(-(r-r')^2/(4 D tau))
                      * int_0^{r r'/(D tau)} dv exp(-v) P_l(1 - 2 D tau v/(r r')) exp(-I_V)
    with I_V = tau * int_0^pi dphi (sin phi / 2) <V>(a, b),
         t = sin^2(phi/2),  b^2 = 4 D tau t (1-t),
         a^2 = ((1-t) r + t r')^2 - b^2 v.
    r1, r2: 1D arrays of equal length (pairs).  Returns dict l -> array.

    Far-field path (Coulomb only, far_closed_form=True): if
        min(r,r')^2/(D tau) - V >= 36,  V = min(r r'/(D tau), vcut),
    then a(t)/b(t) >= 6 for all t and all v in [0, V] (because
    a^2/b^2 = c^2/b^2 - v, c >= min(r,r'), b^2 <= D tau), and
    a^2 >= min(r,r')^2 - D tau V >= 36 D tau, so as in (B17)
    |I_V - I_cl| <= q^2 tau erfc(6)/(6 sqrt(D tau)) ~ 3.6e-18 q^2 tau/sqrt(D tau).
    (Round 2: docstring corrected; round 1 had min(r,r') in the denominator,
    which is not a lower bound for a.  No change to executable code.)
    There I_V is replaced by the closed form (B16) with |x-x'| = s,
        s^2 = (r-r')^2 + 4 D tau v,  I_cl = -q^2 tau log1p(2 s/(r+r'-s))/s.
    """
    xf, wf = leggauss(nphi)
    phi = 0.5*np.pi*(xf + 1)
    wphi = 0.5*np.pi*wf*np.sin(phi)/2           # includes dt = (sin phi / 2) dphi
    t = np.sin(phi/2)**2
    b2 = 4*D*tau*t*(1 - t)
    xv, wvg = leggauss(nv)
    pref = 1.0/np.sqrt(4*np.pi*D*tau)
    out = {l: np.empty(len(r1)) for l in ls}
    r1 = np.asarray(r1, float); r2 = np.asarray(r2, float)
    vmax_all = r1*r2/(D*tau)
    far_all = np.zeros(len(r1), bool)
    if far_closed_form and isinstance(pot, Coulomb):
        far_all = np.minimum(r1, r2)**2/(D*tau) - np.minimum(vmax_all, vcut) >= 36.0
    for i0 in range(0, len(r1), chunk):
        a1 = r1[i0:i0 + chunk]; a2 = r2[i0:i0 + chunk]
        far = far_all[i0:i0 + chunk]
        vmax = vmax_all[i0:i0 + chunk]
        V = np.minimum(vmax, vcut)
        v = 0.5*V[:, None]*(xv[None, :] + 1)                 # (C, nv)
        wv = 0.5*V[:, None]*wvg[None, :]
        I = np.empty_like(v)
        nr = ~far
        if np.any(nr):
            c = (1 - t)[None, :]*a1[nr, None] + t[None, :]*a2[nr, None]      # (Cn, nphi)
            asq = c[:, :, None]**2 - b2[None, :, None]*v[nr, None, :]        # (Cn, nphi, nv)
            a = np.sqrt(np.maximum(asq, 0.0))
            avgV = pot.avg(a, np.broadcast_to(b2[None, :, None], a.shape))
            I[nr] = tau*np.einsum('p,cpv->cv', wphi, avgV)
        if np.any(far):
            S = (a1[far] + a2[far])[:, None]
            sd = np.sqrt((a1[far] - a2[far])[:, None]**2 + 4*D*tau*v[far])
            I[far] = -pot.q2*tau*np.log1p(2*sd/(S - sd))/sd
        E = wv*np.exp(-v - I)
        mu = 1 - 2*D*tau*v/(a1*a2)[:, None]
        g = pref*np.exp(-(a1 - a2)**2/(4*D*tau))
        for l in ls:
            out[l][i0:i0 + chunk] = g*np.sum(E*eval_legendre(l, mu), axis=1)
    return out


def build_matrices(R, panel, m, pot, D, tau, ls=(0, 1, 2), nphi=64, nv=48,
                   ecut=40.0, vcut=46.0):
    """Symmetric Nystrom matrices A_l = W^(1/2) K_l W^(1/2) on the composite grid.
    Pairs with (r-r')^2/(4 D tau) > ecut are set to zero (kernel < e^-ecut * prefactor)."""
    r, w = radial_grid(R, panel, m)
    N = len(r)
    I, J = np.triu_indices(N)
    keep = (r[I] - r[J])**2/(4*D*tau) <= ecut
    I = I[keep]; J = J[keep]
    K = radial_kernels(r[I], r[J], pot, D, tau, ls=ls, nphi=nphi, nv=nv, vcut=vcut)
    sw = np.sqrt(w)
    mats = {}
    for l in ls:
        A = np.zeros((N, N))
        A[I, J] = sw[I]*K[l]*sw[J]
        A[J, I] = A[I, J]
        mats[l] = A
    return r, w, mats, len(I)
```

`code/check_b.py`:

```python
"""
check_b.py -- checks for part (b) of P003.S04.

B1  Lemma (B3): E[1/|Y|], Y ~ N(m, s^2 1_3)  =  erf(|m|/(sqrt2 s))/|m|.
    Compared with (i) a tensor Gauss-Legendre quadrature in spherical
    coordinates centred on the NUCLEUS (r dr dOmega removes 1/r), m in a
    generic direction, and (ii) Monte Carlo with a fixed seed.
B2  The one-dimensional integral (B7) against a direct quadrature of the
    ORIGINAL definition of I_V: raw free kernels, 1/|y| written as
    (2/sqrt(pi)) int_0^inf dk exp(-k^2 |y|^2), which makes the y-integral a
    product of three 1D integrals of raw kernels; then k and u by adaptive
    quadrature.  Neither the completed square of (a) nor the erf formula
    is used on this side.  Points at, near and far from the nucleus.
B3  Diagonal closed form (B13) against (B7).
B4  Value at the origin (B10) and the uniform bound (B11) on random points.
B5  Small-distance expansion (B14) with its rigorous remainder bound (B15).
B6  Large distance: classical form + erfc bound (B16)-(B17); through-origin
    asymptotics (B19); (iii, round 2) the closed form (B16) in the collinear
    cases, including the one where the round-1 intermediate form is 0/0.
B7  (round 2) One-argument cusp: at FIXED x' (not small), the symmetrised slope
    [I(x,x') + I(-x,x') - 2 I(0,x')]/(2|x|) as |x| -> 0, compared with q^2/(2D).
    Numerical evidence for Open question 7 only; no proof is claimed.

Library versions: python 3.13.18, numpy 2.5.3, scipy 1.18.1
Seed: 20261113.  Run (from this directory):  python3 check_b.py
Revision (run 2): I_coulomb_quad given break points near the phi end points
(code under test changed: only its adaptive-quadrature break points); B6(i)
given a roundoff allowance.  Run 1 log kept as check_b_run1_PARTFAIL.out.
Revision (round 2, audit F1.3/F1.2): every pass/fail comparison guarded with
np.isfinite (NaN counts as failure); every warning raised anywhere is recorded
per section (Python's default filter printed only the first one per source
line in round 1); every call of the code under test (I_coulomb_quad) that
raised a warning is re-evaluated independently with mpmath (tanh-sinh, 30 and
40 digits) and the pass/fail verdict is re-taken with that value; pass
criterion added to B6(ii); B6(iii) and B7 added.  mpmath 1.3.0.
"""
import time
import warnings
import numpy as np
import mpmath as mp
from scipy.integrate import quad
from scipy.special import erf
from slice_kernel import I_coulomb_quad as _I_coulomb_quad
from slice_kernel import (h, I_coulomb_gl, I_diag_closed, I_classical, SQPI)

# ------------------------------------------------- warning bookkeeping (round 2)
SECTION = ["B0"]
WCOUNT = {}
def _showwarning(message, category, filename, lineno, file=None, line=None):
    WCOUNT[SECTION[0]] = WCOUNT.get(SECTION[0], 0) + 1
warnings.showwarning = _showwarning
warnings.simplefilter("always")
WARNED = []      # calls of the code under test that raised a warning

def I_coulomb_quad(x, xp, D, q2, tau, **kw):
    """Wrapper: calls slice_kernel.I_coulomb_quad and records any warning with its arguments."""
    with warnings.catch_warnings(record=True) as wl:
        warnings.simplefilter("always")
        val = _I_coulomb_quad(x, xp, D, q2, tau, **kw)
    if wl:
        WCOUNT[SECTION[0]] = WCOUNT.get(SECTION[0], 0) + len(wl)
        WARNED.append(dict(sec=SECTION[0], x=np.array(x, float), xp=np.array(xp, float),
                           D=D, q2=q2, tau=tau, val=val, msg=str(wl[0].message).split('.')[0]))
    return val

def I_mpmath(x, xp, D, q2, tau, dps):
    """(B7) by mpmath tanh-sinh quadrature at `dps` digits, same break points as the code under test."""
    mp.mp.dps = dps
    X = [mp.mpf(float(v)) for v in x]; XP = [mp.mpf(float(v)) for v in xp]
    Lm = mp.sqrt(mp.mpf(D)*mp.mpf(tau))
    def f(phi):
        c2 = mp.cos(phi/2)**2; s2 = mp.sin(phi/2)**2
        z = mp.sqrt(sum((c2*a + s2*b)**2 for a, b in zip(X, XP)))/(Lm*mp.sin(phi))
        return 2/mp.sqrt(mp.pi) if z == 0 else mp.erf(z)/z
    fx = float(mp.sqrt(sum(a*a for a in X))/Lm); fxp = float(mp.sqrt(sum(b*b for b in XP))/Lm)
    pts = sorted({c*fx for c in (0.1, 1.0, 10.0) if 0 < c*fx < 1.0} |
                 {float(mp.pi) - c*fxp for c in (0.1, 1.0, 10.0) if 0 < c*fxp < 1.0})
    val = mp.quad(f, [mp.mpf(0)] + [mp.mpf(p_) for p_ in pts] + [mp.pi])
    return -mp.mpf(q2)/2*mp.sqrt(mp.mpf(tau)/mp.mpf(D))*val

def report_warnings(sec):
    n = WCOUNT.get(sec, 0)
    mine = [w for w in WARNED if w["sec"] == sec]
    print(f"  [{sec}: warnings raised in this section: {n}; of these from the code under test: {len(mine)}]")

rng = np.random.default_rng(20261113)
EG = 0.5772156649015329   # Euler's gamma

# ======================================================================= B1
SECTION[0] = "B1"
print("=== B1: Gaussian average of 1/|y| (Lemma B3) ===")
def avg_inv_r_sph(mvec, s, nr=400, nc=400, nphi=256):
    """Spherical-coordinate quadrature about the origin of N(y;m,s^2)/|y|."""
    mm = np.linalg.norm(mvec)
    Rmax = mm + 12*s
    xr, wr = np.polynomial.legendre.leggauss(nr)
    r = 0.5*Rmax*(xr + 1); wr = 0.5*Rmax*wr
    xc, wc = np.polynomial.legendre.leggauss(nc)          # cos(theta)
    ph = 2*np.pi*np.arange(nphi)/nphi; wph = 2*np.pi/nphi  # periodic trapezoid
    st = np.sqrt(1 - xc**2)
    nx = st[:, None]*np.cos(ph)[None, :]; ny = st[:, None]*np.sin(ph)[None, :]
    nz = np.broadcast_to(xc[:, None], nx.shape)
    tot = 0.0
    for ri, wri in zip(r, wr):
        d2 = (ri*nx - mvec[0])**2 + (ri*ny - mvec[1])**2 + (ri*nz - mvec[2])**2
        f = np.exp(-d2/(2*s*s))                            # r^2 / r = r
        tot += wri*ri*np.sum(wc[:, None]*f)*wph
    return tot/(2*np.pi*s*s)**1.5

def lemma(mvec, s):
    mm = np.linalg.norm(mvec)
    return np.sqrt(2/np.pi)/s if mm == 0 else erf(mm/(np.sqrt(2)*s))/mm

print(" |m|/s     s       quad/lemma-1    MC/lemma-1   MC_se/lemma")
nf = 0
for ratio in (0.0, 0.01, 0.3, 1.0, 2.5, 5.0):
    s = rng.uniform(0.2, 2.0)
    d = rng.normal(size=3); d /= np.linalg.norm(d)
    mvec = ratio*s*d
    L = lemma(mvec, s)
    Q = avg_inv_r_sph(mvec, s)
    Y = mvec + s*rng.normal(size=(2_000_000, 3))
    vals = 1/np.linalg.norm(Y, axis=1)
    MC = vals.mean(); se = vals.std()/np.sqrt(len(vals))
    ok = abs(Q/L - 1) < 1e-9 and abs(MC - L) < 5*se
    nf += (not ok)
    print(f" {ratio:5.2f}  {s:6.3f}   {Q/L-1:12.2e}   {MC/L-1:11.2e}   {se/L:10.2e}")
print(f"B1 failures (quad tol 1e-9, MC tol 5 se): {nf} of 6")
report_warnings("B1")

# ======================================================================= B2
SECTION[0] = "B2"
print("\n=== B2: one-dimensional integral (B7) vs direct quadrature of the definition ===")
def p0(a, b, t, D):
    return np.exp(-(a - b)**2/(4*D*t))/np.sqrt(4*np.pi*D*t)

def g1(xa, xb, k, uu, tt, D):
    """int dy p0(xa,y;u) exp(-k^2 y^2) p0(y,xb;tau-u) / p0(xa,xb;tau), raw kernels."""
    lo = min(xa, xb, 0.0) - 40*np.sqrt(D*tt); hi = max(xa, xb, 0.0) + 40*np.sqrt(D*tt)
    w1 = np.sqrt(2*D*uu); w2 = np.sqrt(2*D*(tt - uu))
    pts = {xa, xb, 0.0} | {xa + j*w1 for j in (-6, -3, -1, 1, 3, 6)} \
                        | {xb + j*w2 for j in (-6, -3, -1, 1, 3, 6)}
    if k > 0:
        pts |= {j/k for j in (-3, -1, 1, 3)}
    pts = sorted(p_ for p_ in pts if lo < p_ < hi)
    f = lambda y: p0(xa, y, uu, D)*np.exp(-k*k*y*y)*p0(y, xb, tt - uu, D)
    return quad(f, lo, hi, points=pts, limit=400, epsabs=0, epsrel=1e-12)[0]/p0(xa, xb, tt, D)

def I_direct(x, xp, D, q2, tt):
    def G(uu):
        integrand = lambda k: g1(x[0], xp[0], k, uu, tt, D)*g1(x[1], xp[1], k, uu, tt, D) \
                              * g1(x[2], xp[2], k, uu, tt, D)
        val = quad(integrand, 0, np.inf, limit=400, epsabs=0, epsrel=1e-10)[0]
        return -q2*(2/SQPI)*val
    # change of variable u = tau (1 - cos phi)/2 (independent of the answer)
    F = lambda ph: G(tt*(1 - np.cos(ph))/2)*(tt/2)*np.sin(ph)
    return quad(F, 0, np.pi, limit=200, epsabs=0, epsrel=1e-9)[0]

pts_b2 = [
    ("H  origin",          0.5, 1.0, 0.25, [0, 0, 0],               [0, 0, 0]),
    ("H  x=0, x' near",    0.5, 1.0, 0.25, [0, 0, 0],               [0.05, 0.02, -0.03]),
    ("H  both near",       0.5, 1.0, 0.25, [0.01, 0, 0],            [0, 0.012, 0.005]),
    ("H  through origin",  0.5, 1.0, 0.25, [0.3, 0.1, -0.2],        [-0.3, -0.1, 0.2]),
    ("gen generic",        0.37, 1.9, 0.8, [0.7, -0.2, 0.4],        [0.1, 0.9, -0.3]),
    ("gen far",            0.37, 1.9, 0.8, [4.0, 1.0, -0.5],        [3.6, 1.5, 0.2]),
    ("H  tau=.5 mid",      0.5, 1.0, 0.5,  [2.0, 0, 0],             [1.5, 1.2, 0]),
    ("gen very near",      1.3, 0.6, 0.1,  [0.002, -0.001, 0.0005], [0.003, 0.0, -0.002]),
]
print(" case                 I_direct              I_(B7)quad            I_(B7)GL200           rel(quad)  rel(GL)   t[s]")
nf = 0
for name, D, q2, tt, x, xp in pts_b2:
    x = np.array(x, float); xp = np.array(xp, float)
    t0 = time.time()
    Id = I_direct(x, xp, D, q2, tt)
    dt_ = time.time() - t0
    Iq = I_coulomb_quad(x, xp, D, q2, tt)
    Ig = I_coulomb_gl(x, xp, D, q2, tt, nphi=200)
    e1 = abs(Iq/Id - 1); e2 = abs(Ig/Id - 1)
    ok = np.isfinite(Id) and e1 < 1e-7 and e2 < 1e-7
    nf += (not ok)
    print(f" {name:18s} {Id:20.13e} {Iq:20.13e} {Ig:20.13e}   {e1:8.1e}  {e2:8.1e}  {dt_:5.1f}")
print(f"B2 failures (tol 1e-7 relative): {nf} of {len(pts_b2)}")
# negative control: a variance off by a factor 2 inside (B7) must be detected
name, D, q2, tt, x, xp = pts_b2[4]
x = np.array(x); xp = np.array(xp)
Iwrong = I_coulomb_quad(x, xp, 2*D, q2, tt)   # (B7) with sigma^2 doubled == D -> 2D in (B7); mean unchanged
print(f"negative control (sigma^2 doubled in B7) at '{name}': rel diff vs direct = "
      f"{abs(Iwrong/I_direct(x, xp, D, q2, tt) - 1):.2e}")
report_warnings("B2")

# ======================================================================= B3
SECTION[0] = "B3"
print("\n=== B3: diagonal closed form (B13) vs (B7) ===")
D, q2, tt = 0.37, 1.9, 0.8
L = np.sqrt(D*tt)
worst = 0; nf3 = 0
for rr in (1e-4, 1e-2, 0.1, 0.5, 1.0, 2.0, 5.0, 20.0):
    xv = rr*L*np.array([0.6, 0.0, 0.8])
    a = I_diag_closed(rr*L, D, q2, tt); b = I_coulomb_quad(xv, xv, D, q2, tt)
    rel = abs(a/b - 1)
    bad = (not np.isfinite(rel)) or rel > 1e-11          # NaN counts as failure (round 2)
    nf3 += bad
    worst = rel if not np.isfinite(rel) else max(worst, rel)
    print(f" |x|/sqrt(D tau) = {rr:8.1e}:  closed {a:+.15e}   (B7) {b:+.15e}   rel {rel:.1e}")
print(f"B3 worst relative difference: {worst:.1e}; failures (tol 1e-11, NaN = failure): {nf3} of 8")
report_warnings("B3")

# ======================================================================= B4
SECTION[0] = "B4"
print("\n=== B4: value at origin and uniform bound ===")
nf4 = 0
for (D, q2, tt) in ((0.5, 1.0, 0.5), (0.37, 1.9, 0.8), (1.3, 0.6, 0.1)):
    I0 = I_coulomb_quad([0, 0, 0], [0, 0, 0], D, q2, tt)
    rel = abs(I0/(-q2*np.sqrt(np.pi*tt/D)) - 1)
    nf4 += (not np.isfinite(rel)) or rel > 1e-13
    print(f" D={D}, q2={q2}, tau={tt}:  I(0,0) = {I0:+.15e}   -q2 sqrt(pi tau/D) = "
          f"{-q2*np.sqrt(np.pi*tt/D):+.15e}   rel {rel:.1e}")
print(f" origin-value failures (tol 1e-13, NaN = failure): {nf4} of 3")
D, q2, tt = 0.37, 1.9, 0.8
Ib = q2*np.sqrt(np.pi*tt/D)
viol = 0; mx = 0
for _ in range(400):
    sc = 10**rng.uniform(-3, 1.5)*np.sqrt(D*tt)
    x = rng.normal(size=3)*sc; xp = rng.normal(size=3)*sc*10**rng.uniform(-1, 1)
    Iv = I_coulomb_gl(x, xp, D, q2, tt, nphi=200)
    if np.isfinite(Iv):
        mx = max(mx, -Iv/Ib)
    viol += (not np.isfinite(Iv)) or (Iv > 0) or (-Iv > Ib*(1 + 1e-12))   # NaN = violation (round 2)
print(f" 400 random points: max |I|/bound = {mx:.6f}; violations of -bound <= I <= 0 (NaN counted): {viol}")
report_warnings("B4")

# ======================================================================= B5
SECTION[0] = "B5"
print("\n=== B5: small-distance expansion (B14) with remainder bound (B15) ===")
D, q2, tt = 0.37, 1.9, 0.8
L = np.sqrt(D*tt)
I0 = -q2*np.sqrt(np.pi*tt/D)
dirs = [rng.normal(size=3) for _ in range(6)]
print(" eps      |rem|/(q2 sqrt(tau/D) eps^2)   bound/(q2 sqrt(tau/D) eps^2)   ok")
nf = 0
for eps in (1e-1, 3e-2, 1e-2, 3e-3, 1e-3):
    worst_ratio = 0; worst_bound = 0; okall = True
    for j in range(0, 6, 2):
        ux = dirs[j]/np.linalg.norm(dirs[j]); uxp = dirs[j + 1]/np.linalg.norm(dirs[j + 1])
        x = eps*L*ux; xp = eps*L*uxp*0.7
        nw = len(WARNED)
        Iv = I_coulomb_quad(x, xp, D, q2, tt, epsabs=1e-17, epsrel=1e-14)
        vals = [Iv]
        if len(WARNED) > nw:      # round 2: verdict re-taken with an independent mpmath value
            vals.append(float(I_mpmath(x, xp, D, q2, tt, 30)))
        rx = np.linalg.norm(x)/L; rxp = np.linalg.norm(xp)/L; rd = np.linalg.norm(xp - x)/L
        bound = q2*np.sqrt(tt/D)*((rx**3 + rxp**3)/12
                                  + rd*(rx + rxp + (2 - np.pi/2)*rd)/(3*SQPI))
        scale = q2*np.sqrt(tt/D)*eps**2
        for val in vals:
            rem = val - (I0 + q2/(2*D)*(np.linalg.norm(x) + np.linalg.norm(xp)))
            okall &= bool(np.isfinite(rem)) and abs(rem) <= bound*(1 + 1e-6) + 1e-14
            worst_ratio = max(worst_ratio, abs(rem)/scale)
        if len(vals) > 1:
            print(f"   (eps={eps:.0e}, case {j//2}: scipy warned; mpmath(30) - scipy = {vals[1]-vals[0]:+.1e};"
                  f" bound margin (bound - |rem|) = {bound - abs(vals[0] - (I0 + q2/(2*D)*(np.linalg.norm(x) + np.linalg.norm(xp)))):.2e})")
        worst_bound = max(worst_bound, bound/scale)
    nf += (not okall)
    print(f" {eps:7.1e}   {worst_ratio:14.6f}                 {worst_bound:14.6f}              {okall}")
print(f"B5 cases violating the bound: {nf} of 5")
# coefficient of the linear term measured directly (diagonal and off-diagonal):
for (lab, fx, fxp) in (("diagonal x'=x", 1.0, 1.0), ("x'=0", 1.0, 0.0), ("x'=-x", 1.0, -1.0)):
    e = 1e-5
    ux = np.array([0.36, 0.48, 0.8])
    x = e*L*ux*fx; xp = e*L*ux*fxp
    Iv = I_coulomb_quad(x, xp, D, q2, tt, epsabs=1e-17, epsrel=1e-14)
    slope = (Iv - I0)/(np.linalg.norm(x) + np.linalg.norm(xp))
    print(f" measured (I - I0)/(|x|+|x'|) at eps=1e-5, {lab:14s}: {slope:.8f};  q2/(2D) = {q2/(2*D):.8f}")
report_warnings("B5")

# ======================================================================= B6
SECTION[0] = "B6"
print("\n=== B6: large distances ===")
D, q2, tt = 0.37, 1.9, 0.8
L = np.sqrt(D*tt)
print(" (i) segment far from the nucleus: (B7) vs classical (B16), erfc bound (B17)")
nf = 0
for R in (2, 4, 8, 16, 64):
    x = R*L*np.array([1.0, 0.2, -0.1]); xp = x + L*np.array([0.5, -0.8, 0.3])
    # distance from origin to the segment
    dvec = xp - x; tst = np.clip(-x @ dvec/(dvec @ dvec), 0, 1); dmin = np.linalg.norm(x + tst*dvec)
    Iv = I_coulomb_quad(x, xp, D, q2, tt, epsabs=1e-18, epsrel=1e-14)
    Ic = I_classical(x, xp, D, q2, tt)
    bnd = q2*tt*L*np.exp(-dmin**2/(D*tt))/(SQPI*dmin**2)
    # roundoff allowance 1e-14 |I| on both sides (run 1 had none and flagged -1.7e-16 as a violation)
    ok = (-1e-14*abs(Iv) <= Iv - Ic <= bnd*(1 + 1e-9) + 1e-14*abs(Iv))
    nf += (not ok)
    print(f"  d/sqrt(Dtau)={dmin/L:6.2f}: I={Iv:+.12e} I_cl={Ic:+.12e} I-I_cl={Iv-Ic:+.2e} bound={bnd:.2e} {ok}")
print(f"  violations: {nf} of 5")
print(" (ii) segment through the nucleus, x' = -x: (B7) vs -(q2 tau/|x|)[ln(|x|/sqrt(D tau)) + gamma/2 + ln 2]")
dl = []
for kap in (3, 10, 30, 100, 1000):
    x = kap*L*np.array([0.0, 0.6, 0.8])
    Iv = I_coulomb_quad(x, -x, D, q2, tt, epsabs=1e-18, epsrel=1e-13)
    Ias = -(q2*tt/(kap*L))*(np.log(kap) + EG/2 + np.log(2))
    br = -Iv*(kap*L)/(q2*tt)          # = |x| J, should approach ln(kappa) + gamma/2 + ln 2
    dlt = br - (np.log(kap) + EG/2 + np.log(2)); dl.append(dlt)
    print(f"  |x|/sqrt(Dtau)={kap:6d}:  I={Iv:+.10e}  asympt={Ias:+.10e}  "
          f"|x|J - (ln kappa + gamma/2 + ln2) = {dlt:+.3e}")
okii = all(np.isfinite(dl)) and all(abs(dl[i + 1]) < abs(dl[i]) for i in range(len(dl) - 1)) and abs(dl[-1]) < 1e-6
print(f"  (ii) pass criterion (round 2): |difference| strictly decreasing in kappa and < 1e-6 at kappa = 1000: {okii}")

print(" (iii) closed form (B16) in collinear cases (finding F1.2(1)); reference = adaptive quad of int_0^1 dt/|x+t(x'-x)|")
nf6 = 0
x0 = L*np.array([1.2, 0.4, -0.3])
for lab, x, xp in (("same ray, |x'| < |x|", x0, 0.35*x0), ("same ray, |x'| > |x|", x0, 2.5*x0),
                   ("generic", x0, L*np.array([-0.4, 1.1, 0.9])), ("x' = x/1e6 (near nucleus)", x0, 1e-6*x0)):
    dlt_ = xp - x; dd = np.linalg.norm(dlt_)
    direct = quad(lambda t: 1/np.linalg.norm(x + t*dlt_), 0, 1, epsabs=0, epsrel=1e-13, limit=200)[0]
    Icl = I_classical(x, xp, D, q2, tt)/(-q2*tt)
    num = dd*np.linalg.norm(xp) + dlt_ @ xp; den = dd*np.linalg.norm(x) + dlt_ @ x
    rel = abs(Icl/direct - 1)
    bad = (not np.isfinite(rel)) or rel > 1e-12
    nf6 += bad
    print(f"  {lab:26s}: (B16)/(-q2 tau) = {Icl:.15e}  direct = {direct:.15e}  rel = {rel:.1e};"
          f"  round-1 intermediate num, den = {num:+.2e}, {den:+.2e}")
print(f"  (iii) failures (tol 1e-12, NaN = failure): {nf6} of 4")
report_warnings("B6")

# ======================================================================= B7
SECTION[0] = "B7"
print("\n=== B7: one-argument cusp at fixed x' (evidence for Open question 7; no proof claimed) ===")
D, q2, tt = 0.37, 1.9, 0.8
L = np.sqrt(D*tt)
xp7 = L*np.array([2.0, 0.5, -0.3])
I0x = I_coulomb_quad([0, 0, 0], xp7, D, q2, tt, epsabs=1e-17, epsrel=1e-14)
dirs7 = [np.array([1.0, 0.0, 0.0]), np.array([0.0, 0.6, 0.8]), np.array([0.48, -0.6, 0.64])]
devs = []
print(" eps      symmetrised slope (3 directions) / (q2/2D) - 1")
for eps in (1e-2, 1e-3, 1e-4, 1e-5):
    row = []
    for u_ in dirs7:
        x = eps*L*u_/np.linalg.norm(u_)
        nw = len(WARNED)
        Ip = I_coulomb_quad(x, xp7, D, q2, tt, epsabs=1e-17, epsrel=1e-14)
        Im = I_coulomb_quad(-x, xp7, D, q2, tt, epsabs=1e-17, epsrel=1e-14)
        if len(WARNED) > nw:      # round 2: if any call warned, use mpmath for all three values
            Ip = float(I_mpmath(x, xp7, D, q2, tt, 30)); Im = float(I_mpmath(-x, xp7, D, q2, tt, 30))
            I0u = float(I_mpmath([0, 0, 0], xp7, D, q2, tt, 30)); tag = "*"
        else:
            I0u = I0x; tag = ""
        slope = (Ip + Im - 2*I0u)/(2*np.linalg.norm(x))
        row.append((slope/(q2/(2*D)) - 1, tag))
    devs.append(max(abs(v) for v, _ in row))
    print(f" {eps:7.1e}   " + "  ".join(f"{v:+.3e}{t:1s}" for v, t in row))
print(" (* = scipy warned for this direction; the three values were recomputed with mpmath at 30 digits)")
ok7 = all(np.isfinite(devs)) and all(devs[i + 1] < devs[i] for i in range(len(devs) - 1)) and devs[-1] < 1e-3
print(f"B7 criterion (max deviation strictly decreasing, < 1e-3 at eps = 1e-5): {ok7}")
report_warnings("B7")

# ======================================================================= warned calls
print("\n=== Independent re-evaluation of every call of the code under test that raised a warning ===")
print(f" total warned calls of I_coulomb_quad: {len(WARNED)}")
for w in WARNED:
    v30 = I_mpmath(w['x'], w['xp'], w['D'], w['q2'], w['tau'], 30)
    v40 = I_mpmath(w['x'], w['xp'], w['D'], w['q2'], w['tau'], 40)
    print(f"  [{w['sec']}] |x|/sqrt(Dtau)={np.linalg.norm(w['x'])/np.sqrt(w['D']*w['tau']):.1e}, "
          f"|x'|/sqrt(Dtau)={np.linalg.norm(w['xp'])/np.sqrt(w['D']*w['tau']):.1e}: scipy = {w['val']:+.16e}, "
          f"mpmath(30) - scipy = {float(v30) - w['val']:+.1e}, mpmath(40) - mpmath(30) = {float(v40 - v30):+.1e}  ({w['msg']})")
```

Output (round-3 re-run; identical to round 2 except the last column, t[s], of the B2 table, which is the wall-clock time of the direct quadrature):

`out/check_b.out`:

```text
=== B1: Gaussian average of 1/|y| (Lemma B3) ===
 |m|/s     s       quad/lemma-1    MC/lemma-1   MC_se/lemma
  0.00   0.531       2.33e-14      5.44e-04     5.31e-04
  0.01   0.338       2.33e-14     -1.68e-04     5.25e-04
  0.30   1.616       2.04e-14     -2.12e-04     5.39e-04
  1.00   0.214       3.06e-14      2.19e-04     5.30e-04
  2.50   1.147       4.93e-14     -5.35e-04     3.72e-04
  5.00   1.233       5.37e-14      1.91e-04     1.52e-04
B1 failures (quad tol 1e-9, MC tol 5 se): 0 of 6
  [B1: warnings raised in this section: 0; of these from the code under test: 0]

=== B2: one-dimensional integral (B7) vs direct quadrature of the definition ===
 case                 I_direct              I_(B7)quad            I_(B7)GL200           rel(quad)  rel(GL)   t[s]
 H  origin          -1.2533141373156e+00 -1.2533141373155e+00 -1.2533141373155e+00    5.4e-14   5.4e-14   20.6
 H  x=0, x' near    -1.1946958298627e+00 -1.1946958298627e+00 -1.1946958298627e+00    1.3e-14   9.9e-15   97.1
 H  both near       -1.2305368027521e+00 -1.2305368027521e+00 -1.2305368027592e+00    2.4e-15   5.8e-12  293.7
 H  through origin  -7.9551387465550e-01 -7.9551387465550e-01 -7.9551387465551e-01    1.6e-15   6.9e-15   85.6
 gen generic        -2.1677509028156e+00 -2.1677509028156e+00 -2.1677509028156e+00    1.1e-14   1.6e-14   51.9
 gen far            -3.7900179881858e-01 -3.7900179881858e-01 -3.7900179881858e-01    3.3e-16   5.8e-15   10.5
 H  tau=.5 mid      -2.6505573984670e-01 -2.6505573984665e-01 -2.6505573984665e-01    2.0e-13   1.9e-13    8.3
 gen very near      -2.9359490487333e-01 -2.9359490487334e-01 -2.9359490205795e-01    2.7e-14   9.6e-09  473.3
B2 failures (tol 1e-7 relative): 0 of 8
negative control (sigma^2 doubled in B7) at 'gen generic': rel diff vs direct = 1.15e-01
  [B2: warnings raised in this section: 0; of these from the code under test: 0]

=== B3: diagonal closed form (B13) vs (B7) ===
 |x|/sqrt(D tau) =  1.0e-04:  closed -4.951629773498179e+00   (B7) -4.951629773498480e+00   rel 6.1e-14
 |x|/sqrt(D tau) =  1.0e-02:  closed -4.923971465041460e+00   (B7) -4.923971465041459e+00   rel 4.4e-16
 |x|/sqrt(D tau) =  1.0e-01:  closed -4.672992304974638e+00   (B7) -4.672992304974636e+00   rel 4.4e-16
 |x|/sqrt(D tau) =  5.0e-01:  closed -3.610420674887467e+00   (B7) -3.610420674887466e+00   rel 2.2e-16
 |x|/sqrt(D tau) =  1.0e+00:  closed -2.544959639027192e+00   (B7) -2.544959639027191e+00   rel 4.4e-16
 |x|/sqrt(D tau) =  2.0e+00:  closed -1.394486242160225e+00   (B7) -1.394486242160225e+00   rel 2.2e-16
 |x|/sqrt(D tau) =  5.0e+00:  closed -5.587631127911471e-01   (B7) -5.587631127911471e-01   rel 0.0e+00
 |x|/sqrt(D tau) =  2.0e+01:  closed -1.396907781978235e-01   (B7) -1.396907781978234e-01   rel 2.2e-16
B3 worst relative difference: 6.1e-14; failures (tol 1e-11, NaN = failure): 0 of 8
  [B3: warnings raised in this section: 0; of these from the code under test: 0]

=== B4: value at origin and uniform bound ===
 D=0.5, q2=1.0, tau=0.5:  I(0,0) = -1.772453850905516e+00   -q2 sqrt(pi tau/D) = -1.772453850905516e+00   rel 0.0e+00
 D=0.37, q2=1.9, tau=0.8:  I(0,0) = -4.951909155054409e+00   -q2 sqrt(pi tau/D) = -4.951909155054410e+00   rel 2.2e-16
 D=1.3, q2=0.6, tau=0.1:  I(0,0) = -2.949541496692358e-01   -q2 sqrt(pi tau/D) = -2.949541496692358e-01   rel 2.2e-16
 origin-value failures (tol 1e-13, NaN = failure): 0 of 3
 400 random points: max |I|/bound = 0.999707; violations of -bound <= I <= 0 (NaN counted): 0
  [B4: warnings raised in this section: 0; of these from the code under test: 0]

=== B5: small-distance expansion (B14) with remainder bound (B15) ===
 eps      |rem|/(q2 sqrt(tau/D) eps^2)   bound/(q2 sqrt(tau/D) eps^2)   ok
   (eps=1e-01, case 0: scipy warned; mpmath(30) - scipy = -1.8e-15; bound margin (bound - |rem|) = 1.05e-02)
   (eps=1e-01, case 1: scipy warned; mpmath(30) - scipy = -1.8e-15; bound margin (bound - |rem|) = 5.25e-03)
   (eps=1e-01, case 2: scipy warned; mpmath(30) - scipy = +0.0e+00; bound margin (bound - |rem|) = 1.02e-02)
 1.0e-01         0.394467                       0.771630              True
   (eps=3e-02, case 0: scipy warned; mpmath(30) - scipy = -8.9e-16; bound margin (bound - |rem|) = 8.96e-04)
   (eps=3e-02, case 1: scipy warned; mpmath(30) - scipy = -8.9e-16; bound margin (bound - |rem|) = 4.63e-04)
   (eps=3e-02, case 2: scipy warned; mpmath(30) - scipy = -1.8e-15; bound margin (bound - |rem|) = 8.74e-04)
 3.0e-02         0.407349                       0.763795              True
   (eps=1e-02, case 0: scipy warned; mpmath(30) - scipy = -8.9e-16; bound margin (bound - |rem|) = 9.79e-05)
   (eps=1e-02, case 1: scipy warned; mpmath(30) - scipy = -1.8e-15; bound margin (bound - |rem|) = 5.11e-05)
   (eps=1e-02, case 2: scipy warned; mpmath(30) - scipy = -8.9e-16; bound margin (bound - |rem|) = 9.55e-05)
 1.0e-02         0.411177                       0.761557              True
   (eps=3e-03, case 0: scipy warned; mpmath(30) - scipy = -8.9e-16; bound margin (bound - |rem|) = 8.76e-06)
   (eps=3e-03, case 1: scipy warned; mpmath(30) - scipy = -1.8e-15; bound margin (bound - |rem|) = 4.59e-06)
   (eps=3e-03, case 2: scipy warned; mpmath(30) - scipy = -8.9e-16; bound margin (bound - |rem|) = 8.55e-06)
 3.0e-03         0.412533                       0.760774              True
   (eps=1e-03, case 0: scipy warned; mpmath(30) - scipy = -1.8e-15; bound margin (bound - |rem|) = 9.71e-07)
   (eps=1e-03, case 1: scipy warned; mpmath(30) - scipy = -1.8e-15; bound margin (bound - |rem|) = 5.10e-07)
   (eps=1e-03, case 2: scipy warned; mpmath(30) - scipy = -2.7e-15; bound margin (bound - |rem|) = 9.48e-07)
 1.0e-03         0.412922                       0.760550              True
B5 cases violating the bound: 0 of 5
 measured (I - I0)/(|x|+|x'|) at eps=1e-5, diagonal x'=x : 2.56756757;  q2/(2D) = 2.56756757
 measured (I - I0)/(|x|+|x'|) at eps=1e-5, x'=0          : 2.56755998;  q2/(2D) = 2.56756757
 measured (I - I0)/(|x|+|x'|) at eps=1e-5, x'=-x         : 2.56755240;  q2/(2D) = 2.56756757
  [B5: warnings raised in this section: 18; of these from the code under test: 18]

=== B6: large distances ===
 (i) segment far from the nucleus: (B7) vs classical (B16), erfc bound (B17)
  d/sqrt(Dtau)=  2.05: I=-1.238026270917e+00 I_cl=-1.238674115991e+00 I-I_cl=+6.48e-04 bound=5.63e-03 True
  d/sqrt(Dtau)=  4.10: I=-6.526256113059e-01 I_cl=-6.526256115028e-01 I-I_cl=+1.97e-10 bound=4.74e-09 True
  d/sqrt(Dtau)=  8.20: I=-3.339840723419e-01 I_cl=-3.339840723419e-01 I-I_cl=-2.78e-16 bound=1.53e-31 True
  d/sqrt(Dtau)= 16.40: I=-1.687622254825e-01 I_cl=-1.687622254825e-01 I-I_cl=-1.11e-16 bound=1.07e-119 True
  d/sqrt(Dtau)= 65.58: I=-4.250191282070e-02 I_cl=-4.250191282070e-02 I-I_cl=-5.55e-17 bound=0.00e+00 True
  violations: 0 of 5
 (ii) segment through the nucleus, x' = -x: (B7) vs -(q2 tau/|x|)[ln(|x|/sqrt(D tau)) + gamma/2 + ln 2]
  |x|/sqrt(Dtau)=     3:  I=-1.9614147933e+00  asympt=-1.9373875154e+00  |x|J - (ln kappa + gamma/2 + ln2) = +2.580e-02
  |x|/sqrt(Dtau)=    10:  I=-9.1827735113e-01  asympt=-9.1758405055e-01  |x|J - (ln kappa + gamma/2 + ln2) = +2.482e-03
  |x|/sqrt(Dtau)=    30:  I=-4.0819786769e-01  asympt=-4.0817202054e-01  |x|J - (ln kappa + gamma/2 + ln2) = +2.775e-04
  |x|/sqrt(Dtau)=   100:  I=-1.5608908416e-01  asympt=-1.5608838576e-01  |x|J - (ln kappa + gamma/2 + ln2) = +2.500e-05
  |x|/sqrt(Dtau)=  1000:  I=-2.2041837344e-02  asympt=-2.2041836646e-02  |x|J - (ln kappa + gamma/2 + ln2) = +2.500e-07
  (ii) pass criterion (round 2): |difference| strictly decreasing in kappa and < 1e-6 at kappa = 1000: True
 (iii) closed form (B16) in collinear cases (finding F1.2(1)); reference = adaptive quad of int_0^1 dt/|x+t(x'-x)|
  same ray, |x'| < |x|      : (B16)/(-q2 tau) = 2.283563835884656e+00  direct = 2.283563835884656e+00  rel = 0.0e+00;  round-1 intermediate num, den = +1.39e-17, +0.00e+00
  same ray, |x'| > |x|      : (B16)/(-q2 tau) = 8.636799284139941e-01  direct = 8.636799284139940e-01  rel = 2.2e-16;  round-1 intermediate num, den = +3.75e+00, +1.50e+00
  generic                   : (B16)/(-q2 tau) = 1.741425295594002e+00  direct = 1.741425295594003e+00  rel = 1.1e-16;  round-1 intermediate num, den = +1.66e+00, +2.23e-01
  x' = x/1e6 (near nucleus) : (B16)/(-q2 tau) = 1.953341448324452e+01  direct = 1.953341448333811e+01  rel = 4.8e-12;  round-1 intermediate num, den = +0.00e+00, +0.00e+00
  (iii) failures (tol 1e-12, NaN = failure): 1 of 4
  [B6: warnings raised in this section: 4; of these from the code under test: 4]

=== B7: one-argument cusp at fixed x' (evidence for Open question 7; no proof claimed) ===
 eps      symmetrised slope (3 directions) / (q2/2D) - 1
 1.0e-02   -5.738e-03*  -4.086e-03*  -4.175e-03*
 1.0e-03   -5.765e-04*  -4.098e-04*  -4.188e-04*
 1.0e-04   -5.768e-05*  -4.100e-05*  -4.190e-05*
 1.0e-05   -5.768e-06*  -4.100e-06*  -4.190e-06*
 (* = scipy warned for this direction; the three values were recomputed with mpmath at 30 digits)
B7 criterion (max deviation strictly decreasing, < 1e-3 at eps = 1e-5): True
  [B7: warnings raised in this section: 25; of these from the code under test: 25]

=== Independent re-evaluation of every call of the code under test that raised a warning ===
 total warned calls of I_coulomb_quad: 47
  [B5] |x|/sqrt(Dtau)=1.0e-01, |x'|/sqrt(Dtau)=7.0e-02: scipy = -4.7254555057411896e+00, mpmath(30) - scipy = -1.8e-15, mpmath(40) - mpmath(30) = -1.4e-31  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B5] |x|/sqrt(Dtau)=1.0e-01, |x'|/sqrt(Dtau)=7.0e-02: scipy = -4.7164009725733456e+00, mpmath(30) - scipy = -1.8e-15, mpmath(40) - mpmath(30) = -8.1e-32  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B5] |x|/sqrt(Dtau)=1.0e-01, |x'|/sqrt(Dtau)=7.0e-02: scipy = -4.7244424620553209e+00, mpmath(30) - scipy = +0.0e+00, mpmath(40) - mpmath(30) = -5.1e-31  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B5] |x|/sqrt(Dtau)=3.0e-02, |x'|/sqrt(Dtau)=2.1e-02: scipy = -4.8816911113725041e+00, mpmath(30) - scipy = -8.9e-16, mpmath(40) - mpmath(30) = -4.6e-31  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B5] |x|/sqrt(Dtau)=3.0e-02, |x'|/sqrt(Dtau)=2.1e-02: scipy = -4.8808339715011488e+00, mpmath(30) - scipy = -8.9e-16, mpmath(40) - mpmath(30) = -6.1e-31  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B5] |x|/sqrt(Dtau)=3.0e-02, |x'|/sqrt(Dtau)=2.1e-02: scipy = -4.8815953482210768e+00, mpmath(30) - scipy = -1.8e-15, mpmath(40) - mpmath(30) = -4.0e-31  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B5] |x|/sqrt(Dtau)=1.0e-02, |x'|/sqrt(Dtau)=7.0e-03: scipy = -4.9282765981353576e+00, mpmath(30) - scipy = -8.9e-16, mpmath(40) - mpmath(30) = -2.8e-31  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B5] |x|/sqrt(Dtau)=1.0e-02, |x'|/sqrt(Dtau)=7.0e-03: scipy = -4.9281799789877141e+00, mpmath(30) - scipy = -1.8e-15, mpmath(40) - mpmath(30) = -9.9e-32  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B5] |x|/sqrt(Dtau)=1.0e-02, |x'|/sqrt(Dtau)=7.0e-03: scipy = -4.9282658048044796e+00, mpmath(30) - scipy = -8.9e-16, mpmath(40) - mpmath(30) = -6.8e-31  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B5] |x|/sqrt(Dtau)=3.0e-03, |x'|/sqrt(Dtau)=2.1e-03: scipy = -4.9447952982426333e+00, mpmath(30) - scipy = -8.9e-16, mpmath(40) - mpmath(30) = -5.2e-31  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B5] |x|/sqrt(Dtau)=3.0e-03, |x'|/sqrt(Dtau)=2.1e-03: scipy = -4.9447865586095334e+00, mpmath(30) - scipy = -1.8e-15, mpmath(40) - mpmath(30) = -2.0e-31  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B5] |x|/sqrt(Dtau)=3.0e-03, |x'|/sqrt(Dtau)=2.1e-03: scipy = -4.9447943219516333e+00, mpmath(30) - scipy = -8.9e-16, mpmath(40) - mpmath(30) = -3.4e-31  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B5] |x|/sqrt(Dtau)=1.0e-03, |x'|/sqrt(Dtau)=7.0e-04: scipy = -4.9495355654534956e+00, mpmath(30) - scipy = -1.8e-15, mpmath(40) - mpmath(30) = -7.4e-32  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B5] |x|/sqrt(Dtau)=1.0e-03, |x'|/sqrt(Dtau)=7.0e-04: scipy = -4.9495345929849570e+00, mpmath(30) - scipy = -1.8e-15, mpmath(40) - mpmath(30) = -7.7e-31  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B5] |x|/sqrt(Dtau)=1.0e-03, |x'|/sqrt(Dtau)=7.0e-04: scipy = -4.9495354568206631e+00, mpmath(30) - scipy = -2.7e-15, mpmath(40) - mpmath(30) = -7.0e-32  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B5] |x|/sqrt(Dtau)=1.0e-05, |x'|/sqrt(Dtau)=1.0e-05: scipy = -4.9518812168987703e+00, mpmath(30) - scipy = -8.9e-16, mpmath(40) - mpmath(30) = -4.8e-31  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B5] |x|/sqrt(Dtau)=1.0e-05, |x'|/sqrt(Dtau)=0.0e+00: scipy = -4.9518951860178548e+00, mpmath(30) - scipy = -1.8e-15, mpmath(40) - mpmath(30) = -3.4e-32  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B5] |x|/sqrt(Dtau)=1.0e-05, |x'|/sqrt(Dtau)=1.0e-05: scipy = -4.9518812170638338e+00, mpmath(30) - scipy = +0.0e+00, mpmath(40) - mpmath(30) = -7.2e-32  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B6] |x|/sqrt(Dtau)=2.0e+00, |x'|/sqrt(Dtau)=2.5e+00: scipy = -1.2380262709174561e+00, mpmath(30) - scipy = +2.2e-16, mpmath(40) - mpmath(30) = -9.4e-33  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B6] |x|/sqrt(Dtau)=8.2e+00, |x'|/sqrt(Dtau)=8.6e+00: scipy = -3.3398407234189281e-01, mpmath(30) - scipy = +0.0e+00, mpmath(40) - mpmath(30) = -1.2e-32  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B6] |x|/sqrt(Dtau)=1.6e+01, |x'|/sqrt(Dtau)=1.7e+01: scipy = -1.6876222548251019e-01, mpmath(30) - scipy = -2.8e-17, mpmath(40) - mpmath(30) = +1.3e-33  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B6] |x|/sqrt(Dtau)=6.6e+01, |x'|/sqrt(Dtau)=6.6e+01: scipy = -4.2501912820699782e-02, mpmath(30) - scipy = -1.4e-17, mpmath(40) - mpmath(30) = -1.2e-34  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B7] |x|/sqrt(Dtau)=0.0e+00, |x'|/sqrt(Dtau)=2.1e+00: scipy = -3.1605814555448699e+00, mpmath(30) - scipy = -4.4e-16, mpmath(40) - mpmath(30) = -2.8e-31  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B7] |x|/sqrt(Dtau)=1.0e-02, |x'|/sqrt(Dtau)=2.1e+00: scipy = -3.1384123036724554e+00, mpmath(30) - scipy = -4.4e-16, mpmath(40) - mpmath(30) = -5.7e-32  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B7] |x|/sqrt(Dtau)=1.0e-02, |x'|/sqrt(Dtau)=2.1e+00: scipy = -3.1549727492490742e+00, mpmath(30) - scipy = -4.4e-16, mpmath(40) - mpmath(30) = +1.9e-31  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B7] |x|/sqrt(Dtau)=1.0e-02, |x'|/sqrt(Dtau)=2.1e+00: scipy = -3.1464210442084726e+00, mpmath(30) - scipy = +0.0e+00, mpmath(40) - mpmath(30) = -2.4e-31  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B7] |x|/sqrt(Dtau)=1.0e-02, |x'|/sqrt(Dtau)=2.1e+00: scipy = -3.1469178543901504e+00, mpmath(30) - scipy = -8.9e-16, mpmath(40) - mpmath(30) = +2.1e-31  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B7] |x|/sqrt(Dtau)=1.0e-02, |x'|/sqrt(Dtau)=2.1e+00: scipy = -3.1447331328790775e+00, mpmath(30) - scipy = -4.4e-16, mpmath(40) - mpmath(30) = +2.4e-31  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B7] |x|/sqrt(Dtau)=1.0e-02, |x'|/sqrt(Dtau)=2.1e+00: scipy = -3.1486082536355791e+00, mpmath(30) - scipy = -8.9e-16, mpmath(40) - mpmath(30) = -3.4e-31  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B7] |x|/sqrt(Dtau)=1.0e-03, |x'|/sqrt(Dtau)=2.1e+00: scipy = -3.1583510854442123e+00, mpmath(30) - scipy = -4.4e-16, mpmath(40) - mpmath(30) = +2.4e-32  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B7] |x|/sqrt(Dtau)=1.0e-03, |x'|/sqrt(Dtau)=2.1e+00: scipy = -3.1600196208180216e+00, mpmath(30) - scipy = -4.4e-16, mpmath(40) - mpmath(30) = +3.4e-31  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B7] |x|/sqrt(Dtau)=1.0e-03, |x'|/sqrt(Dtau)=2.1e+00: scipy = -3.1591600922509562e+00, mpmath(30) - scipy = -8.9e-16, mpmath(40) - mpmath(30) = -8.2e-32  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B7] |x|/sqrt(Dtau)=1.0e-03, |x'|/sqrt(Dtau)=2.1e+00: scipy = -3.1592101483089539e+00, mpmath(30) - scipy = -8.9e-16, mpmath(40) - mpmath(30) = +1.0e-31  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B7] |x|/sqrt(Dtau)=1.0e-03, |x'|/sqrt(Dtau)=2.1e+00: scipy = -3.1589899142048168e+00, mpmath(30) - scipy = -8.9e-16, mpmath(40) - mpmath(30) = -1.2e-31  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B7] |x|/sqrt(Dtau)=1.0e-03, |x'|/sqrt(Dtau)=2.1e+00: scipy = -3.1593803514585499e+00, mpmath(30) - scipy = -4.4e-16, mpmath(40) - mpmath(30) = -4.3e-31  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B7] |x|/sqrt(Dtau)=1.0e-04, |x'|/sqrt(Dtau)=2.1e+00: scipy = -3.1603582832355674e+00, mpmath(30) - scipy = -4.4e-16, mpmath(40) - mpmath(30) = -1.7e-32  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B7] |x|/sqrt(Dtau)=1.0e-04, |x'|/sqrt(Dtau)=2.1e+00: scipy = -3.1605252624129383e+00, mpmath(30) - scipy = -8.9e-16, mpmath(40) - mpmath(30) = +3.1e-32  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B7] |x|/sqrt(Dtau)=1.0e-04, |x'|/sqrt(Dtau)=2.1e+00: scipy = -3.1604392658059903e+00, mpmath(30) - scipy = -4.4e-16, mpmath(40) - mpmath(30) = +8.8e-32  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B7] |x|/sqrt(Dtau)=1.0e-04, |x'|/sqrt(Dtau)=2.1e+00: scipy = -3.1604442751813089e+00, mpmath(30) - scipy = +0.0e+00, mpmath(40) - mpmath(30) = -2.8e-31  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B7] |x|/sqrt(Dtau)=1.0e-04, |x'|/sqrt(Dtau)=2.1e+00: scipy = -3.1604222340555377e+00, mpmath(30) - scipy = -1.8e-15, mpmath(40) - mpmath(30) = -2.8e-31  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B7] |x|/sqrt(Dtau)=1.0e-04, |x'|/sqrt(Dtau)=2.1e+00: scipy = -3.1604613071830201e+00, mpmath(30) - scipy = -4.4e-16, mpmath(40) - mpmath(30) = +2.6e-32  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B7] |x|/sqrt(Dtau)=1.0e-05, |x'|/sqrt(Dtau)=2.1e+00: scipy = -3.1605591369601935e+00, mpmath(30) - scipy = -4.4e-16, mpmath(40) - mpmath(30) = -2.7e-31  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B7] |x|/sqrt(Dtau)=1.0e-05, |x'|/sqrt(Dtau)=2.1e+00: scipy = -3.1605758361350658e+00, mpmath(30) - scipy = -4.4e-16, mpmath(40) - mpmath(30) = -8.4e-32  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B7] |x|/sqrt(Dtau)=1.0e-05, |x'|/sqrt(Dtau)=2.1e+00: scipy = -3.1605672360366981e+00, mpmath(30) - scipy = -8.9e-16, mpmath(40) - mpmath(30) = +4.5e-32  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B7] |x|/sqrt(Dtau)=1.0e-05, |x'|/sqrt(Dtau)=2.1e+00: scipy = -3.1605677370119460e+00, mpmath(30) - scipy = +8.9e-16, mpmath(40) - mpmath(30) = -9.5e-32  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B7] |x|/sqrt(Dtau)=1.0e-05, |x'|/sqrt(Dtau)=2.1e+00: scipy = -3.1605655327221180e+00, mpmath(30) - scipy = -4.4e-16, mpmath(40) - mpmath(30) = -2.7e-31  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
  [B7] |x|/sqrt(Dtau)=1.0e-05, |x'|/sqrt(Dtau)=2.1e+00: scipy = -3.1605694403290370e+00, mpmath(30) - scipy = -1.8e-15, mpmath(40) - mpmath(30) = +2.0e-31  (The occurrence of roundoff error is detected, which prevents 
  the requested tolerance from being achieved)
```

Diagnostic for the B6(iii) failure:

`code/diag_b6iii.py`:

```python
"""
diag_b6iii.py -- round 2 diagnostic for the one failing case of check_b.py B6(iii)
(x' = 1e-6 x, rel. difference 4.8e-12 between (B16) as coded in I_classical and
scipy quad).  Computes the exact value with mpmath (50 digits) in two independent
ways: the closed form (B16) in exact arithmetic, and tanh-sinh quadrature of
int_0^1 dt/|x + t(x'-x)|.  Then reports the error of each double-precision side.
Also shows the cancellation in S - delta and a cancellation-free rewriting
S - delta = 2(r r' + x.x')/(S + delta).
mpmath 1.3.0, numpy 2.5.3, scipy 1.18.1.  Run: python3 diag_b6iii.py
"""
import numpy as np, mpmath as mp
from scipy.integrate import quad
from slice_kernel import I_classical
mp.mp.dps = 50
D, q2, tt = 0.37, 1.9, 0.8
L = np.sqrt(D*tt)
x = L*np.array([1.2, 0.4, -0.3]); xp = 1e-6*x
# exact (in the double-precision inputs) via mpmath
X = [mp.mpf(float(v)) for v in x]; XP = [mp.mpf(float(v)) for v in xp]
dl = [b - a for a, b in zip(X, XP)]
r = mp.sqrt(sum(a*a for a in X)); rp = mp.sqrt(sum(b*b for b in XP)); d = mp.sqrt(sum(c*c for c in dl))
S = r + rp
closed_mp = mp.log((S + d)/(S - d))/d
quad_mp = mp.quad(lambda t: 1/mp.sqrt(sum((a + t*c)**2 for a, c in zip(X, dl))), [0, mp.mpf('0.9'), mp.mpf('0.999'), mp.mpf('0.99999'), 1])
print(f"mpmath closed form          = {mp.nstr(closed_mp, 25)}")
print(f"mpmath tanh-sinh quadrature = {mp.nstr(quad_mp, 25)}   (difference {mp.nstr(closed_mp - quad_mp, 3)})")
Icl = I_classical(x, xp, D, q2, tt)/(-q2*tt)
dq = quad(lambda t: 1/np.linalg.norm(x + t*(xp - x)), 0, 1, epsabs=0, epsrel=1e-13, limit=200)[0]
print(f"I_classical (double)  rel error vs exact = {float((Icl - closed_mp)/closed_mp):+.2e}")
print(f"scipy quad  (double)  rel error vs exact = {float((dq - closed_mp)/closed_mp):+.2e}")
Sd = np.linalg.norm(x) + np.linalg.norm(xp); dd = np.linalg.norm(xp - x)
print(f"S - delta in double = {Sd - dd:.17e}; exact = {mp.nstr(S - d, 17)}; rel error {float(((Sd - dd) - (S - d))/(S - d)):+.2e}")
alt = 2*(np.linalg.norm(x)*np.linalg.norm(xp) + x @ xp)/(Sd + dd)
print(f"2(r r' + x.x')/(S + delta) in double = {alt:.17e}; rel error {float((alt - (S - d))/(S - d)):+.2e}")
```

`out/diag_b6iii.out`:

```text
mpmath closed form          = 19.53341448323508653401997
mpmath tanh-sinh quadrature = 19.53341448323508653401997   (difference 9.13e-46)
I_classical (double)  rel error vs exact = +4.83e-13
scipy quad  (double)  rel error vs exact = +5.27e-12
S - delta in double = 1.41455293289904915e-06; exact = 1.4145529329084863e-6; rel error -6.67e-12
2(r r' + x.x')/(S + delta) in double = 1.41455293290848616e-06; rel error -9.21e-17
```

Code changes since round 1, all made in round 2 (the diffs were regenerated in round 3 from the byte-identical round-3 files): `check_b.py` (the check), then `slice_kernel.py` (docstring only), then the syntax-tree comparison confirming that the executable code under test is unchanged. `ast_compare.py` reads the round-1 and round-2 trees by absolute path; that round 3 equals round 2 byte for byte is checked by `compare_r3.py` (§4.10).

`out/diff_check_b_r2.txt`:

```diff
--- ../code/check_b.py	2026-11-13 04:44:33.183943354 -0500
+++ code/check_b.py	2026-11-25 14:18:36.967998969 -0500
@@ -15,25 +15,79 @@
 B4  Value at the origin (B10) and the uniform bound (B11) on random points.
 B5  Small-distance expansion (B14) with its rigorous remainder bound (B15).
 B6  Large distance: classical form + erfc bound (B16)-(B17); through-origin
-    asymptotics (B19).
+    asymptotics (B19); (iii, round 2) the closed form (B16) in the collinear
+    cases, including the one where the round-1 intermediate form is 0/0.
+B7  (round 2) One-argument cusp: at FIXED x' (not small), the symmetrised slope
+    [I(x,x') + I(-x,x') - 2 I(0,x')]/(2|x|) as |x| -> 0, compared with q^2/(2D).
+    Numerical evidence for Open question 7 only; no proof is claimed.
 
 Library versions: python 3.13.18, numpy 2.5.3, scipy 1.18.1
 Seed: 20261113.  Run (from this directory):  python3 check_b.py
 Revision (run 2): I_coulomb_quad given break points near the phi end points
 (code under test changed: only its adaptive-quadrature break points); B6(i)
 given a roundoff allowance.  Run 1 log kept as check_b_run1_PARTFAIL.out.
+Revision (round 2, audit F1.3/F1.2): every pass/fail comparison guarded with
+np.isfinite (NaN counts as failure); every warning raised anywhere is recorded
+per section (Python's default filter printed only the first one per source
+line in round 1); every call of the code under test (I_coulomb_quad) that
+raised a warning is re-evaluated independently with mpmath (tanh-sinh, 30 and
+40 digits) and the pass/fail verdict is re-taken with that value; pass
+criterion added to B6(ii); B6(iii) and B7 added.  mpmath 1.3.0.
 """
 import time
+import warnings
 import numpy as np
+import mpmath as mp
 from scipy.integrate import quad
 from scipy.special import erf
-from slice_kernel import (h, I_coulomb_quad, I_coulomb_gl, I_diag_closed,
-                          I_classical, SQPI)
+from slice_kernel import I_coulomb_quad as _I_coulomb_quad
+from slice_kernel import (h, I_coulomb_gl, I_diag_closed, I_classical, SQPI)
+
+# ------------------------------------------------- warning bookkeeping (round 2)
+SECTION = ["B0"]
+WCOUNT = {}
+def _showwarning(message, category, filename, lineno, file=None, line=None):
+    WCOUNT[SECTION[0]] = WCOUNT.get(SECTION[0], 0) + 1
+warnings.showwarning = _showwarning
+warnings.simplefilter("always")
+WARNED = []      # calls of the code under test that raised a warning
+
+def I_coulomb_quad(x, xp, D, q2, tau, **kw):
+    """Wrapper: calls slice_kernel.I_coulomb_quad and records any warning with its arguments."""
+    with warnings.catch_warnings(record=True) as wl:
+        warnings.simplefilter("always")
+        val = _I_coulomb_quad(x, xp, D, q2, tau, **kw)
+    if wl:
+        WCOUNT[SECTION[0]] = WCOUNT.get(SECTION[0], 0) + len(wl)
+        WARNED.append(dict(sec=SECTION[0], x=np.array(x, float), xp=np.array(xp, float),
+                           D=D, q2=q2, tau=tau, val=val, msg=str(wl[0].message).split('.')[0]))
+    return val
+
+def I_mpmath(x, xp, D, q2, tau, dps):
+    """(B7) by mpmath tanh-sinh quadrature at `dps` digits, same break points as the code under test."""
+    mp.mp.dps = dps
+    X = [mp.mpf(float(v)) for v in x]; XP = [mp.mpf(float(v)) for v in xp]
+    Lm = mp.sqrt(mp.mpf(D)*mp.mpf(tau))
+    def f(phi):
+        c2 = mp.cos(phi/2)**2; s2 = mp.sin(phi/2)**2
+        z = mp.sqrt(sum((c2*a + s2*b)**2 for a, b in zip(X, XP)))/(Lm*mp.sin(phi))
+        return 2/mp.sqrt(mp.pi) if z == 0 else mp.erf(z)/z
+    fx = float(mp.sqrt(sum(a*a for a in X))/Lm); fxp = float(mp.sqrt(sum(b*b for b in XP))/Lm)
+    pts = sorted({c*fx for c in (0.1, 1.0, 10.0) if 0 < c*fx < 1.0} |
+                 {float(mp.pi) - c*fxp for c in (0.1, 1.0, 10.0) if 0 < c*fxp < 1.0})
+    val = mp.quad(f, [mp.mpf(0)] + [mp.mpf(p_) for p_ in pts] + [mp.pi])
+    return -mp.mpf(q2)/2*mp.sqrt(mp.mpf(tau)/mp.mpf(D))*val
+
+def report_warnings(sec):
+    n = WCOUNT.get(sec, 0)
+    mine = [w for w in WARNED if w["sec"] == sec]
+    print(f"  [{sec}: warnings raised in this section: {n}; of these from the code under test: {len(mine)}]")
 
 rng = np.random.default_rng(20261113)
 EG = 0.5772156649015329   # Euler's gamma
 
 # ======================================================================= B1
+SECTION[0] = "B1"
 print("=== B1: Gaussian average of 1/|y| (Lemma B3) ===")
 def avg_inv_r_sph(mvec, s, nr=400, nc=400, nphi=256):
     """Spherical-coordinate quadrature about the origin of N(y;m,s^2)/|y|."""
@@ -72,8 +126,10 @@
     nf += (not ok)
     print(f" {ratio:5.2f}  {s:6.3f}   {Q/L-1:12.2e}   {MC/L-1:11.2e}   {se/L:10.2e}")
 print(f"B1 failures (quad tol 1e-9, MC tol 5 se): {nf} of 6")
+report_warnings("B1")
 
 # ======================================================================= B2
+SECTION[0] = "B2"
 print("\n=== B2: one-dimensional integral (B7) vs direct quadrature of the definition ===")
 def p0(a, b, t, D):
     return np.exp(-(a - b)**2/(4*D*t))/np.sqrt(4*np.pi*D*t)
@@ -130,25 +186,36 @@
 Iwrong = I_coulomb_quad(x, xp, 2*D, q2, tt)   # (B7) with sigma^2 doubled == D -> 2D in (B7); mean unchanged
 print(f"negative control (sigma^2 doubled in B7) at '{name}': rel diff vs direct = "
       f"{abs(Iwrong/I_direct(x, xp, D, q2, tt) - 1):.2e}")
+report_warnings("B2")
 
 # ======================================================================= B3
+SECTION[0] = "B3"
 print("\n=== B3: diagonal closed form (B13) vs (B7) ===")
 D, q2, tt = 0.37, 1.9, 0.8
 L = np.sqrt(D*tt)
-worst = 0
+worst = 0; nf3 = 0
 for rr in (1e-4, 1e-2, 0.1, 0.5, 1.0, 2.0, 5.0, 20.0):
     xv = rr*L*np.array([0.6, 0.0, 0.8])
     a = I_diag_closed(rr*L, D, q2, tt); b = I_coulomb_quad(xv, xv, D, q2, tt)
-    worst = max(worst, abs(a/b - 1))
-    print(f" |x|/sqrt(D tau) = {rr:8.1e}:  closed {a:+.15e}   (B7) {b:+.15e}   rel {abs(a/b-1):.1e}")
-print(f"B3 worst relative difference: {worst:.1e} (tol 1e-11)")
+    rel = abs(a/b - 1)
+    bad = (not np.isfinite(rel)) or rel > 1e-11          # NaN counts as failure (round 2)
+    nf3 += bad
+    worst = rel if not np.isfinite(rel) else max(worst, rel)
+    print(f" |x|/sqrt(D tau) = {rr:8.1e}:  closed {a:+.15e}   (B7) {b:+.15e}   rel {rel:.1e}")
+print(f"B3 worst relative difference: {worst:.1e}; failures (tol 1e-11, NaN = failure): {nf3} of 8")
+report_warnings("B3")
 
 # ======================================================================= B4
+SECTION[0] = "B4"
 print("\n=== B4: value at origin and uniform bound ===")
+nf4 = 0
 for (D, q2, tt) in ((0.5, 1.0, 0.5), (0.37, 1.9, 0.8), (1.3, 0.6, 0.1)):
     I0 = I_coulomb_quad([0, 0, 0], [0, 0, 0], D, q2, tt)
+    rel = abs(I0/(-q2*np.sqrt(np.pi*tt/D)) - 1)
+    nf4 += (not np.isfinite(rel)) or rel > 1e-13
     print(f" D={D}, q2={q2}, tau={tt}:  I(0,0) = {I0:+.15e}   -q2 sqrt(pi tau/D) = "
-          f"{-q2*np.sqrt(np.pi*tt/D):+.15e}")
+          f"{-q2*np.sqrt(np.pi*tt/D):+.15e}   rel {rel:.1e}")
+print(f" origin-value failures (tol 1e-13, NaN = failure): {nf4} of 3")
 D, q2, tt = 0.37, 1.9, 0.8
 Ib = q2*np.sqrt(np.pi*tt/D)
 viol = 0; mx = 0
@@ -156,11 +223,14 @@
     sc = 10**rng.uniform(-3, 1.5)*np.sqrt(D*tt)
     x = rng.normal(size=3)*sc; xp = rng.normal(size=3)*sc*10**rng.uniform(-1, 1)
     Iv = I_coulomb_gl(x, xp, D, q2, tt, nphi=200)
-    mx = max(mx, -Iv/Ib)
-    viol += (Iv > 0) or (-Iv > Ib*(1 + 1e-12))
-print(f" 400 random points: max |I|/bound = {mx:.6f}; violations of -bound <= I <= 0: {viol}")
+    if np.isfinite(Iv):
+        mx = max(mx, -Iv/Ib)
+    viol += (not np.isfinite(Iv)) or (Iv > 0) or (-Iv > Ib*(1 + 1e-12))   # NaN = violation (round 2)
+print(f" 400 random points: max |I|/bound = {mx:.6f}; violations of -bound <= I <= 0 (NaN counted): {viol}")
+report_warnings("B4")
 
 # ======================================================================= B5
+SECTION[0] = "B5"
 print("\n=== B5: small-distance expansion (B14) with remainder bound (B15) ===")
 D, q2, tt = 0.37, 1.9, 0.8
 L = np.sqrt(D*tt)
@@ -173,14 +243,23 @@
     for j in range(0, 6, 2):
         ux = dirs[j]/np.linalg.norm(dirs[j]); uxp = dirs[j + 1]/np.linalg.norm(dirs[j + 1])
         x = eps*L*ux; xp = eps*L*uxp*0.7
+        nw = len(WARNED)
         Iv = I_coulomb_quad(x, xp, D, q2, tt, epsabs=1e-17, epsrel=1e-14)
-        rem = Iv - (I0 + q2/(2*D)*(np.linalg.norm(x) + np.linalg.norm(xp)))
+        vals = [Iv]
+        if len(WARNED) > nw:      # round 2: verdict re-taken with an independent mpmath value
+            vals.append(float(I_mpmath(x, xp, D, q2, tt, 30)))
         rx = np.linalg.norm(x)/L; rxp = np.linalg.norm(xp)/L; rd = np.linalg.norm(xp - x)/L
         bound = q2*np.sqrt(tt/D)*((rx**3 + rxp**3)/12
                                   + rd*(rx + rxp + (2 - np.pi/2)*rd)/(3*SQPI))
-        okall &= abs(rem) <= bound*(1 + 1e-6) + 1e-14
         scale = q2*np.sqrt(tt/D)*eps**2
-        worst_ratio = max(worst_ratio, abs(rem)/scale); worst_bound = max(worst_bound, bound/scale)
+        for val in vals:
+            rem = val - (I0 + q2/(2*D)*(np.linalg.norm(x) + np.linalg.norm(xp)))
+            okall &= bool(np.isfinite(rem)) and abs(rem) <= bound*(1 + 1e-6) + 1e-14
+            worst_ratio = max(worst_ratio, abs(rem)/scale)
+        if len(vals) > 1:
+            print(f"   (eps={eps:.0e}, case {j//2}: scipy warned; mpmath(30) - scipy = {vals[1]-vals[0]:+.1e};"
+                  f" bound margin (bound - |rem|) = {bound - abs(vals[0] - (I0 + q2/(2*D)*(np.linalg.norm(x) + np.linalg.norm(xp)))):.2e})")
+        worst_bound = max(worst_bound, bound/scale)
     nf += (not okall)
     print(f" {eps:7.1e}   {worst_ratio:14.6f}                 {worst_bound:14.6f}              {okall}")
 print(f"B5 cases violating the bound: {nf} of 5")
@@ -192,8 +271,10 @@
     Iv = I_coulomb_quad(x, xp, D, q2, tt, epsabs=1e-17, epsrel=1e-14)
     slope = (Iv - I0)/(np.linalg.norm(x) + np.linalg.norm(xp))
     print(f" measured (I - I0)/(|x|+|x'|) at eps=1e-5, {lab:14s}: {slope:.8f};  q2/(2D) = {q2/(2*D):.8f}")
+report_warnings("B5")
 
 # ======================================================================= B6
+SECTION[0] = "B6"
 print("\n=== B6: large distances ===")
 D, q2, tt = 0.37, 1.9, 0.8
 L = np.sqrt(D*tt)
@@ -212,10 +293,73 @@
     print(f"  d/sqrt(Dtau)={dmin/L:6.2f}: I={Iv:+.12e} I_cl={Ic:+.12e} I-I_cl={Iv-Ic:+.2e} bound={bnd:.2e} {ok}")
 print(f"  violations: {nf} of 5")
 print(" (ii) segment through the nucleus, x' = -x: (B7) vs -(q2 tau/|x|)[ln(|x|/sqrt(D tau)) + gamma/2 + ln 2]")
+dl = []
 for kap in (3, 10, 30, 100, 1000):
     x = kap*L*np.array([0.0, 0.6, 0.8])
     Iv = I_coulomb_quad(x, -x, D, q2, tt, epsabs=1e-18, epsrel=1e-13)
     Ias = -(q2*tt/(kap*L))*(np.log(kap) + EG/2 + np.log(2))
     br = -Iv*(kap*L)/(q2*tt)          # = |x| J, should approach ln(kappa) + gamma/2 + ln 2
+    dlt = br - (np.log(kap) + EG/2 + np.log(2)); dl.append(dlt)
     print(f"  |x|/sqrt(Dtau)={kap:6d}:  I={Iv:+.10e}  asympt={Ias:+.10e}  "
-          f"|x|J - (ln kappa + gamma/2 + ln2) = {br - (np.log(kap) + EG/2 + np.log(2)):+.3e}")
+          f"|x|J - (ln kappa + gamma/2 + ln2) = {dlt:+.3e}")
+okii = all(np.isfinite(dl)) and all(abs(dl[i + 1]) < abs(dl[i]) for i in range(len(dl) - 1)) and abs(dl[-1]) < 1e-6
+print(f"  (ii) pass criterion (round 2): |difference| strictly decreasing in kappa and < 1e-6 at kappa = 1000: {okii}")
+
+print(" (iii) closed form (B16) in collinear cases (finding F1.2(1)); reference = adaptive quad of int_0^1 dt/|x+t(x'-x)|")
+nf6 = 0
+x0 = L*np.array([1.2, 0.4, -0.3])
+for lab, x, xp in (("same ray, |x'| < |x|", x0, 0.35*x0), ("same ray, |x'| > |x|", x0, 2.5*x0),
+                   ("generic", x0, L*np.array([-0.4, 1.1, 0.9])), ("x' = x/1e6 (near nucleus)", x0, 1e-6*x0)):
+    dlt_ = xp - x; dd = np.linalg.norm(dlt_)
+    direct = quad(lambda t: 1/np.linalg.norm(x + t*dlt_), 0, 1, epsabs=0, epsrel=1e-13, limit=200)[0]
+    Icl = I_classical(x, xp, D, q2, tt)/(-q2*tt)
+    num = dd*np.linalg.norm(xp) + dlt_ @ xp; den = dd*np.linalg.norm(x) + dlt_ @ x
+    rel = abs(Icl/direct - 1)
+    bad = (not np.isfinite(rel)) or rel > 1e-12
+    nf6 += bad
+    print(f"  {lab:26s}: (B16)/(-q2 tau) = {Icl:.15e}  direct = {direct:.15e}  rel = {rel:.1e};"
+          f"  round-1 intermediate num, den = {num:+.2e}, {den:+.2e}")
+print(f"  (iii) failures (tol 1e-12, NaN = failure): {nf6} of 4")
+report_warnings("B6")
+
+# ======================================================================= B7
+SECTION[0] = "B7"
+print("\n=== B7: one-argument cusp at fixed x' (evidence for Open question 7; no proof claimed) ===")
+D, q2, tt = 0.37, 1.9, 0.8
+L = np.sqrt(D*tt)
+xp7 = L*np.array([2.0, 0.5, -0.3])
+I0x = I_coulomb_quad([0, 0, 0], xp7, D, q2, tt, epsabs=1e-17, epsrel=1e-14)
+dirs7 = [np.array([1.0, 0.0, 0.0]), np.array([0.0, 0.6, 0.8]), np.array([0.48, -0.6, 0.64])]
+devs = []
+print(" eps      symmetrised slope (3 directions) / (q2/2D) - 1")
+for eps in (1e-2, 1e-3, 1e-4, 1e-5):
+    row = []
+    for u_ in dirs7:
+        x = eps*L*u_/np.linalg.norm(u_)
+        nw = len(WARNED)
+        Ip = I_coulomb_quad(x, xp7, D, q2, tt, epsabs=1e-17, epsrel=1e-14)
+        Im = I_coulomb_quad(-x, xp7, D, q2, tt, epsabs=1e-17, epsrel=1e-14)
+        if len(WARNED) > nw:      # round 2: if any call warned, use mpmath for all three values
+            Ip = float(I_mpmath(x, xp7, D, q2, tt, 30)); Im = float(I_mpmath(-x, xp7, D, q2, tt, 30))
+            I0u = float(I_mpmath([0, 0, 0], xp7, D, q2, tt, 30)); tag = "*"
+        else:
+            I0u = I0x; tag = ""
+        slope = (Ip + Im - 2*I0u)/(2*np.linalg.norm(x))
+        row.append((slope/(q2/(2*D)) - 1, tag))
+    devs.append(max(abs(v) for v, _ in row))
+    print(f" {eps:7.1e}   " + "  ".join(f"{v:+.3e}{t:1s}" for v, t in row))
+print(" (* = scipy warned for this direction; the three values were recomputed with mpmath at 30 digits)")
+ok7 = all(np.isfinite(devs)) and all(devs[i + 1] < devs[i] for i in range(len(devs) - 1)) and devs[-1] < 1e-3
+print(f"B7 criterion (max deviation strictly decreasing, < 1e-3 at eps = 1e-5): {ok7}")
+report_warnings("B7")
+
+# ======================================================================= warned calls
+print("\n=== Independent re-evaluation of every call of the code under test that raised a warning ===")
+print(f" total warned calls of I_coulomb_quad: {len(WARNED)}")
+for w in WARNED:
+    v30 = I_mpmath(w['x'], w['xp'], w['D'], w['q2'], w['tau'], 30)
+    v40 = I_mpmath(w['x'], w['xp'], w['D'], w['q2'], w['tau'], 40)
+    print(f"  [{w['sec']}] |x|/sqrt(Dtau)={np.linalg.norm(w['x'])/np.sqrt(w['D']*w['tau']):.1e}, "
+          f"|x'|/sqrt(Dtau)={np.linalg.norm(w['xp'])/np.sqrt(w['D']*w['tau']):.1e}: scipy = {w['val']:+.16e}, "
+          f"mpmath(30) - scipy = {float(v30) - w['val']:+.1e}, mpmath(40) - mpmath(30) = {float(v40 - v30):+.1e}  ({w['msg']})")
+
```

`out/diff_slice_kernel_r2.txt`:

```diff
--- ../code/slice_kernel.py	2026-11-13 04:44:33.183442222 -0500
+++ code/slice_kernel.py	2026-11-25 14:16:04.305492860 -0500
@@ -131,8 +131,11 @@
     Far-field path (Coulomb only, far_closed_form=True): if
         min(r,r')^2/(D tau) - V >= 36,  V = min(r r'/(D tau), vcut),
     then a(t)/b(t) >= 6 for all t and all v in [0, V] (because
-    a^2/b^2 = c^2/b^2 - v, c >= min(r,r'), b^2 <= D tau), so by (B17)
-    |I_V - I_cl| <= q^2 tau erfc(6)/min(r,r') ~ 1e-17 q^2 tau / min(r,r').
+    a^2/b^2 = c^2/b^2 - v, c >= min(r,r'), b^2 <= D tau), and
+    a^2 >= min(r,r')^2 - D tau V >= 36 D tau, so as in (B17)
+    |I_V - I_cl| <= q^2 tau erfc(6)/(6 sqrt(D tau)) ~ 3.6e-18 q^2 tau/sqrt(D tau).
+    (Round 2: docstring corrected; round 1 had min(r,r') in the denominator,
+    which is not a lower bound for a.  No change to executable code.)
     There I_V is replaced by the closed form (B16) with |x-x'| = s,
         s^2 = (r-r')^2 + 4 D tau v,  I_cl = -q^2 tau log1p(2 s/(r+r'-s))/s.
     """
```

`code/ast_compare.py`:

```python
"""
ast_compare.py -- round 2: confirms that slice_kernel.py (the code under test) differs
from its round-1 version only in docstrings.  Parses both files, removes every
docstring (first statement of module/class/function if it is a string literal),
and compares the abstract syntax trees.  Comments are not part of the AST.
python 3.13.18.  Run (from this directory):  python3 ast_compare.py
"""
import ast

def strip(path):
    t = ast.parse(open(path).read())
    for n in ast.walk(t):
        if isinstance(n, (ast.FunctionDef, ast.ClassDef, ast.Module)) and n.body \
                and isinstance(n.body[0], ast.Expr) and isinstance(getattr(n.body[0], 'value', None), ast.Constant) \
                and isinstance(n.body[0].value.value, str):
            n.body = n.body[1:] or [ast.Pass()]
    return ast.dump(t)

same = strip('/home/claude/p003/code/slice_kernel.py') == strip('/home/claude/p003/r2/code/slice_kernel.py')
print("slice_kernel.py: executable code identical to round 1 (docstrings stripped):", same)
for f in ("run_spectrum.py", "run_spectrum_small.py", "check_a.py", "check_c_controls.py", "hydrogen_exact.py"):
    print(f"{f}: identical to round 1 including docstrings:",
          open(f'/home/claude/p003/code/{f}').read() == open(f'/home/claude/p003/r2/code/{f}').read())
```

`out/ast_compare.out`:

```text
slice_kernel.py: executable code identical to round 1 (docstrings stripped): True
run_spectrum.py: identical to round 1 including docstrings: True
run_spectrum_small.py: identical to round 1 including docstrings: True
check_a.py: identical to round 1 including docstrings: True
check_c_controls.py: identical to round 1 including docstrings: True
hydrogen_exact.py: identical to round 1 including docstrings: True
```

### 4.4 Checks of the partial-wave reduction (c)

`check_c_kernel.py` [N], revised in round 2 for F1.3: NaN guards everywhere, a pass criterion for C3, and C2 reporting the combined criterion of C1 next to the plain one. The diff is given after the output.

- C1 (free kernel, $V = 0$). Compares the code's (C6) with the image form ($l = 0$), with the exact modified-spherical-Bessel form, and with a direct 4000-point $\mu$-quadrature of (C4).
  [R] The identity $\int_{-1}^1e^{z\mu}P_l(\mu)\,d\mu = 2i_l(z)$ behind the Bessel form is uncited (round 2: tagged [R] directly, audit F1.4(1); R13). It is cross-checked here against the direct $\mu$-sum, which agrees to $10^{-12}$ wherever there is no cancellation.
  Pass criterion: $|\Delta K_l| \le 10^{-8}|K_l|$ or $\le 10^{-12}K_0$.
  Would have caught: errors in the prefactor $(4\pi D\tau)^{-1/2}$, in the $v$-substitution, or in the Legendre argument $1 - 2D\tau v/rr'$.
  Would not catch: anything that involves $I_V$, or an error in scipy's `eval_legendre`, which only the direct side uses.
- C2 (Coulomb kernel). Compares (C6) with the direct definition (C4): explicit 3D vectors and $I_V$ at each of 1500 $\mu$-nodes, with no $v$-substitution and no use of (C7).
  Result: 0 of 24 failures under the combined criterion; 2 of 24 under the plain relative criterion. Those two are $l = 2$ entries at $r, r' \le 0.05$, of size $10^{-7}K_0$, differing by $7\times10^{-14}K_0$: cancellation. With $n_\varphi = 64$ the code under test is off by $4\times10^{-7}$ near the nucleus, which is why production uses $n_\varphi = 192$ and tests $128$.
  Would have caught: an error in (C7), in the $v$-substitution with nonzero $I_V$, or in the $\varphi$-quadrature of the radial-kernel code.
  Would not catch: an error in the Gauss–Legendre implementation of (B7). The reference side computes $I_V$ with the module's own `I_coulomb_gl`, so a defect common to `I_coulomb_gl` and `radial_kernels`' $\varphi$-quadrature would pass; B2 tests (B7) against the definition independently.
- C3. Reconstruction of $w$ from (C2) with 31 partial waves at four angles, now with a pass criterion ($10^{-10}$). Observed $\le 6\times10^{-13}$.
  Would have caught: a wrong $(2l+1)/4\pi$ or a wrong $w_l = K_l/rr'$.
  Would not catch: an error common to $K_l$ and $w$ through `I_coulomb_gl`, which both sides use for $I_V$; or an error in `eval_legendre` that is consistent in both directions of the projection.
- C4. The far-field closed-form branch against the $\varphi$-quadrature branch of `radial_kernels`, on 120 far pairs at two $\tau$: $\le 3.9\times10^{-16}$.
  Would have caught: an error in the far-field replacement of $I_V$ or in its switch criterion.
  Would not catch: errors in the code the two branches share (the $v$-quadrature, the prefactor, the Legendre projection); C1–C3 and the control cover those.

`code/check_c_kernel.py`:

```python
"""
check_c_kernel.py -- checks of the partial-wave reduction used in part (c).

REVISION NOTE (run 2): run 1 failed C1 (l=2 at r,r' ~ 0.01-0.02, rel 3e-5) and
C2 (r=0.02, r'=0.05, rel 4e-7).  Diagnosis in diag_c.py: C1 was cancellation in
the direct mu-sum used as reference (it is 100x worse than (C6) against the
exact Bessel form); C2 was under-resolution of the phi-quadrature of I_V in (C6)
at nphi=64 near the nucleus.  Changes: C1 now also compares to the exact form
2 pi r r' (4 pi D tau)^(-3/2) e^{-(r^2+r'^2)/4Dtau} 2 i_l(r r'/2Dtau), with the
pass criterion |K_l - exact| <= 1e-8 |exact| OR <= 1e-12 K_0 (absolute scale of
the matrix row); C2 now prints (C6) at nphi = 64 AND 256 (both reported).
The code under test (slice_kernel.py) was not changed.

REVISION NOTE (round 2, audit F1.3): every pass/fail comparison guarded with
np.isfinite (NaN counts as failure); C2 also reports the combined criterion of
C1 (|dK_l| <= 1e-8 |K_l| or <= 1e-12 K_0) next to the plain relative one; C3
given a pass criterion (rel < 1e-10 at all four angles); C4 NaN-guarded.

C1  Free kernel (V = 0): the v-route radial kernel (C6) vs
      l = 0: the elementary image form (4 pi D tau)^(-1/2)[e^{-(r-r')^2/4Dtau} - e^{-(r+r')^2/4Dtau}],
      l = 0,1,2: the direct definition K_l = 2 pi r r' int_{-1}^{1} dmu P_l(mu) rho0(|x-x'|)
             evaluated by 4000-point Gauss-Legendre in mu (no v substitution).
C2  Coulomb kernel, hydrogen: (C6) vs the direct definition
      K_l = 2 pi r r' int dmu P_l(mu) rho0 exp(-I_V(x,x')),
    with x = r z^, x' = r'(sin g, 0, cos g) built as 3D vectors and I_V from
    the 3D-vector form (B7) at every mu node (no a^2 = ((1-t)r+tr')^2 - b^2 v
    simplification, no v substitution).
C3  Reconstruction: sum_{l<=Lmax} (2l+1)/(4pi) w_l(r,r') P_l(mu) -> w(r,r',mu)
    (normalisation of the expansion (C2)), using w_l = K_l/(r r') from (C6).

Library versions: python 3.13.18, numpy 2.5.3, scipy 1.18.1
Run (from this directory):  python3 check_c_kernel.py
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import eval_legendre, spherical_in
from slice_kernel import radial_kernels, Coulomb, I_coulomb_gl


class Zero:
    def avg(self, a, b2):
        return np.zeros_like(a)


D = 0.5
print("=== C1: free kernel ===")
nf = 0
for tau in (0.5, 0.0625):
    pairs = np.array([(0.01, 0.02), (0.1, 0.3), (0.5, 0.7), (1.0, 1.4), (3.0, 3.2), (10.0, 10.5)])
    r1, r2 = pairs[:, 0], pairs[:, 1]
    K = radial_kernels(r1, r2, Zero(), D, tau, nphi=16, nv=48)
    img = (np.exp(-(r1 - r2)**2/(4*D*tau)) - np.exp(-(r1 + r2)**2/(4*D*tau)))/np.sqrt(4*np.pi*D*tau)
    xm, wm = leggauss(4000)
    for i, (a, b) in enumerate(pairs):
        rho0 = np.exp(-(a*a + b*b - 2*a*b*xm)/(4*D*tau))/(4*np.pi*D*tau)**1.5
        direct = [2*np.pi*a*b*np.sum(wm*eval_legendre(l, xm)*rho0) for l in (0, 1, 2)]
        z = a*b/(2*D*tau)
        bes = [2*np.pi*a*b*np.exp(-(a*a + b*b)/(4*D*tau))/(4*np.pi*D*tau)**1.5*2*spherical_in(l, z)
               for l in (0, 1, 2)] if z < 500 else [np.nan]*3
        rel_img = abs(K[0][i]/img[i] - 1)
        rel = [abs(K[l][i] - direct[l])/max(abs(direct[l]), 1e-300) for l in (0, 1, 2)]
        relb = [abs(K[l][i] - bes[l])/abs(bes[l]) for l in (0, 1, 2)]
        if z < 500:
            okb = all(abs(K[l][i] - bes[l]) <= max(1e-8*abs(bes[l]), 1e-12*bes[0]) for l in (0, 1, 2))
        else:   # Bessel form overflows; fall back to the direct mu-sum
            okb = max(rel) < 1e-8
        bad = (not np.isfinite(rel_img)) or rel_img > 1e-10 or not okb
        nf += bad
        print(f" tau={tau:6.4f} r={a:5.2f} r'={b:5.2f}  K0/image-1={rel_img:8.1e}  "
              f"rel vs direct-mu (l=0,1,2) = {rel[0]:8.1e} {rel[1]:8.1e} {rel[2]:8.1e}  "
              f"rel vs Bessel = {relb[0]:8.1e} {relb[1]:8.1e} {relb[2]:8.1e}  {'FAIL' if bad else 'ok'}")
print(f"C1 failures: {nf}")

print("\n=== C2: Coulomb kernel (hydrogen) : (C6) vs direct mu-quadrature of the definition ===")
nf = 0; nf64 = 0; nfc = 0
pot = Coulomb(1.0)
for tau in (0.5, 0.125):
    for (a, b) in ((0.02, 0.05), (0.2, 0.35), (0.8, 1.1), (2.5, 2.9)):
        K64 = radial_kernels(np.array([a]), np.array([b]), pot, D, tau, nphi=64, nv=64)
        K = radial_kernels(np.array([a]), np.array([b]), pot, D, tau, nphi=256, nv=64)
        nmu = 1500
        xm, wm = leggauss(nmu)
        # Map mu-nodes towards mu=1 where rho0 is concentrated: mu = 1 - 2 s^2 with s in [0,1]
        # (pure change of variables, Jacobian 4 s), keeps the check independent of v.
        s = 0.5*(xm + 1); ws = 0.5*wm
        mu = 1 - 2*s**2; wmu = 4*s*ws
        x = np.array([0.0, 0.0, a])
        vals = np.empty(nmu)
        for k in range(nmu):
            g = np.arccos(np.clip(mu[k], -1, 1))
            xp = b*np.array([np.sin(g), 0.0, np.cos(g)])
            Iv = I_coulomb_gl(x, xp, D, 1.0, tau, nphi=400)
            vals[k] = np.exp(-np.sum((x - xp)**2)/(4*D*tau))/(4*np.pi*D*tau)**1.5*np.exp(-Iv)
        for l in (0, 1, 2):
            direct = 2*np.pi*a*b*np.sum(wmu*eval_legendre(l, mu)*vals)
            rel = abs(K[l][0] - direct)/abs(direct)
            rel64 = abs(K64[l][0] - direct)/abs(direct)
            nf += (not np.isfinite(rel)) or rel > 1e-8
            nf64 += (not np.isfinite(rel64)) or rel64 > 1e-8
            okc = bool(np.isfinite(rel)) and abs(K[l][0] - direct) <= max(1e-8*abs(direct), 1e-12*abs(K[0][0]))
            nfc += not okc
            print(f" tau={tau:5.3f} r={a:4.2f} r'={b:4.2f} l={l}:  (C6,nphi=256)={K[l][0]:+.12e}  "
                  f"direct={direct:+.12e}  rel={rel:.1e}   [nphi=64: rel={rel64:.1e}]  "
                  f"|dK|/K_0={abs(K[l][0] - direct)/abs(K[0][0]):.1e}")
print(f"C2 failures, plain relative tol 1e-8: nphi=256: {nf} of 24;  nphi=64: {nf64} of 24")
print(f"C2 failures, combined criterion of C1 (nphi=256): {nfc} of 24")

print("\n=== C3: reconstruction of w from its partial waves ===")
tau = 0.5
a, b = 0.6, 0.9
Lmax = 30
nf3 = 0
K = radial_kernels(np.array([a]), np.array([b]), pot, D, tau, ls=tuple(range(Lmax + 1)), nphi=64, nv=64)
for g in (0.0, 0.7, 1.6, 3.0):
    mu = np.cos(g)
    x = np.array([0.0, 0.0, a]); xp = b*np.array([np.sin(g), 0.0, np.cos(g)])
    w = np.exp(-np.sum((x - xp)**2)/(4*D*tau))/(4*np.pi*D*tau)**1.5*np.exp(-I_coulomb_gl(x, xp, D, 1.0, tau, 200))
    rec = sum((2*l + 1)/(4*np.pi)*(K[l][0]/(a*b))*eval_legendre(l, mu) for l in range(Lmax + 1))
    rel3 = abs(rec/w - 1)
    nf3 += (not np.isfinite(rel3)) or rel3 > 1e-10
    print(f" gamma={g:3.1f}:  w = {w:.12e}   sum_l<= {Lmax} = {rec:.12e}   rel = {rel3:.1e}")
print(f"C3 failures (tol 1e-10, NaN = failure): {nf3} of 4")

print("\n=== C4: far-field closed-form path vs phi-quadrature path (Coulomb) ===")
worst = 0.0
for tau in (0.5, 0.0625):
    thr = np.sqrt(D*tau*(36 + 46))
    rr = np.linspace(thr*1.001, 30.0, 40)
    r1 = np.concatenate([rr, rr, rr]); r2 = np.concatenate([rr, rr + 0.3*np.sqrt(tau), rr + 1.5*np.sqrt(tau)])
    Kc = radial_kernels(r1, r2, pot, D, tau, nphi=256, nv=48, far_closed_form=True)
    Kq = radial_kernels(r1, r2, pot, D, tau, nphi=256, nv=48, far_closed_form=False)
    for l in (0, 1, 2):
        rr_ = np.abs(Kc[l] - Kq[l])/np.abs(Kq[l])
        rel = np.max(rr_) if np.all(np.isfinite(rr_)) else np.inf     # NaN/inf -> failure
        worst = max(worst, rel)
        print(f" tau={tau:6.4f} l={l}: max rel diff over {len(r1)} far pairs = {rel:.1e}")
print(f"C4 worst = {worst:.1e} (tol 1e-12); pass: {bool(worst < 1e-12)}")
```

Output (round-3 re-run; identical to round 2):

`out/check_c_kernel.out`:

```text
=== C1: free kernel ===
 tau=0.5000 r= 0.01 r'= 0.02  K0/image-1= 3.5e-14  rel vs direct-mu (l=0,1,2) =  3.6e-16  1.9e-13  2.9e-05  rel vs Bessel =  9.6e-16  1.1e-13  3.9e-07  ok
 tau=0.5000 r= 0.10 r'= 0.30  K0/image-1= 2.2e-16  rel vs direct-mu (l=0,1,2) =  4.5e-16  6.2e-13  1.3e-09  rel vs Bessel =  0.0e+00  9.0e-15  1.7e-11  ok
 tau=0.5000 r= 0.50 r'= 0.70  K0/image-1= 4.4e-16  rel vs direct-mu (l=0,1,2) =  4.9e-14  6.5e-13  1.1e-11  rel vs Bessel =  4.1e-16  8.4e-15  1.5e-13  ok
 tau=0.5000 r= 1.00 r'= 1.40  K0/image-1= 7.3e-15  rel vs direct-mu (l=0,1,2) =  5.7e-13  1.0e-12  2.6e-12  rel vs Bessel =  7.5e-15  1.4e-14  3.4e-14  ok
 tau=0.5000 r= 3.00 r'= 3.20  K0/image-1= 6.9e-14  rel vs direct-mu (l=0,1,2) =  5.7e-12  6.0e-12  6.7e-12  rel vs Bessel =  6.8e-14  7.3e-14  8.0e-14  ok
 tau=0.5000 r=10.00 r'=10.50  K0/image-1= 8.3e-14  rel vs direct-mu (l=0,1,2) =  6.6e-11  6.6e-11  6.7e-11  rel vs Bessel =  8.3e-14  8.3e-14  8.5e-14  ok
 tau=0.0625 r= 0.01 r'= 0.02  K0/image-1= 8.0e-15  rel vs direct-mu (l=0,1,2) =  0.0e+00  6.0e-13  4.6e-07  rel vs Bessel =  1.7e-16  1.6e-14  6.1e-09  ok
 tau=0.0625 r= 0.10 r'= 0.30  K0/image-1= 2.2e-16  rel vs direct-mu (l=0,1,2) =  2.3e-14  6.4e-13  2.2e-11  rel vs Bessel =  6.2e-16  8.5e-15  2.9e-13  ok
 tau=0.0625 r= 0.50 r'= 0.70  K0/image-1= 1.8e-14  rel vs direct-mu (l=0,1,2) =  1.4e-12  1.8e-12  2.8e-12  rel vs Bessel =  1.9e-14  2.4e-14  3.6e-14  ok
 tau=0.0625 r= 1.00 r'= 1.40  K0/image-1= 8.1e-14  rel vs direct-mu (l=0,1,2) =  6.7e-12  7.0e-12  7.7e-12  rel vs Bessel =  8.3e-14  8.6e-14  9.5e-14  ok
 tau=0.0625 r= 3.00 r'= 3.20  K0/image-1= 8.3e-14  rel vs direct-mu (l=0,1,2) =  4.8e-11  4.8e-11  4.9e-11  rel vs Bessel =  7.5e-14  7.6e-14  7.8e-14  ok
 tau=0.0625 r=10.00 r'=10.50  K0/image-1= 8.3e-14  rel vs direct-mu (l=0,1,2) =  5.2e-10  5.3e-10  5.3e-10  rel vs Bessel =      nan      nan      nan  ok
C1 failures: 0

=== C2: Coulomb kernel (hydrogen) : (C6) vs direct mu-quadrature of the definition ===
 tau=0.500 r=0.02 r'=0.05 l=0:  (C6,nphi=256)=+1.236851471972e-02  direct=+1.236851471972e-02  rel=5.4e-14   [nphi=64: rel=3.8e-07]  |dK|/K_0=5.4e-14
 tau=0.500 r=0.02 r'=0.05 l=1:  (C6,nphi=256)=+3.654339598464e-06  direct=+3.654339597592e-06  rel=2.4e-10   [nphi=64: rel=6.8e-07]  |dK|/K_0=7.1e-14
 tau=0.500 r=0.02 r'=0.05 l=2:  (C6,nphi=256)=+1.742414034927e-09  direct=+1.742414913606e-09  rel=5.0e-07   [nphi=64: rel=6.8e-08]  |dK|/K_0=7.1e-14
 tau=0.500 r=0.20 r'=0.35 l=0:  (C6,nphi=256)=+4.962905279714e-01  direct=+4.962905279715e-01  rel=2.9e-14   [nphi=64: rel=7.5e-12]  |dK|/K_0=2.9e-14
 tau=0.500 r=0.20 r'=0.35 l=1:  (C6,nphi=256)=+1.470596114820e-02  direct=+1.470596114816e-02  rel=2.2e-12   [nphi=64: rel=6.8e-12]  |dK|/K_0=6.6e-14
 tau=0.500 r=0.20 r'=0.35 l=2:  (C6,nphi=256)=+3.948840246503e-04  direct=+3.948840246827e-04  rel=8.2e-11   [nphi=64: rel=8.6e-11]  |dK|/K_0=6.5e-14
 tau=0.500 r=0.80 r'=1.10 l=0:  (C6,nphi=256)=+9.021828310835e-01  direct=+9.021828310834e-01  rel=4.4e-14   [nphi=64: rel=4.5e-14]  |dK|/K_0=4.4e-14
 tau=0.500 r=0.80 r'=1.10 l=1:  (C6,nphi=256)=+4.179563940557e-01  direct=+4.179563940557e-01  rel=7.5e-14   [nphi=64: rel=7.6e-14]  |dK|/K_0=3.5e-14
 tau=0.500 r=0.80 r'=1.10 l=2:  (C6,nphi=256)=+1.303049646209e-01  direct=+1.303049646209e-01  rel=3.1e-14   [nphi=64: rel=3.0e-14]  |dK|/K_0=4.5e-15
 tau=0.500 r=2.50 r'=2.90 l=0:  (C6,nphi=256)=+5.800674875243e-01  direct=+5.800674875243e-01  rel=4.7e-14   [nphi=64: rel=4.7e-14]  |dK|/K_0=4.7e-14
 tau=0.500 r=2.50 r'=2.90 l=1:  (C6,nphi=256)=+5.399693755653e-01  direct=+5.399693755652e-01  rel=4.5e-14   [nphi=64: rel=4.5e-14]  |dK|/K_0=4.2e-14
 tau=0.500 r=2.50 r'=2.90 l=2:  (C6,nphi=256)=+4.680896413227e-01  direct=+4.680896413227e-01  rel=4.2e-14   [nphi=64: rel=4.3e-14]  |dK|/K_0=3.4e-14
 tau=0.125 r=0.02 r'=0.05 l=0:  (C6,nphi=256)=+4.049854369169e-02  direct=+4.049854369169e-02  rel=2.2e-14   [nphi=64: rel=2.6e-08]  |dK|/K_0=2.2e-14
 tau=0.125 r=0.02 r'=0.05 l=1:  (C6,nphi=256)=+7.966265945465e-05  direct=+7.966265945180e-05  rel=3.6e-11   [nphi=64: rel=7.7e-09]  |dK|/K_0=7.0e-14
 tau=0.125 r=0.02 r'=0.05 l=2:  (C6,nphi=256)=+1.208547938137e-07  direct=+1.208547966781e-07  rel=2.4e-08   [nphi=64: rel=1.8e-08]  |dK|/K_0=7.1e-14
 tau=0.125 r=0.20 r'=0.35 l=0:  (C6,nphi=256)=+1.119767441404e+00  direct=+1.119767441404e+00  rel=1.6e-14   [nphi=64: rel=9.7e-15]  |dK|/K_0=1.6e-14
 tau=0.125 r=0.20 r'=0.35 l=1:  (C6,nphi=256)=+1.837104267455e-01  direct=+1.837104267454e-01  rel=3.1e-13   [nphi=64: rel=3.1e-13]  |dK|/K_0=5.1e-14
 tau=0.125 r=0.20 r'=0.35 l=2:  (C6,nphi=256)=+1.949124674742e-02  direct=+1.949124674747e-02  rel=2.4e-12   [nphi=64: rel=2.4e-12]  |dK|/K_0=4.2e-14
 tau=0.125 r=0.80 r'=1.10 l=0:  (C6,nphi=256)=+9.020628476827e-01  direct=+9.020628476827e-01  rel=5.8e-14   [nphi=64: rel=5.8e-14]  |dK|/K_0=5.8e-14
 tau=0.125 r=0.80 r'=1.10 l=1:  (C6,nphi=256)=+7.734352641749e-01  direct=+7.734352641749e-01  rel=5.7e-14   [nphi=64: rel=5.7e-14]  |dK|/K_0=4.8e-14
 tau=0.125 r=0.80 r'=1.10 l=2:  (C6,nphi=256)=+5.712280534190e-01  direct=+5.712280534190e-01  rel=5.2e-14   [nphi=64: rel=5.2e-14]  |dK|/K_0=3.3e-14
 tau=0.125 r=2.50 r'=2.90 l=0:  (C6,nphi=256)=+6.233158437262e-01  direct=+6.233158437262e-01  rel=2.9e-14   [nphi=64: rel=2.9e-14]  |dK|/K_0=2.9e-14
 tau=0.125 r=2.50 r'=2.90 l=1:  (C6,nphi=256)=+6.125675568969e-01  direct=+6.125675568969e-01  rel=2.9e-14   [nphi=64: rel=2.9e-14]  |dK|/K_0=2.8e-14
 tau=0.125 r=2.50 r'=2.90 l=2:  (C6,nphi=256)=+5.916270055474e-01  direct=+5.916270055474e-01  rel=2.8e-14   [nphi=64: rel=2.8e-14]  |dK|/K_0=2.6e-14
C2 failures, plain relative tol 1e-8: nphi=256: 2 of 24;  nphi=64: 5 of 24
C2 failures, combined criterion of C1 (nphi=256): 0 of 24

=== C3: reconstruction of w from its partial waves ===
 gamma=0.0:  w = 3.189130854684e-01   sum_l<= 30 = 3.189130854682e-01   rel = 6.2e-13
 gamma=0.7:  w = 2.532683780172e-01   sum_l<= 30 = 2.532683780172e-01   rel = 1.9e-14
 gamma=1.6:  w = 1.188338445153e-01   sum_l<= 30 = 1.188338445153e-01   rel = 1.7e-14
 gamma=3.0:  w = 5.102585712656e-02   sum_l<= 30 = 5.102585712657e-02   rel = 2.3e-13
C3 failures (tol 1e-10, NaN = failure): 0 of 4

=== C4: far-field closed-form path vs phi-quadrature path (Coulomb) ===
 tau=0.5000 l=0: max rel diff over 120 far pairs = 3.0e-16
 tau=0.5000 l=1: max rel diff over 120 far pairs = 3.9e-16
 tau=0.5000 l=2: max rel diff over 120 far pairs = 2.9e-16
 tau=0.0625 l=0: max rel diff over 120 far pairs = 1.4e-16
 tau=0.0625 l=1: max rel diff over 120 far pairs = 2.9e-16
 tau=0.0625 l=2: max rel diff over 120 far pairs = 2.9e-16
C4 worst = 3.9e-16 (tol 1e-12); pass: True
```

Code changes since round 1 (made in round 2; diff regenerated in round 3):

`out/diff_check_c_kernel_r2.txt`:

```diff
--- ../code/check_c_kernel.py	2026-11-13 04:43:59.608944924 -0500
+++ code/check_c_kernel.py	2026-11-25 14:19:10.293663998 -0500
@@ -11,6 +11,11 @@
 the matrix row); C2 now prints (C6) at nphi = 64 AND 256 (both reported).
 The code under test (slice_kernel.py) was not changed.
 
+REVISION NOTE (round 2, audit F1.3): every pass/fail comparison guarded with
+np.isfinite (NaN counts as failure); C2 also reports the combined criterion of
+C1 (|dK_l| <= 1e-8 |K_l| or <= 1e-12 K_0) next to the plain relative one; C3
+given a pass criterion (rel < 1e-10 at all four angles); C4 NaN-guarded.
+
 C1  Free kernel (V = 0): the v-route radial kernel (C6) vs
       l = 0: the elementary image form (4 pi D tau)^(-1/2)[e^{-(r-r')^2/4Dtau} - e^{-(r+r')^2/4Dtau}],
       l = 0,1,2: the direct definition K_l = 2 pi r r' int_{-1}^{1} dmu P_l(mu) rho0(|x-x'|)
@@ -59,7 +64,7 @@
             okb = all(abs(K[l][i] - bes[l]) <= max(1e-8*abs(bes[l]), 1e-12*bes[0]) for l in (0, 1, 2))
         else:   # Bessel form overflows; fall back to the direct mu-sum
             okb = max(rel) < 1e-8
-        bad = rel_img > 1e-10 or not okb
+        bad = (not np.isfinite(rel_img)) or rel_img > 1e-10 or not okb
         nf += bad
         print(f" tau={tau:6.4f} r={a:5.2f} r'={b:5.2f}  K0/image-1={rel_img:8.1e}  "
               f"rel vs direct-mu (l=0,1,2) = {rel[0]:8.1e} {rel[1]:8.1e} {rel[2]:8.1e}  "
@@ -67,7 +72,7 @@
 print(f"C1 failures: {nf}")
 
 print("\n=== C2: Coulomb kernel (hydrogen) : (C6) vs direct mu-quadrature of the definition ===")
-nf = 0; nf64 = 0
+nf = 0; nf64 = 0; nfc = 0
 pot = Coulomb(1.0)
 for tau in (0.5, 0.125):
     for (a, b) in ((0.02, 0.05), (0.2, 0.35), (0.8, 1.1), (2.5, 2.9)):
@@ -90,23 +95,31 @@
             direct = 2*np.pi*a*b*np.sum(wmu*eval_legendre(l, mu)*vals)
             rel = abs(K[l][0] - direct)/abs(direct)
             rel64 = abs(K64[l][0] - direct)/abs(direct)
-            nf += rel > 1e-8
-            nf64 += rel64 > 1e-8
+            nf += (not np.isfinite(rel)) or rel > 1e-8
+            nf64 += (not np.isfinite(rel64)) or rel64 > 1e-8
+            okc = bool(np.isfinite(rel)) and abs(K[l][0] - direct) <= max(1e-8*abs(direct), 1e-12*abs(K[0][0]))
+            nfc += not okc
             print(f" tau={tau:5.3f} r={a:4.2f} r'={b:4.2f} l={l}:  (C6,nphi=256)={K[l][0]:+.12e}  "
-                  f"direct={direct:+.12e}  rel={rel:.1e}   [nphi=64: rel={rel64:.1e}]")
-print(f"C2 failures (tol 1e-8): nphi=256: {nf} of 24;  nphi=64: {nf64} of 24")
+                  f"direct={direct:+.12e}  rel={rel:.1e}   [nphi=64: rel={rel64:.1e}]  "
+                  f"|dK|/K_0={abs(K[l][0] - direct)/abs(K[0][0]):.1e}")
+print(f"C2 failures, plain relative tol 1e-8: nphi=256: {nf} of 24;  nphi=64: {nf64} of 24")
+print(f"C2 failures, combined criterion of C1 (nphi=256): {nfc} of 24")
 
 print("\n=== C3: reconstruction of w from its partial waves ===")
 tau = 0.5
 a, b = 0.6, 0.9
 Lmax = 30
+nf3 = 0
 K = radial_kernels(np.array([a]), np.array([b]), pot, D, tau, ls=tuple(range(Lmax + 1)), nphi=64, nv=64)
 for g in (0.0, 0.7, 1.6, 3.0):
     mu = np.cos(g)
     x = np.array([0.0, 0.0, a]); xp = b*np.array([np.sin(g), 0.0, np.cos(g)])
     w = np.exp(-np.sum((x - xp)**2)/(4*D*tau))/(4*np.pi*D*tau)**1.5*np.exp(-I_coulomb_gl(x, xp, D, 1.0, tau, 200))
     rec = sum((2*l + 1)/(4*np.pi)*(K[l][0]/(a*b))*eval_legendre(l, mu) for l in range(Lmax + 1))
-    print(f" gamma={g:3.1f}:  w = {w:.12e}   sum_l<= {Lmax} = {rec:.12e}   rel = {abs(rec/w-1):.1e}")
+    rel3 = abs(rec/w - 1)
+    nf3 += (not np.isfinite(rel3)) or rel3 > 1e-10
+    print(f" gamma={g:3.1f}:  w = {w:.12e}   sum_l<= {Lmax} = {rec:.12e}   rel = {rel3:.1e}")
+print(f"C3 failures (tol 1e-10, NaN = failure): {nf3} of 4")
 
 print("\n=== C4: far-field closed-form path vs phi-quadrature path (Coulomb) ===")
 worst = 0.0
@@ -117,7 +130,8 @@
     Kc = radial_kernels(r1, r2, pot, D, tau, nphi=256, nv=48, far_closed_form=True)
     Kq = radial_kernels(r1, r2, pot, D, tau, nphi=256, nv=48, far_closed_form=False)
     for l in (0, 1, 2):
-        rel = np.max(np.abs(Kc[l] - Kq[l])/np.abs(Kq[l]))
+        rr_ = np.abs(Kc[l] - Kq[l])/np.abs(Kq[l])
+        rel = np.max(rr_) if np.all(np.isfinite(rr_)) else np.inf     # NaN/inf -> failure
         worst = max(worst, rel)
         print(f" tau={tau:6.4f} l={l}: max rel diff over {len(r1)} far pairs = {rel:.1e}")
-print(f"C4 worst = {worst:.1e} (tol 1e-12)")
+print(f"C4 worst = {worst:.1e} (tol 1e-12); pass: {bool(worst < 1e-12)}")
```

### 4.5 Exact hydrogen functions

`hydrogen_exact.py` [N] verifies symbolically that the six radial functions satisfy the radial equation with $E_n = -1/2n^2$ and are normalised. A 1 % wrong energy fails the same test. It also gives $|\psi_{ns}(0)|^2 = 1/\pi n^3$, $R_{n0}'(0)/R_{n0}(0) = -1 = -q^2/2D$ (printed as `R'(0)/R(0)`; the cusp relation of §3.2.4), and $\langle r^{-4}\rangle_{21,31,32}$.
- [A] `positive=True` for $r$: $r$ is a radial coordinate.
- It would not catch a wrong sign convention in $H$, but the given $E_n$ fixes $H = -\tfrac12\nabla^2 - 1/r$.

`code/hydrogen_exact.py`:

```python
"""
hydrogen_exact.py -- exact hydrogen radial functions used in part (c)
(Rayleigh quotients in run_spectrum.py, and the comparison quantities
|psi_ns(0)|^2 and <r^-4>_nl used in the analysis).  Instead of citing a
table, each R_nl below is VERIFIED here symbolically to satisfy
    -(1/2)(R'' + 2R'/r) + l(l+1) R/(2 r^2) - R/r = E_n R,  E_n = -1/(2 n^2),
and to be normalised, int_0^inf R^2 r^2 dr = 1.  Also verifies the Kato cusp
relation R'(0) = -R(0) for s states (D=1/2, q=1: -q^2/(2D) = -1).

Library versions: python 3.13.18, sympy 1.14.0
Run (from this directory):  python3 hydrogen_exact.py
"""
import sympy as sp

r = sp.symbols('r', positive=True)    # [A] r > 0 (radial coordinate); stated in the text
R = {
    (1, 0): 2*sp.exp(-r),
    (2, 0): sp.sqrt(2)/2*(1 - r/2)*sp.exp(-r/2),
    (2, 1): r*sp.exp(-r/2)/(2*sp.sqrt(6)),
    (3, 0): 2/(3*sp.sqrt(3))*(1 - 2*r/3 + 2*r**2/27)*sp.exp(-r/3),
    (3, 1): 8/(27*sp.sqrt(6))*r*(1 - r/6)*sp.exp(-r/3),
    (3, 2): 4/(81*sp.sqrt(30))*r**2*sp.exp(-r/3),
}
for (n, l), Rf in R.items():
    E = sp.Rational(-1, 2*n*n)
    res = sp.simplify(-sp.Rational(1, 2)*(sp.diff(Rf, r, 2) + 2*sp.diff(Rf, r)/r)
                      + l*(l + 1)*Rf/(2*r**2) - Rf/r - E*Rf)
    norm = sp.simplify(sp.integrate(Rf**2*r**2, (r, 0, sp.oo)))
    # a wrong energy must fail the same test (shows it can fail)
    res_wrong = sp.simplify(-sp.Rational(1, 2)*(sp.diff(Rf, r, 2) + 2*sp.diff(Rf, r)/r)
                            + l*(l + 1)*Rf/(2*r**2) - Rf/r - 1.01*E*Rf)
    line = f"n={n} l={l}: ODE residual = {res}, norm = {norm}, wrong-E residual zero? {res_wrong == 0}"
    if l == 0:
        psi0sq = sp.simplify(Rf.subs(r, 0)**2/(4*sp.pi))
        cusp = sp.simplify(sp.diff(Rf, r).subs(r, 0)/Rf.subs(r, 0))
        line += f", |psi(0)|^2 = {psi0sq}, R'(0)/R(0) = {cusp}"
    else:
        rm4 = sp.nsimplify(sp.simplify(sp.integrate(Rf**2*r**2/r**4, (r, 0, sp.oo))))
        line += f", <r^-4> = {rm4} = {float(rm4):.10e}"
    print(line)
```

Output (round-3 re-run; identical to rounds 1 and 2):

`out/hydrogen_exact.out`:

```text
n=1 l=0: ODE residual = 0, norm = 1, wrong-E residual zero? False, |psi(0)|^2 = 1/pi, R'(0)/R(0) = -1
n=2 l=0: ODE residual = 0, norm = 1, wrong-E residual zero? False, |psi(0)|^2 = 1/(8*pi), R'(0)/R(0) = -1
n=2 l=1: ODE residual = 0, norm = 1, wrong-E residual zero? False, <r^-4> = 1/24 = 4.1666666667e-02
n=3 l=0: ODE residual = 0, norm = 1, wrong-E residual zero? False, |psi(0)|^2 = 1/(27*pi), R'(0)/R(0) = -1
n=3 l=1: ODE residual = 0, norm = 1, wrong-E residual zero? False, <r^-4> = 10/729 = 1.3717421125e-02
n=3 l=2: ODE residual = 0, norm = 1, wrong-E residual zero? False, <r^-4> = 2/3645 = 5.4869684499e-04
```

### 4.6 Control for (c): the same code with a potential of known spectrum

`check_c_controls.py` [N] runs `build_matrices` unchanged with $V = \tfrac12|\mathbf y|^2$ ($D = \tfrac12$), at $\tau = 1/2, 1/8, 1/32$. Each $\tau$ is run with three grid/box settings. The top three eigenvalues of $\mathcal K_0, \mathcal K_1, \mathcal K_2$ are compared with (C14). Tolerance $10^{-10}$; observed $\le 6\times10^{-14}$ in all 27 cases. A deliberately mislabelled comparison ($l = 1$ numerics against the $l = 0$ exact value) differs by $12\%$.
- It would have caught: an error in the normalisation of $K_l$; an error in the $v$-substitution or in (C7) (for a nonzero smooth $I_V$); an error in the $\varphi$-quadrature of $I_V$; an error in the Nyström weights; a wrong eigenvalue ordering; a wrong $l$ assignment.
- It would not catch: errors in the Coulomb average $\langle V\rangle$ (covered by B1–B2); resolution of the Coulomb cusp near $r = 0$ (covered by C2 and the F128/G10/G12 variants); the far-field branch, which is not used for this potential (covered by C4); box effects of long-range tails, since the oscillator is confined (covered by B60/B70).
- As a by-product, the oscillator's own approximation error is of order $\tau^2$. $E_0(\tau) - 3/2 = 9.4\times10^{-4}$ at $\tau = 1/8$ and $6.0\times10^{-5}$ at $\tau = 1/32$, close to the smooth-potential estimate $(1/24)\langle r^2\rangle\tau^2$, i.e. $9.8\times10^{-4}$ and $6.1\times10^{-5}$. This is not a pass/fail item.

`code/check_c_controls.py`:

```python
"""
check_c_controls.py -- control for part (c): the SAME pipeline
(slice_kernel.build_matrices: phi-quadrature of the Gaussian-averaged
potential, v-substitution, Legendre projection, composite-GL Nystrom, eigh)
run with the harmonic potential V = (k/2)|y|^2, D = 1/2, k = 1, for which the
spectrum of T_tau is known in closed form (eqs. (C12)-(C14) of the answer):

  w(x,x') = Nn exp(-alpha(|x|^2+|x'|^2) + beta x.x'),
  alpha = 1/(4 D tau) + k tau/6,  beta = 1/(2 D tau) - k tau/6,
  Nn = (4 pi D tau)^(-3/2) exp(-k D tau^2/2),
  gamma = sqrt(4 alpha^2 - beta^2),  lambda0 = sqrt(pi/(alpha + gamma/2)),
  theta = beta/(2 alpha + gamma),
  eigenvalues in partial wave l:  Nn lambda0^3 theta^(l + 2 n_r),  n_r = 0, 1, 2, ...

The exact side uses none of the code under test.  Also printed: the exact HO
levels (N + 3/2) and -ln(lambda)/tau, to show the O(tau^2) size of the
approximation itself for a smooth potential (not a pass/fail item).

Library versions: python 3.13.18, numpy 2.5.3, scipy 1.18.1
Run (from this directory):  python3 check_c_controls.py
"""
import numpy as np
from scipy.linalg import eigh
from slice_kernel import build_matrices, Harmonic

D = 0.5; k = 1.0
print("=== HO control: numerical top eigenvalues of K_l vs exact Gaussian-kernel spectrum ===")
nfail = 0
for tau in (0.5, 0.125, 0.03125):
    alpha = 1/(4*D*tau) + k*tau/6
    beta = 1/(2*D*tau) - k*tau/6
    Nn = (4*np.pi*D*tau)**-1.5*np.exp(-k*D*tau**2/2)
    gam = np.sqrt(4*alpha**2 - beta**2)
    lam0 = np.sqrt(np.pi/(alpha + gam/2))
    theta = beta/(2*alpha + gam)
    for (m, R) in ((14, 12.0), (10, 12.0), (14, 9.0)):
        P = min(0.5, 1.4*np.sqrt(tau)); P = R/np.ceil(R/P)
        r, w, mats, npairs = build_matrices(R, P, m, Harmonic(k), D, tau, nphi=192, nv=64)
        N = len(r)
        for l in (0, 1, 2):
            ev = eigh(mats[l], eigvals_only=True, subset_by_index=[N - 3, N - 1])[::-1]
            ex = np.array([Nn*lam0**3*theta**(l + 2*nr) for nr in range(3)])
            rel = np.abs(ev/ex - 1)
            bad = (not np.all(np.isfinite(ev))) or np.max(rel) > 1e-10
            nfail += bad
            Enum = -np.log(ev)/tau
            print(f" tau={tau:7.5f} m={m} R={R:4.1f} l={l}: rel err = {rel[0]:.1e} {rel[1]:.1e} {rel[2]:.1e}"
                  f"   -ln(lam)/tau = {Enum[0]:.10f} {Enum[1]:.10f} {Enum[2]:.10f}"
                  f"   exact HO (N+3/2) = {[l + 2*nr + 1.5 for nr in range(3)]}  {'FAIL' if bad else 'ok'}")
print(f"HO control failures (tol 1e-10 relative): {nfail} of 27")

# negative control: deliberately mislabel l (compare l=1 numerics to the l=0 exact
# values); a pipeline that confused partial waves would pass this and fail above.
tau = 0.125
alpha = 1/(4*D*tau) + k*tau/6; beta = 1/(2*D*tau) - k*tau/6
Nn = (4*np.pi*D*tau)**-1.5*np.exp(-k*D*tau**2/2)
gam = np.sqrt(4*alpha**2 - beta**2); lam0 = np.sqrt(np.pi/(alpha + gam/2)); theta = beta/(2*alpha + gam)
r, w, mats, _ = build_matrices(12.0, 0.495, 14, Harmonic(k), D, tau, nphi=192, nv=64)
ev1 = eigh(mats[1], eigvals_only=True, subset_by_index=[len(r) - 1, len(r) - 1])[0]
print(f"negative control: l=1 top eigenvalue vs l=0 exact top: rel diff = {abs(ev1/(Nn*lam0**3) - 1):.3e}")
```

Output (round-3 re-run; identical to rounds 1 and 2):

`out/check_c_controls.out`:

```text
=== HO control: numerical top eigenvalues of K_l vs exact Gaussian-kernel spectrum ===
 tau=0.50000 m=14 R=12.0 l=0: rel err = 2.2e-15 2.0e-15 2.7e-15   -ln(lam)/tau = 1.5133985106 3.5348349824 5.5562714542   exact HO (N+3/2) = [1.5, 3.5, 5.5]  ok
 tau=0.50000 m=14 R=12.0 l=1: rel err = 8.9e-16 1.1e-15 3.1e-15   -ln(lam)/tau = 2.5241167465 4.5455532183 6.5669896901   exact HO (N+3/2) = [2.5, 4.5, 6.5]  ok
 tau=0.50000 m=14 R=12.0 l=2: rel err = 3.1e-15 2.2e-15 1.7e-15   -ln(lam)/tau = 3.5348349824 5.5562714542 7.5777079260   exact HO (N+3/2) = [3.5, 5.5, 7.5]  ok
 tau=0.50000 m=10 R=12.0 l=0: rel err = 2.0e-15 2.0e-15 2.2e-15   -ln(lam)/tau = 1.5133985106 3.5348349824 5.5562714542   exact HO (N+3/2) = [1.5, 3.5, 5.5]  ok
 tau=0.50000 m=10 R=12.0 l=1: rel err = 8.9e-16 8.9e-16 2.7e-15   -ln(lam)/tau = 2.5241167465 4.5455532183 6.5669896901   exact HO (N+3/2) = [2.5, 4.5, 6.5]  ok
 tau=0.50000 m=10 R=12.0 l=2: rel err = 3.4e-15 2.7e-15 2.1e-15   -ln(lam)/tau = 3.5348349824 5.5562714542 7.5777079260   exact HO (N+3/2) = [3.5, 5.5, 7.5]  ok
 tau=0.50000 m=14 R= 9.0 l=0: rel err = 2.2e-15 1.6e-15 3.6e-15   -ln(lam)/tau = 1.5133985106 3.5348349824 5.5562714542   exact HO (N+3/2) = [1.5, 3.5, 5.5]  ok
 tau=0.50000 m=14 R= 9.0 l=1: rel err = 8.9e-16 1.1e-15 3.3e-15   -ln(lam)/tau = 2.5241167465 4.5455532183 6.5669896901   exact HO (N+3/2) = [2.5, 4.5, 6.5]  ok
 tau=0.50000 m=14 R= 9.0 l=2: rel err = 3.1e-15 2.2e-15 1.2e-15   -ln(lam)/tau = 3.5348349824 5.5562714542 7.5777079260   exact HO (N+3/2) = [3.5, 5.5, 7.5]  ok
 tau=0.12500 m=14 R=12.0 l=0: rel err = 1.0e-14 1.6e-14 1.7e-14   -ln(lam)/tau = 1.5009375213 3.5022418975 5.5035462737   exact HO (N+3/2) = [1.5, 3.5, 5.5]  ok
 tau=0.12500 m=14 R=12.0 l=1: rel err = 1.7e-14 1.8e-14 1.9e-14   -ln(lam)/tau = 2.5015897094 4.5028940856 6.5041984618   exact HO (N+3/2) = [2.5, 4.5, 6.5]  ok
 tau=0.12500 m=14 R=12.0 l=2: rel err = 2.1e-14 2.0e-14 2.1e-14   -ln(lam)/tau = 3.5022418975 5.5035462737 7.5048506499   exact HO (N+3/2) = [3.5, 5.5, 7.5]  ok
 tau=0.12500 m=10 R=12.0 l=0: rel err = 1.1e-14 1.6e-14 1.8e-14   -ln(lam)/tau = 1.5009375213 3.5022418975 5.5035462737   exact HO (N+3/2) = [1.5, 3.5, 5.5]  ok
 tau=0.12500 m=10 R=12.0 l=1: rel err = 1.7e-14 1.8e-14 1.9e-14   -ln(lam)/tau = 2.5015897094 4.5028940856 6.5041984618   exact HO (N+3/2) = [2.5, 4.5, 6.5]  ok
 tau=0.12500 m=10 R=12.0 l=2: rel err = 2.2e-14 2.1e-14 2.1e-14   -ln(lam)/tau = 3.5022418975 5.5035462737 7.5048506499   exact HO (N+3/2) = [3.5, 5.5, 7.5]  ok
 tau=0.12500 m=14 R= 9.0 l=0: rel err = 1.0e-14 1.6e-14 1.7e-14   -ln(lam)/tau = 1.5009375213 3.5022418975 5.5035462737   exact HO (N+3/2) = [1.5, 3.5, 5.5]  ok
 tau=0.12500 m=14 R= 9.0 l=1: rel err = 1.7e-14 1.8e-14 1.9e-14   -ln(lam)/tau = 2.5015897094 4.5028940856 6.5041984618   exact HO (N+3/2) = [2.5, 4.5, 6.5]  ok
 tau=0.12500 m=14 R= 9.0 l=2: rel err = 2.2e-14 2.0e-14 2.1e-14   -ln(lam)/tau = 3.5022418975 5.5035462737 7.5048506499   exact HO (N+3/2) = [3.5, 5.5, 7.5]  ok
 tau=0.03125 m=14 R=12.0 l=0: rel err = 2.6e-14 3.6e-14 4.5e-14   -ln(lam)/tau = 1.5000604060 3.5001417952 5.5002231843   exact HO (N+3/2) = [1.5, 3.5, 5.5]  ok
 tau=0.03125 m=14 R=12.0 l=1: rel err = 3.3e-14 4.2e-14 5.1e-14   -ln(lam)/tau = 2.5001011006 4.5001824897 6.5002638789   exact HO (N+3/2) = [2.5, 4.5, 6.5]  ok
 tau=0.03125 m=14 R=12.0 l=2: rel err = 3.9e-14 4.8e-14 5.7e-14   -ln(lam)/tau = 3.5001417952 5.5002231843 7.5003045735   exact HO (N+3/2) = [3.5, 5.5, 7.5]  ok
 tau=0.03125 m=10 R=12.0 l=0: rel err = 2.7e-14 3.6e-14 4.5e-14   -ln(lam)/tau = 1.5000604060 3.5001417952 5.5002231843   exact HO (N+3/2) = [1.5, 3.5, 5.5]  ok
 tau=0.03125 m=10 R=12.0 l=1: rel err = 3.4e-14 4.3e-14 5.1e-14   -ln(lam)/tau = 2.5001011006 4.5001824897 6.5002638789   exact HO (N+3/2) = [2.5, 4.5, 6.5]  ok
 tau=0.03125 m=10 R=12.0 l=2: rel err = 3.9e-14 4.8e-14 5.8e-14   -ln(lam)/tau = 3.5001417952 5.5002231843 7.5003045735   exact HO (N+3/2) = [3.5, 5.5, 7.5]  ok
 tau=0.03125 m=14 R= 9.0 l=0: rel err = 2.6e-14 3.5e-14 4.5e-14   -ln(lam)/tau = 1.5000604060 3.5001417952 5.5002231843   exact HO (N+3/2) = [1.5, 3.5, 5.5]  ok
 tau=0.03125 m=14 R= 9.0 l=1: rel err = 3.4e-14 4.2e-14 5.1e-14   -ln(lam)/tau = 2.5001011006 4.5001824897 6.5002638789   exact HO (N+3/2) = [2.5, 4.5, 6.5]  ok
 tau=0.03125 m=14 R= 9.0 l=2: rel err = 3.9e-14 4.8e-14 5.7e-14   -ln(lam)/tau = 3.5001417952 5.5002231843 7.5003045735   exact HO (N+3/2) = [3.5, 5.5, 7.5]  ok
HO control failures (tol 1e-10 relative): 0 of 27
negative control: l=1 top eigenvalue vs l=0 exact top: rel diff = 1.176e-01
```

### 4.7 Production runs for (c)

`run_spectrum.py` (main study: 7 configurations × 9 values of $\tau$) and `run_spectrum_small.py` (extension: 5 configurations × 6 values of $\tau$, plus two overlap runs) were re-run unchanged in round 3. `compare_runs.py` [N] compares the records in `../out` with the round-1 data behind the frozen Tables 1–7. In this run `../out` is the round-3 directory; the label "round-2" in the script's printed lines dates from when it was written, and the frozen script was not edited. Result: 95 records, 916 eigenvalues, all bitwise identical, together with identical node counts, grid sizes and Rayleigh quotients. `compare_r3.py` (§4.10) also compares every record with round 2.
- Would have caught: any change in the computation since round 1, nondeterminism, or a corrupted data file.
- Would not catch: anything about correctness. It shows reproducibility only; correctness rests on §§4.3–4.6 and the convergence study (Table 5).

`code/run_spectrum.py`:

```python
"""
run_spectrum.py -- part (c): eigenvalues of the radial operators K_l (l = 0, 1, 2)
of T_tau for hydrogen (D = 1/2, q = 1, atomic units), by symmetric Nystrom
discretisation on composite Gauss-Legendre panels over [0, R].

For each tau and each configuration it writes one JSON line with the top
eigenvalues of each K_l, the node counts of the corresponding eigenvectors
and Rayleigh quotients of the exact hydrogen states 1s, 2p, 3d.

Configurations (one parameter changed at a time from REF):
  REF : R=80, m=14 nodes/panel, nphi=192, nv=64
  G10 : m=10          G12 : m=12
  B60 : R=60          B70 : R=70
  F128: nphi=128      V48 : nv=48
Panel length P(tau) = min(0.5, 1.4 sqrt(tau)) (rounded so that R/P is an integer).

Library versions: python 3.13.18, numpy 2.5.3, scipy 1.18.1
Run (from this directory):  python3 run_spectrum.py [config ...]
"""
import sys, json, time
import numpy as np
from scipy.linalg import eigh
from slice_kernel import build_matrices, Coulomb

D = 0.5
TAUS = [0.5*2**(-k/2) for k in range(9)]          # 0.5 ... 0.03125
CONFIGS = {
    "REF":  dict(R=80, m=14, nphi=192, nv=64),
    "G10":  dict(R=80, m=10, nphi=192, nv=64),
    "G12":  dict(R=80, m=12, nphi=192, nv=64),
    "B60":  dict(R=60, m=14, nphi=192, nv=64),
    "B70":  dict(R=70, m=14, nphi=192, nv=64),
    "F128": dict(R=80, m=14, nphi=128, nv=64),
    "V48":  dict(R=80, m=14, nphi=192, nv=48),
}
NTOP = {0: 5, 1: 4, 2: 3}


def panel_length(tau, R):
    P = min(0.5, 1.4*np.sqrt(tau))
    return R/np.ceil(R/P)


def exact_u(l, r):
    # unnormalised exact hydrogen radial functions u = r R for 1s, 2p, 3d
    return {0: r*np.exp(-r), 1: r**2*np.exp(-r/2), 2: r**3*np.exp(-r/3)}[l]


def count_nodes(u):
    big = np.abs(u) > 1e-6*np.max(np.abs(u))
    s = np.sign(u[big])
    return int(np.sum(s[1:] != s[:-1]))


def run(tau, name):
    c = CONFIGS[name]
    P = panel_length(tau, c["R"])
    t0 = time.time()
    r, w, mats, npairs = build_matrices(c["R"], P, c["m"], Coulomb(1.0), D, tau,
                                        nphi=c["nphi"], nv=c["nv"])
    tb = time.time() - t0
    N = len(r)
    res = dict(tau=tau, config=name, R=c["R"], panel=P, m=c["m"], nphi=c["nphi"],
               nv=c["nv"], N=N, npairs=int(npairs), eig={}, nodes={}, rayleigh={})
    sw = np.sqrt(w)
    for l in (0, 1, 2):
        k = NTOP[l]
        ev, vec = eigh(mats[l], subset_by_index=[N - k, N - 1])
        ev = ev[::-1]; vec = vec[:, ::-1]
        res["eig"][l] = [float(e) for e in ev]
        res["nodes"][l] = [count_nodes(vec[:, j]/sw) for j in range(k)]
        ut = sw*exact_u(l, r)
        res["rayleigh"][l] = float(ut @ mats[l] @ ut/(ut @ ut))
    res["t_build"] = tb
    res["t_total"] = time.time() - t0
    return res


if __name__ == "__main__":
    names = sys.argv[1:] or list(CONFIGS)
    with open("../out/spectrum.jsonl", "a") as fh:
        for name in names:
            for tau in TAUS:
                res = run(tau, name)
                fh.write(json.dumps(res) + "\n"); fh.flush()
                E = {l: [-np.log(x)/tau for x in res["eig"][l]] for l in (0, 1, 2)}
                print(f"{name:5s} tau={tau:.6f} N={res['N']:5d} pairs={res['npairs']:7d} "
                      f"t={res['t_total']:6.1f}s  E0={E[0][:3]} E1={E[1][:2]} E2={E[2][:1]} "
                      f"nodes={res['nodes']}", flush=True)
```

`out/run_spectrum.log`:

```text
REF   tau=0.500000 N= 2240 pairs= 381483 t=  14.9s  E0=[np.float64(-0.4787462657917463), np.float64(-0.12248977960387931), np.float64(-0.05481776200252922)] E1=[np.float64(-0.12477205272903075), np.float64(-0.05548378435509192)] E2=[np.float64(-0.05555019686451126)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
REF   tau=0.353553 N= 2240 pairs= 323023 t=  10.4s  E0=[np.float64(-0.48502819527098756), np.float64(-0.1232208407102761), np.float64(-0.05503228288737045)] E1=[np.float64(-0.12487609423923979), np.float64(-0.055516335726702774)] E2=[np.float64(-0.055552832891669846)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
REF   tau=0.250000 N= 2240 pairs= 273305 t=   8.6s  E0=[np.float64(-0.4896498210053808), np.float64(-0.12376262175352055), np.float64(-0.05519137536166253)] E1=[np.float64(-0.12493333070488251), np.float64(-0.055534348077299595)] E2=[np.float64(-0.055554177496129946)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
REF   tau=0.176777 N= 2240 pairs= 231560 t=   7.1s  E0=[np.float64(-0.4929658879921351), np.float64(-0.12415423158778585), np.float64(-0.055306456584145645)] E1=[np.float64(-0.12496444699097237), np.float64(-0.05554419512361295)] E2=[np.float64(-0.055554860114851404)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
REF   tau=0.125000 N= 2268 pairs= 200726 t=   6.3s  E0=[np.float64(-0.49529226203048865), np.float64(-0.12443093817807241), np.float64(-0.05538783614243814)] E1=[np.float64(-0.12498118955215627), np.float64(-0.05554952070770053)] E2=[np.float64(-0.05555520539641978)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
REF   tau=0.088388 N= 2702 pairs= 240284 t=   8.2s  E0=[np.float64(-0.49689200926830246), np.float64(-0.12462250152147136), np.float64(-0.05544422100144037)] E1=[np.float64(-0.12499011704918903), np.float64(-0.05555237355778349)] E2=[np.float64(-0.05555537955492184)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
REF   tau=0.062500 N= 3206 pairs= 285414 t=  11.6s  E0=[np.float64(-0.49797286478654307), np.float64(-0.12475272769363405), np.float64(-0.055482582700647806)] E1=[np.float64(-0.12499483961698314), np.float64(-0.05555388887989221)] E2=[np.float64(-0.05555546720966721)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
REF   tau=0.044194 N= 3808 pairs= 338704 t=  17.2s  E0=[np.float64(-0.49869193272048284), np.float64(-0.12483984151095275), np.float64(-0.055508264119560405)] E1=[np.float64(-0.12499732028314288), np.float64(-0.05555468771431817)] E2=[np.float64(-0.0555555112536296)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
REF   tau=0.031250 N= 4536 pairs= 405494 t=  26.4s  E0=[np.float64(-0.4991638864000714), np.float64(-0.1248972945275995), np.float64(-0.05552521341264847)] E1=[np.float64(-0.12499861522508246), np.float64(-0.055555106027483946)] E2=[np.float64(-0.05555553335649651)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
G10   tau=0.500000 N= 1600 pairs= 194898 t=   6.4s  E0=[np.float64(-0.47874626579177565), np.float64(-0.12248977960388223), np.float64(-0.054817762002530086)] E1=[np.float64(-0.12477205272903033), np.float64(-0.05548378435509192)] E2=[np.float64(-0.0555501968645104)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
G10   tau=0.353553 N= 1600 pairs= 164926 t=   4.8s  E0=[np.float64(-0.4850281952709749), np.float64(-0.12322084071027371), np.float64(-0.05503228288736922)] E1=[np.float64(-0.1248760942392392), np.float64(-0.055516335726702774)] E2=[np.float64(-0.055552832891669846)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
G10   tau=0.250000 N= 1600 pairs= 139541 t=   4.0s  E0=[np.float64(-0.4896498210053745), np.float64(-0.12376262175352055), np.float64(-0.05519137536166077)] E1=[np.float64(-0.12493333070488251), np.float64(-0.055534348077299595)] E2=[np.float64(-0.0555541774961282)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
G10   tau=0.176777 N= 1600 pairs= 118287 t=   3.3s  E0=[np.float64(-0.4929658879921386), np.float64(-0.12415423158778585), np.float64(-0.05530645658414316)] E1=[np.float64(-0.12496444699096991), np.float64(-0.05554419512361047)] E2=[np.float64(-0.055554860114850155)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
G10   tau=0.125000 N= 1620 pairs= 102281 t=   2.8s  E0=[np.float64(-0.49529226203047527), np.float64(-0.12443093817806891), np.float64(-0.055387836142434616)] E1=[np.float64(-0.12498118955215627), np.float64(-0.05554952070770053)] E2=[np.float64(-0.05555520539641626)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
G10   tau=0.088388 N= 1930 pairs= 122993 t=   3.7s  E0=[np.float64(-0.4968920092682928), np.float64(-0.1246225015214664), np.float64(-0.055444221001435375)] E1=[np.float64(-0.12499011704918406), np.float64(-0.05555237355777848)] E2=[np.float64(-0.05555537955491683)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
G10   tau=0.062500 N= 2290 pairs= 145429 t=   5.1s  E0=[np.float64(-0.4979728647865396), np.float64(-0.124752727693627), np.float64(-0.05548258270064073)] E1=[np.float64(-0.12499483961697609), np.float64(-0.05555388887989221)] E2=[np.float64(-0.055555467209660134)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
G10   tau=0.044194 N= 2720 pairs= 173121 t=   7.4s  E0=[np.float64(-0.4986919327204681), np.float64(-0.12483984151093774), np.float64(-0.055508264119560405)] E1=[np.float64(-0.12499732028313289), np.float64(-0.05555468771431317)] E2=[np.float64(-0.05555551125361957)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
G10   tau=0.031250 N= 3240 pairs= 206609 t=  11.0s  E0=[np.float64(-0.49916388640005743), np.float64(-0.12489729452758534), np.float64(-0.05552521341263428)] E1=[np.float64(-0.1249986152250683), np.float64(-0.055555106027469756)] E2=[np.float64(-0.05555553335648232)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
G12   tau=0.500000 N= 1920 pairs= 280651 t=   9.4s  E0=[np.float64(-0.47874626579178475), np.float64(-0.12248977960388349), np.float64(-0.054817762002530086)] E1=[np.float64(-0.12477205272902991), np.float64(-0.05548378435509192)] E2=[np.float64(-0.0555501968645104)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
G12   tau=0.353553 N= 1920 pairs= 237625 t=   7.0s  E0=[np.float64(-0.4850281952709622), np.float64(-0.1232208407102713), np.float64(-0.055032282887367986)] E1=[np.float64(-0.1248760942392392), np.float64(-0.055516335726702774)] E2=[np.float64(-0.05555283289166924)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
G12   tau=0.250000 N= 1920 pairs= 201128 t=   5.6s  E0=[np.float64(-0.48964982100537924), np.float64(-0.12376262175352055), np.float64(-0.055191375361661646)] E1=[np.float64(-0.12493333070488251), np.float64(-0.055534348077299595)] E2=[np.float64(-0.0555541774961282)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
G12   tau=0.176777 N= 1920 pairs= 170008 t=   4.7s  E0=[np.float64(-0.4929658879921386), np.float64(-0.12415423158778462), np.float64(-0.05530645658414441)] E1=[np.float64(-0.12496444699096991), np.float64(-0.05554419512361047)] E2=[np.float64(-0.055554860114850155)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
G12   tau=0.125000 N= 1944 pairs= 147533 t=   4.0s  E0=[np.float64(-0.4952922620304786), np.float64(-0.12443093817807241), np.float64(-0.055387836142434616)] E1=[np.float64(-0.12498118955215627), np.float64(-0.05554952070770053)] E2=[np.float64(-0.05555520539641626)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
G12   tau=0.088388 N= 2316 pairs= 176518 t=   5.4s  E0=[np.float64(-0.4968920092682976), np.float64(-0.1246225015214664), np.float64(-0.055444221001435375)] E1=[np.float64(-0.12499011704918653), np.float64(-0.05555237355777848)] E2=[np.float64(-0.05555537955491433)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
G12   tau=0.062500 N= 2748 pairs= 209776 t=   7.9s  E0=[np.float64(-0.4979728647865362), np.float64(-0.12475272769363405), np.float64(-0.05548258270064073)] E1=[np.float64(-0.12499483961698314), np.float64(-0.05555388887989221)] E2=[np.float64(-0.055555467209660134)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
G12   tau=0.044194 N= 3264 pairs= 249723 t=  11.6s  E0=[np.float64(-0.4986919327204779), np.float64(-0.12483984151093774), np.float64(-0.055508264119560405)] E1=[np.float64(-0.12499732028313289), np.float64(-0.05555468771431817)] E2=[np.float64(-0.05555551125362458)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
G12   tau=0.031250 N= 3888 pairs= 298031 t=  17.1s  E0=[np.float64(-0.49916388640005743), np.float64(-0.12489729452758534), np.float64(-0.05552521341263428)] E1=[np.float64(-0.1249986152250683), np.float64(-0.055555106027469756)] E2=[np.float64(-0.05555553335648232)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
B60   tau=0.500000 N= 1680 pairs= 282203 t=  10.6s  E0=[np.float64(-0.4787462657917463), np.float64(-0.12248977960387931), np.float64(-0.05481776196734085)] E1=[np.float64(-0.12477205272903075), np.float64(-0.055483784340153754)] E2=[np.float64(-0.05555019686090296)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
B60   tau=0.353553 N= 1680 pairs= 239503 t=   8.2s  E0=[np.float64(-0.48502819527098756), np.float64(-0.1232208407102761), np.float64(-0.05503228285395472)] E1=[np.float64(-0.12487609423923979), np.float64(-0.05551633571141664)] E2=[np.float64(-0.05555283288793119)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
B60   tau=0.250000 N= 1680 pairs= 203025 t=   5.6s  E0=[np.float64(-0.48964982100538), np.float64(-0.12376262175352142), np.float64(-0.05519137532937989)] E1=[np.float64(-0.12493333070488251), np.float64(-0.05553434806165369)] E2=[np.float64(-0.055554177492274114)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
B60   tau=0.176777 N= 1680 pairs= 172280 t=   4.6s  E0=[np.float64(-0.4929658879921339), np.float64(-0.12415423158778585), np.float64(-0.055306456552539345)] E1=[np.float64(-0.12496444699097237), np.float64(-0.05554419510762015)] E2=[np.float64(-0.05555486011089612)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
B60   tau=0.125000 N= 1708 pairs= 150860 t=   4.4s  E0=[np.float64(-0.4952922620304853), np.float64(-0.12443093817807241), np.float64(-0.05538783611119239)] E1=[np.float64(-0.12498118955215627), np.float64(-0.05554952069139351)] E2=[np.float64(-0.05555520539237655)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
B60   tau=0.088388 N= 2030 pairs= 179794 t=   5.3s  E0=[np.float64(-0.4968920092683048), np.float64(-0.12462250152147136), np.float64(-0.05544422097034203)] E1=[np.float64(-0.12499011704918903), np.float64(-0.05555237354118952)] E2=[np.float64(-0.05555537955080209)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
B60   tau=0.062500 N= 2408 pairs= 213366 t=   6.8s  E0=[np.float64(-0.4979728647865465), np.float64(-0.12475272769363757), np.float64(-0.05548258266955942)] E1=[np.float64(-0.12499483961698314), np.float64(-0.05555388886305407)] E2=[np.float64(-0.05555546720548246)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
B60   tau=0.044194 N= 2856 pairs= 253024 t=   9.2s  E0=[np.float64(-0.4986919327204779), np.float64(-0.12483984151094774), np.float64(-0.05550826408840089)] E1=[np.float64(-0.12499732028314288), np.float64(-0.055554687697267444)] E2=[np.float64(-0.05555551124938947)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
B60   tau=0.031250 N= 3402 pairs= 303110 t=  13.2s  E0=[np.float64(-0.4991638864000714), np.float64(-0.1248972945275995), np.float64(-0.05552521338135367)] E1=[np.float64(-0.12499861522508246), np.float64(-0.055555106010247705)] E2=[np.float64(-0.05555553335221228)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
B70   tau=0.500000 N= 1960 pairs= 331843 t=  11.8s  E0=[np.float64(-0.4787462657917463), np.float64(-0.12248977960387931), np.float64(-0.05481776200240219)] E1=[np.float64(-0.12477205272903075), np.float64(-0.05548378435504182)] E2=[np.float64(-0.05555019686449917)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
B70   tau=0.353553 N= 1960 pairs= 281263 t=   8.5s  E0=[np.float64(-0.48502819527098756), np.float64(-0.1232208407102761), np.float64(-0.055032282887250955)] E1=[np.float64(-0.1248760942392404), np.float64(-0.05551633572665105)] E2=[np.float64(-0.05555283289165815)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
B70   tau=0.250000 N= 1960 pairs= 238165 t=   6.6s  E0=[np.float64(-0.4896498210053808), np.float64(-0.12376262175352055), np.float64(-0.055191375361548646)] E1=[np.float64(-0.12493333070488251), np.float64(-0.05553434807724792)] E2=[np.float64(-0.055554177496115936)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
B70   tau=0.176777 N= 1960 pairs= 201920 t=   5.6s  E0=[np.float64(-0.4929658879921351), np.float64(-0.12415423158778707), np.float64(-0.05530645658403494)] E1=[np.float64(-0.12496444699097116), np.float64(-0.055544195123559466)] E2=[np.float64(-0.05555486011483773)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
B70   tau=0.125000 N= 1988 pairs= 175718 t=   5.0s  E0=[np.float64(-0.4952922620304853), np.float64(-0.12443093817807241), np.float64(-0.05538783614232877)] E1=[np.float64(-0.12498118955215977), np.float64(-0.055549520707647605)] E2=[np.float64(-0.055555205396405676)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
B70   tau=0.088388 N= 2366 pairs= 210226 t=   6.6s  E0=[np.float64(-0.49689200926830246), np.float64(-0.12462250152147136), np.float64(-0.05544422100133038)] E1=[np.float64(-0.12499011704918903), np.float64(-0.05555237355772849)] E2=[np.float64(-0.05555537955490683)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
B70   tau=0.062500 N= 2800 pairs= 247984 t=   8.8s  E0=[np.float64(-0.49797286478654307), np.float64(-0.12475272769363405), np.float64(-0.05548258270054159)] E1=[np.float64(-0.12499483961697962), np.float64(-0.05555388887983556)] E2=[np.float64(-0.05555546720965305)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
B70   tau=0.044194 N= 3332 pairs= 295864 t=  12.3s  E0=[np.float64(-0.4986919327204779), np.float64(-0.12483984151094774), np.float64(-0.05550826411945516)] E1=[np.float64(-0.12499732028314288), np.float64(-0.05555468771426806)] E2=[np.float64(-0.055555511253614555)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
B70   tau=0.031250 N= 3962 pairs= 352564 t=  18.9s  E0=[np.float64(-0.4991638864000714), np.float64(-0.1248972945275995), np.float64(-0.055525213412534975)] E1=[np.float64(-0.12499861522508246), np.float64(-0.0555551060274272)] E2=[np.float64(-0.05555553335648232)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
F128  tau=0.500000 N= 2240 pairs= 381483 t=   9.1s  E0=[np.float64(-0.478746265791402), np.float64(-0.12248977960383378), np.float64(-0.05481776200251626)] E1=[np.float64(-0.12477205272903158), np.float64(-0.05548378435509278)] E2=[np.float64(-0.05555019686451126)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
F128  tau=0.353553 N= 2240 pairs= 323023 t=   8.1s  E0=[np.float64(-0.48502819527058544), np.float64(-0.1232208407102232), np.float64(-0.055032282887354435)] E1=[np.float64(-0.12487609423924101), np.float64(-0.05551633572670339)] E2=[np.float64(-0.055552832891669846)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
F128  tau=0.250000 N= 2240 pairs= 273305 t=   6.3s  E0=[np.float64(-0.48964982100553245), np.float64(-0.12376262175354122), np.float64(-0.05519137536166778)] E1=[np.float64(-0.12493333070488251), np.float64(-0.055534348077299595)] E2=[np.float64(-0.055554177496129946)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
F128  tau=0.176777 N= 2240 pairs= 231560 t=   5.3s  E0=[np.float64(-0.4929658879923619), np.float64(-0.12415423158781533), np.float64(-0.05530645658415436)] E1=[np.float64(-0.12496444699097237), np.float64(-0.05554419512361295)] E2=[np.float64(-0.055554860114851404)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
F128  tau=0.125000 N= 2268 pairs= 200726 t=   5.2s  E0=[np.float64(-0.4952922620303918), np.float64(-0.12443093817806192), np.float64(-0.055387836142434616)] E1=[np.float64(-0.12498118955215627), np.float64(-0.05554952070770053)] E2=[np.float64(-0.05555520539641978)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
F128  tau=0.088388 N= 2702 pairs= 240284 t=   7.0s  E0=[np.float64(-0.49689200926823984), np.float64(-0.12462250152146143), np.float64(-0.055444221001435375)] E1=[np.float64(-0.12499011704918903), np.float64(-0.05555237355778349)] E2=[np.float64(-0.055555379554919335)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
F128  tau=0.062500 N= 3206 pairs= 285414 t=   9.9s  E0=[np.float64(-0.4979728647865017), np.float64(-0.12475272769363052), np.float64(-0.055482582700647806)] E1=[np.float64(-0.12499483961698314), np.float64(-0.05555388887989221)] E2=[np.float64(-0.05555546720966721)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
F128  tau=0.044194 N= 3808 pairs= 338704 t=  16.3s  E0=[np.float64(-0.4986919327204485), np.float64(-0.12483984151094774), np.float64(-0.055508264119560405)] E1=[np.float64(-0.12499732028314288), np.float64(-0.05555468771431817)] E2=[np.float64(-0.05555551125362458)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
F128  tau=0.031250 N= 4536 pairs= 405494 t=  25.2s  E0=[np.float64(-0.49916388640004344), np.float64(-0.1248972945275995), np.float64(-0.05552521341264847)] E1=[np.float64(-0.12499861522508246), np.float64(-0.055555106027483946)] E2=[np.float64(-0.05555553335649651)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
V48   tau=0.500000 N= 2240 pairs= 381483 t=  10.4s  E0=[np.float64(-0.4787462657917949), np.float64(-0.1224897796040773), np.float64(-0.05481776200273662)] E1=[np.float64(-0.12477205272922601), np.float64(-0.05548378435529839)] E2=[np.float64(-0.055550196864725496)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
V48   tau=0.353553 N= 2240 pairs= 323023 t=   7.8s  E0=[np.float64(-0.48502819527107965), np.float64(-0.12322084071055871), np.float64(-0.05503228288766364)] E1=[np.float64(-0.12487609423952704), np.float64(-0.055516335726997136)] E2=[np.float64(-0.05555283289197222)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
V48   tau=0.250000 N= 2240 pairs= 273305 t=   6.6s  E0=[np.float64(-0.48964982100555055), np.float64(-0.12376262175392355), np.float64(-0.055191375362079506)] E1=[np.float64(-0.12493333070529745), np.float64(-0.05553434807772004)] E2=[np.float64(-0.05555417749655565)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
V48   tau=0.176777 N= 2240 pairs= 231560 t=   5.9s  E0=[np.float64(-0.49296588799243557), np.float64(-0.124154231588356), np.float64(-0.05530645658473399)] E1=[np.float64(-0.12496444699156457), np.float64(-0.055544195124207496)] E2=[np.float64(-0.05555486011545091)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
V48   tau=0.125000 N= 2268 pairs= 200726 t=   5.3s  E0=[np.float64(-0.4952922620309929), np.float64(-0.12443093817888391), np.float64(-0.055387836143270794)] E1=[np.float64(-0.1249811895529992), np.float64(-0.05554952070854552)] E2=[np.float64(-0.055555205397266536)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
V48   tau=0.088388 N= 2702 pairs= 240284 t=   7.1s  E0=[np.float64(-0.49689200926912463), np.float64(-0.12462250152262425), np.float64(-0.055444221002620316)] E1=[np.float64(-0.12499011705038657), np.float64(-0.05555237355897341)] E2=[np.float64(-0.05555537955611926)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
V48   tau=0.062500 N= 3206 pairs= 285414 t=  10.7s  E0=[np.float64(-0.4979728647878379), np.float64(-0.12475272769528381), np.float64(-0.055482582702318886)] E1=[np.float64(-0.12499483961867518), np.float64(-0.05555388888158452)] E2=[np.float64(-0.055555467211359524)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
V48   tau=0.044194 N= 3808 pairs= 338704 t=  16.7s  E0=[np.float64(-0.49869193272246354), np.float64(-0.12483984151328617), np.float64(-0.055508264121936095)] E1=[np.float64(-0.12499732028553126), np.float64(-0.0555546877167089)] E2=[np.float64(-0.055555511256015294)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
V48   tau=0.031250 N= 4536 pairs= 405494 t=  25.3s  E0=[np.float64(-0.4991638864030375), np.float64(-0.12489729453092603), np.float64(-0.055525213415996415)] E1=[np.float64(-0.12499861522846561), np.float64(-0.05555510603086026)] E2=[np.float64(-0.05555553335987282)] nodes={0: [0, 1, 2, 3, 4], 1: [0, 1, 2, 3], 2: [0, 1, 2]}
```

`code/run_spectrum_small.py`:

```python
"""
run_spectrum_small.py -- extension of part (c) to smaller tau for 1s, 2s, 2p only
(l = 0, 1), where the main study (tau >= 1/32) did not settle the order.
Box R = 40 suffices for 1s, 2s, 2p (main study: R=60 vs 80 changes them by
< 4e-15) but NOT for n = 3 states, which are therefore not reported from here.
Configurations (one change at a time from XREF):
  XREF: R=40, m=10, nphi=192, nv=64     XG12: m=12     XB30: R=30
  XF128: nphi=128                        XV48: nv=48
Overlap: XREF is also run at tau = 1/16 and 1/32 to compare with the main REF.
Writes ../out/spectrum_small.jsonl.  Same record format as run_spectrum.py.
Library versions: python 3.13.18, numpy 2.5.3, scipy 1.18.1
Run (from this directory):  python3 run_spectrum_small.py
"""
import json, time
import numpy as np
from scipy.linalg import eigh
from slice_kernel import build_matrices, Coulomb
from run_spectrum import panel_length, exact_u, count_nodes

D = 0.5
TAUS = [0.03125*2**(-k/2) for k in range(1, 7)]      # 0.0221 ... 0.00390625
CONF = {"XREF": dict(R=40, m=10, nphi=192, nv=64), "XG12": dict(R=40, m=12, nphi=192, nv=64),
        "XB30": dict(R=30, m=10, nphi=192, nv=64), "XF128": dict(R=40, m=10, nphi=128, nv=64),
        "XV48": dict(R=40, m=10, nphi=192, nv=48)}
NTOP = {0: 3, 1: 2}

def run(tau, name):
    c = CONF[name]; P = panel_length(tau, c["R"]); t0 = time.time()
    r, w, mats, npairs = build_matrices(c["R"], P, c["m"], Coulomb(1.0), D, tau, ls=(0, 1),
                                        nphi=c["nphi"], nv=c["nv"])
    N = len(r); sw = np.sqrt(w)
    res = dict(tau=tau, config=name, R=c["R"], panel=P, m=c["m"], nphi=c["nphi"], nv=c["nv"],
               N=N, npairs=int(npairs), eig={}, nodes={}, rayleigh={})
    for l in (0, 1):
        k = NTOP[l]
        ev, vec = eigh(mats[l], subset_by_index=[N - k, N - 1]); ev = ev[::-1]; vec = vec[:, ::-1]
        res["eig"][l] = [float(e) for e in ev]
        res["nodes"][l] = [count_nodes(vec[:, j]/sw) for j in range(k)]
        ut = sw*exact_u(l, r); res["rayleigh"][l] = float(ut @ mats[l] @ ut/(ut @ ut))
    res["t_total"] = time.time() - t0
    return res

if __name__ == "__main__":
    jobs = [(t, n) for n in CONF for t in TAUS] + [(1/16, "XREF"), (1/32, "XREF")]
    with open("../out/spectrum_small.jsonl", "a") as fh:
        for tau, name in jobs:
            res = run(tau, name); fh.write(json.dumps(res) + "\n"); fh.flush()
            E = {l: [-np.log(x)/tau for x in res["eig"][l]] for l in (0, 1)}
            print(f"{name:5s} tau={tau:.7f} N={res['N']:5d} t={res['t_total']:6.1f}s E0={E[0]} E1={E[1]} nodes={res['nodes']}", flush=True)
```

`out/run_spectrum_small.log`:

```text
XREF  tau=0.0220971 N= 1930 t=   3.0s E0=[np.float64(-0.4994700088128915), np.float64(-0.12493471634044608), np.float64(-0.05553498845647317)] E1=[np.float64(-0.12499928747988022), np.float64(-0.05555457130829803)] nodes={0: [0, 1, 2], 1: [0, 1]}
XREF  tau=0.0156250 N= 2290 t=   4.0s E0=[np.float64(-0.49966652571335557), np.float64(-0.12495882573750183), np.float64(-0.05554210317996343)] E1=[np.float64(-0.12499963477299515), np.float64(-0.055554678905814565)] nodes={0: [0, 1, 2], 1: [0, 1]}
XREF  tau=0.0110485 N= 2720 t=   5.6s E0=[np.float64(-0.4997915428685753), np.float64(-0.12497421009471806), np.float64(-0.05554664357119239)] E1=[np.float64(-0.12499981341540074), np.float64(-0.055554732650304486)] nodes={0: [0, 1, 2], 1: [0, 1]}
XREF  tau=0.0078125 N= 3240 t=   7.9s E0=[np.float64(-0.49987044419641424), np.float64(-0.12498394455362133), np.float64(-0.05554951617282263)] E1=[np.float64(-0.12499990495760072), np.float64(-0.05555475878233184)] nodes={0: [0, 1, 2], 1: [0, 1]}
XREF  tau=0.0055243 N= 3850 t=  11.9s E0=[np.float64(-0.499919893375393), np.float64(-0.12499005856507434), np.float64(-0.055551319711324675)] E1=[np.float64(-0.12499995171004624), np.float64(-0.05555477091287803)] nodes={0: [0, 1, 2], 1: [0, 1]}
XREF  tau=0.0039062 N= 4580 t=  18.5s E0=[np.float64(-0.49995069360066646), np.float64(-0.12499387368496878), np.float64(-0.055552444311100645)] E1=[np.float64(-0.12499997551704821), np.float64(-0.05555477605061537)] nodes={0: [0, 1, 2], 1: [0, 1]}
XG12  tau=0.0220971 N= 2316 t=   4.3s E0=[np.float64(-0.4994700088129014), np.float64(-0.12493471634044608), np.float64(-0.05553498845647317)] E1=[np.float64(-0.12499928747988022), np.float64(-0.055554571308287996)] nodes={0: [0, 1, 2], 1: [0, 1]}
XG12  tau=0.0156250 N= 2748 t=   5.7s E0=[np.float64(-0.49966652571336967), np.float64(-0.12495882573751602), np.float64(-0.05554210317996343)] E1=[np.float64(-0.12499963477300934), np.float64(-0.055554678905814565)] nodes={0: [0, 1, 2], 1: [0, 1]}
XG12  tau=0.0110485 N= 3264 t=   8.3s E0=[np.float64(-0.4997915428685753), np.float64(-0.12497421009471806), np.float64(-0.05554664357123257)] E1=[np.float64(-0.12499981341542081), np.float64(-0.055554732650304486)] nodes={0: [0, 1, 2], 1: [0, 1]}
XG12  tau=0.0078125 N= 3888 t=  12.7s E0=[np.float64(-0.49987044419647086), np.float64(-0.12498394455362133), np.float64(-0.05554951617282263)] E1=[np.float64(-0.12499990495760072), np.float64(-0.05555475878233184)] nodes={0: [0, 1, 2], 1: [0, 1]}
XG12  tau=0.0055243 N= 4620 t=  19.1s E0=[np.float64(-0.499919893375393), np.float64(-0.12499005856511448), np.float64(-0.055551319711364865)] E1=[np.float64(-0.12499995171004624), np.float64(-0.05555477091283785)] nodes={0: [0, 1, 2], 1: [0, 1]}
XG12  tau=0.0039062 N= 5496 t=  30.8s E0=[np.float64(-0.4999506936007232), np.float64(-0.1249938736850256), np.float64(-0.055552444311100645)] E1=[np.float64(-0.12499997551704821), np.float64(-0.05555477605061537)] nodes={0: [0, 1, 2], 1: [0, 1]}
XB30  tau=0.0220971 N= 1450 t=   2.0s E0=[np.float64(-0.4994700088128915), np.float64(-0.12493471303337235), np.float64(-0.05540868995101972)] E1=[np.float64(-0.12499928621805169), np.float64(-0.055474132603153294)] nodes={0: [0, 1, 2], 1: [0, 1]}
XB30  tau=0.0156250 N= 1720 t=   2.4s E0=[np.float64(-0.49966652571335557), np.float64(-0.12495882240188369), np.float64(-0.05541522106998901)] E1=[np.float64(-0.1249996334961592), np.float64(-0.0554737632822232)] nodes={0: [0, 1, 2], 1: [0, 1]}
XB30  tau=0.0110485 N= 2040 t=   2.7s E0=[np.float64(-0.4997915428685753), np.float64(-0.12497420673268331), np.float64(-0.05541923793107509)] E1=[np.float64(-0.12499981212579828), np.float64(-0.05547341336506528)] nodes={0: [0, 1, 2], 1: [0, 1]}
XB30  tau=0.0078125 N= 2430 t=   3.9s E0=[np.float64(-0.49987044419641424), np.float64(-0.12498394116781066), np.float64(-0.05542164847410843)] E1=[np.float64(-0.124999903657157), np.float64(-0.055473098294516736)] nodes={0: [0, 1, 2], 1: [0, 1]}
XB30  tau=0.0055243 N= 2890 t=   5.9s E0=[np.float64(-0.49991989337531284), np.float64(-0.12499005515818151), np.float64(-0.05542304910828474)] E1=[np.float64(-0.1249999504003734), np.float64(-0.05547282230811962)] nodes={0: [0, 1, 2], 1: [0, 1]}
XB30  tau=0.0039062 N= 3430 t=   8.6s E0=[np.float64(-0.4999506936007232), np.float64(-0.12499387025966559), np.float64(-0.05542382554871812)] E1=[np.float64(-0.12499997419960646), np.float64(-0.05547258434507112)] nodes={0: [0, 1, 2], 1: [0, 1]}
XF128 tau=0.0220971 N= 1930 t=   2.4s E0=[np.float64(-0.4994700088128815), np.float64(-0.12493471634044608), np.float64(-0.05553498845647317)] E1=[np.float64(-0.12499928747988022), np.float64(-0.055554571308287996)] nodes={0: [0, 1, 2], 1: [0, 1]}
XF128 tau=0.0156250 N= 2290 t=   3.3s E0=[np.float64(-0.49966652571335557), np.float64(-0.12495882573750183), np.float64(-0.055542103179949225)] E1=[np.float64(-0.12499963477300934), np.float64(-0.055554678905814565)] nodes={0: [0, 1, 2], 1: [0, 1]}
XF128 tau=0.0110485 N= 2720 t=   4.8s E0=[np.float64(-0.4997915428685753), np.float64(-0.12497421009471806), np.float64(-0.05554664357119239)] E1=[np.float64(-0.12499981341538066), np.float64(-0.055554732650304486)] nodes={0: [0, 1, 2], 1: [0, 1]}
XF128 tau=0.0078125 N= 3240 t=   7.2s E0=[np.float64(-0.49987044419641424), np.float64(-0.12498394455362133), np.float64(-0.05554951617285104)] E1=[np.float64(-0.12499990495760072), np.float64(-0.05555475878233184)] nodes={0: [0, 1, 2], 1: [0, 1]}
XF128 tau=0.0055243 N= 3850 t=  11.3s E0=[np.float64(-0.499919893375393), np.float64(-0.12499005856507434), np.float64(-0.055551319711324675)] E1=[np.float64(-0.12499995171004624), np.float64(-0.05555477091287803)] nodes={0: [0, 1, 2], 1: [0, 1]}
XF128 tau=0.0039062 N= 4580 t=  18.3s E0=[np.float64(-0.4999506936007232), np.float64(-0.12499387368491197), np.float64(-0.055552444311100645)] E1=[np.float64(-0.12499997551704821), np.float64(-0.05555477605061537)] nodes={0: [0, 1, 2], 1: [0, 1]}
XV48  tau=0.0220971 N= 1930 t=   2.5s E0=[np.float64(-0.4994700088172842), np.float64(-0.12493471634515589), np.float64(-0.05553498846123036)] E1=[np.float64(-0.1249992874846702), np.float64(-0.05555457131306526)] nodes={0: [0, 1, 2], 1: [0, 1]}
XV48  tau=0.0156250 N= 2290 t=   3.4s E0=[np.float64(-0.4996665257197289), np.float64(-0.12495882574422464), np.float64(-0.05554210318670773)] E1=[np.float64(-0.12499963477974632), np.float64(-0.05555467891257306)] nodes={0: [0, 1, 2], 1: [0, 1]}
XV48  tau=0.0110485 N= 2720 t=   5.1s E0=[np.float64(-0.49979154287776906), np.float64(-0.12497421010419084), np.float64(-0.05554664358075278)] E1=[np.float64(-0.12499981342493373), np.float64(-0.055554732659864874)] nodes={0: [0, 1, 2], 1: [0, 1]}
XV48  tau=0.0078125 N= 3240 t=   7.3s E0=[np.float64(-0.49987044420960713), np.float64(-0.12498394456708006), np.float64(-0.055549516186345495)] E1=[np.float64(-0.12499990497111624), np.float64(-0.055554758795854704)] nodes={0: [0, 1, 2], 1: [0, 1]}
XV48  tau=0.0055243 N= 3850 t=  11.5s E0=[np.float64(-0.499919893394112), np.float64(-0.12499005858415346), np.float64(-0.05555131973041114)] E1=[np.float64(-0.12499995172908522), np.float64(-0.05555477093192431)] nodes={0: [0, 1, 2], 1: [0, 1]}
XV48  tau=0.0039062 N= 4580 t=  18.2s E0=[np.float64(-0.4999506936273875), np.float64(-0.12499387371195622), np.float64(-0.055552444338038576)] E1=[np.float64(-0.12499997554397885), np.float64(-0.05555477607766697)] nodes={0: [0, 1, 2], 1: [0, 1]}
XREF  tau=0.0625000 N= 1150 t=   1.8s E0=[np.float64(-0.4979728647865362), np.float64(-0.12475272769312995), np.float64(-0.055481330350668025)] E1=[np.float64(-0.12499483961679984), np.float64(-0.055553157952115496)] nodes={0: [0, 1, 2], 1: [0, 1]}
XREF  tau=0.0312500 N= 1620 t=   2.2s E0=[np.float64(-0.49916388640005743), np.float64(-0.12489729452707574), np.float64(-0.05552394825309277)] E1=[np.float64(-0.12499861522488429), np.float64(-0.05555435963030936)] nodes={0: [0, 1, 2], 1: [0, 1]}
```

`code/compare_runs.py`:

```python
"""
compare_runs.py -- round 2: reproducibility of the production eigenvalues.

The audit froze the numerical values of Tables 1-7 (computed in round 1 from
../../out/spectrum*.jsonl).  This round re-ran run_spectrum.py and
run_spectrum_small.py unchanged (only a docstring of slice_kernel.py changed;
the executable code is identical, checked by AST comparison) into
../out/spectrum*.jsonl.  This script compares every eigenvalue, node count and
Rayleigh quotient record by record.  Pass criterion: identical node counts and
|lambda_r2 - lambda_r1| <= 1e-15 * |lambda_r1| for every eigenvalue (bitwise
reproduction is expected on the same machine and library versions; the
tolerance allows for nondeterministic BLAS summation order).
Library versions: python 3.13.18, numpy 2.5.3, scipy 1.18.1
Run (from this directory):  python3 compare_runs.py
"""
import json
import numpy as np

def load(path):
    out = {}
    for line in open(path):
        r = json.loads(line)
        out[(r["config"], round(r["tau"], 12))] = r
    return out

nfail = 0; nrec = 0; maxrel = 0.0; nbit = 0; nval = 0
for name in ("spectrum.jsonl", "spectrum_small.jsonl"):
    r1 = load(f"../../out/{name}"); r2 = load(f"../out/{name}")
    missing = set(r1) ^ set(r2)
    print(f"{name}: round-1 records {len(r1)}, round-2 records {len(r2)}, keys in only one run: {len(missing)}")
    nfail += len(missing)
    for k in sorted(set(r1) & set(r2)):
        a, b = r1[k], r2[k]; nrec += 1
        if a["nodes"] != b["nodes"] or a["N"] != b["N"] or a["npairs"] != b["npairs"]:
            nfail += 1; print("  structural mismatch", k)
        for l in a["eig"]:
            for x, y in zip(a["eig"][l], b["eig"][l]):
                nval += 1
                rel = abs(y - x)/abs(x)
                if not np.isfinite(rel) or rel > 1e-15:
                    nfail += 1
                maxrel = max(maxrel, rel) if np.isfinite(rel) else np.inf
                nbit += (x == y)
            ra, rb = a["rayleigh"][l], b["rayleigh"][l]
            if not (np.isfinite(rb) and abs(rb - ra) <= 1e-15*abs(ra)):
                nfail += 1
print(f"records compared: {nrec}; eigenvalues compared: {nval}; bitwise identical: {nbit}; "
      f"max relative difference: {maxrel:.1e}; failures: {nfail}")
```

`out/compare_runs.out`:

```text
spectrum.jsonl: round-1 records 63, round-2 records 63, keys in only one run: 0
spectrum_small.jsonl: round-1 records 32, round-2 records 32, keys in only one run: 0
records compared: 95; eigenvalues compared: 916; bitwise identical: 916; max relative difference: 0.0e+00; failures: 0
```

### 4.8 Analysis scripts

`analyze.py` (main study), `analyze_small.py` (merged with the extension), `analyze_extrap.py` (Aitken extrapolations) and `make_tables.py` (the tables of §3.4) [N]. All were re-run on the round-3 data. All four outputs are identical to round 2, and the outputs of the first three are also identical to round 1. `make_tables.py` differs from round 1 only in captions and headers (round 2, F1.6), and every data row is identical.

Coverage notes:
- Node-count assertions (all scripts). Would have caught a mislabelled state. Would not catch a wrong eigenvalue that happens to have the right node count.
- Inequality checks in `analyze.py` T8, now NaN-guarded: $E_{1s}(\tau) \ge -\tfrac12$ in 63 runs, minimum margin $8.4\times10^{-4}$; Rayleigh bound in 189 cases. Would have caught a kernel computed too large (1s), or an eigensolver ordering error. Would not catch an error that leaves $E_{1s}$ above $-\tfrac12$ and the eigensolver consistent; the Rayleigh bound holds for any symmetric matrix (§3.3.4).
- Local exponents, fits and tables. These are arithmetic on stored eigenvalues, and their uncertainties assume that $\Upsilon$ bounds the numerical error. Would not catch a systematic error shared by every convergence variant (R9). Such an error would bias the small-$\tau$ exponents, where $\Delta E$ is smallest.
- Aitken extrapolations. They assume geometric convergence of the sequence (R7). Would not detect a change of asymptotic behaviour (for example a logarithm) below the smallest computed $\tau$.
- Descriptive model fits (`analyze_small.py`). None fits within $\Upsilon$; residuals are $10^5$–$10^8\,\Upsilon$, i.e. 1–14 % of $\Delta E$. That is why the order is reported from local exponents and not from these fits.

`code/analyze.py`:

```python
"""
analyze.py -- part (c) analysis of ../out/spectrum.jsonl (written by run_spectrum.py
and run_spectrum_small.py).  Prints:
  T1  E_nl(tau) from the REF configuration, and E_nl(tau) - E_n (exact).
  T2  convergence: E(variant) - E(REF) for every state, tau and variant.
  T3  numerical uncertainty u = max |variant - REF| over the nearest variants.
  T4  splittings E_2s-E_2p, E_3s-E_3p, E_3p-E_3d.
  T5  local exponents p = dln(dE)/dln(tau) between neighbouring tau (with error bars
      from u), both from dE = E - E_exact and exact-free from triples.
  T6  power-law fits dE = c tau^p on sliding windows; 3-parameter fits
      E(tau) = E0 + c tau^p (no exact value used) -> extrapolation.
  T7  comparison quantities: n^3 dE_ns (s states), dE/tau^2 vs <r^-4>/24 (l>=1).
  T8  inequality checks: E_1s(tau) >= -1/2 ; Rayleigh bound E_R >= E_top(l).
Library versions: python 3.13.18, numpy 2.5.3, scipy 1.18.1
Run (from this directory):  python3 analyze.py
"""
import json
import numpy as np
from scipy.optimize import least_squares

recs = [json.loads(l) for l in open("../out/spectrum.jsonl")]
by = {}
for r in recs:
    by[(r["config"], round(r["tau"], 12))] = r
taus = sorted({round(r["tau"], 12) for r in recs if r["config"] == "REF"}, reverse=True)
STATES = [("1s", 0, 0, 1), ("2s", 0, 1, 2), ("3s", 0, 2, 3), ("2p", 1, 0, 2), ("3p", 1, 1, 3), ("3d", 2, 0, 3)]
VARIANTS = ["G10", "G12", "B60", "B70", "F128", "V48"]
NEAREST = ["G12", "B70", "F128", "V48"]
RM4 = {"2p": 1/24, "3p": 10/729, "3d": 2/3645}          # from hydrogen_exact.py


def E_of(cfg, tau, st):
    r = by.get((cfg, tau))
    if r is None:
        return np.nan
    name, l, j, n = st
    lam = r["eig"][str(l)][j]
    assert r["nodes"][str(l)][j] == n - l - 1, (cfg, tau, name, r["nodes"][str(l)])
    # run 1 divided by the 12-decimal dictionary key `tau` instead of the exact r["tau"]
    # (relative error up to ~4e-12 in E for irrational tau); fixed here.
    return -np.log(lam)/r["tau"]


Eex = {st[0]: -1/(2*st[3]**2) for st in STATES}
E = {st[0]: np.array([E_of("REF", t, st) for t in taus]) for st in STATES}
U = {}
print("node-count identification asserted for every record used (n - l - 1 nodes).")
print("tau values (REF):", ", ".join(f"{t:.6g}" for t in taus))

print("\n=== T1: E_nl(tau) [hartree], REF configuration ===")
print("   tau     " + "".join(f"{s[0]:>19s}" for s in STATES))
for i, t in enumerate(taus):
    print(f" {t:9.6f} " + "".join(f"{E[s[0]][i]:19.12f}" for s in STATES))
print("\n    E_nl(tau) - E_n  [hartree]")
print("   tau     " + "".join(f"{s[0]:>14s}" for s in STATES))
for i, t in enumerate(taus):
    print(f" {t:9.6f} " + "".join(f"{E[s[0]][i]-Eex[s[0]]:14.6e}" for s in STATES))

print("\n=== T2: convergence, E(variant) - E(REF) [hartree] ===")
for st in STATES:
    print(f" state {st[0]}:")
    print("   tau     " + "".join(f"{v:>11s}" for v in VARIANTS))
    u = []
    for i, t in enumerate(taus):
        d = {v: E_of(v, t, st) - E[st[0]][i] for v in VARIANTS}
        u.append(np.nanmax([abs(d[v]) for v in NEAREST]))
        print(f" {t:9.6f} " + "".join(f"{d[v]:11.2e}" for v in VARIANTS))
    U[st[0]] = np.array(u)

print("\n=== T3: numerical uncertainty u(tau) = max|G12,B70,F128,V48 - REF| [hartree] ===")
print("   tau     " + "".join(f"{s[0]:>11s}" for s in STATES))
for i, t in enumerate(taus):
    print(f" {t:9.6f} " + "".join(f"{U[s[0]][i]:11.1e}" for s in STATES))

print("\n=== T4: splittings [hartree] (exact value 0) ===")
spl = {"2s-2p": ("2s", "2p"), "3s-3p": ("3s", "3p"), "3p-3d": ("3p", "3d")}
S = {}
for k, (a, b) in spl.items():
    S[k] = E[a] - E[b]
    U["S" + k] = U[a] + U[b]
print("   tau     " + "".join(f"{k:>14s}{'u':>9s}" for k in spl))
for i, t in enumerate(taus):
    print(f" {t:9.6f} " + "".join(f"{S[k][i]:14.6e}{U['S'+k][i]:9.1e}" for k in spl))


def local_exponents(t, y, u):
    p = []; dp = []
    for i in range(len(t) - 1):
        L = np.log(t[i]/t[i + 1])
        p.append(np.log(y[i]/y[i + 1])/L)
        dp.append((u[i]/abs(y[i]) + u[i + 1]/abs(y[i + 1]))/L)
    return np.array(p), np.array(dp)


print("\n=== T5a: local exponents p_k = ln(dE_k/dE_k+1)/ln(tau_k/tau_k+1), dE = E - E_exact ===")
tt = np.array(taus)
quant = [(s[0], E[s[0]] - Eex[s[0]], U[s[0]]) for s in STATES] + \
        [(k, S[k], U["S" + k]) for k in spl]
print("  tau-pair (geo-mean) " + "".join(f"{q[0]:>15s}" for q in quant))
P = {}
for q in quant:
    P[q[0]] = local_exponents(tt, q[1], q[2])
for i in range(len(tt) - 1):
    print(f"  {np.sqrt(tt[i]*tt[i+1]):9.6f}          " +
          "".join(f"{P[q[0]][0][i]:8.4f}+-{P[q[0]][1][i]:5.0e}" if P[q[0]][1][i] < 10 else f"{'n/a':>15s}"
                  for q in quant))

print("\n=== T5b: exact-free local exponents from triples: (E_k - E_k+1)/(E_k+1 - E_k+2) = (tau_k/tau_k+1)^p ===")
print("  middle tau " + "".join(f"{s[0]:>15s}" for s in STATES))
for i in range(len(tt) - 2):
    row = []
    for s in STATES:
        e = E[s[0]]; u = U[s[0]]
        d1 = e[i] - e[i + 1]; d2 = e[i + 1] - e[i + 2]
        L = np.log(tt[i]/tt[i + 1])          # equal log spacing assumed and checked below
        assert abs(np.log(tt[i + 1]/tt[i + 2]) - L) < 1e-9
        p = np.log(d1/d2)/L if d1/d2 > 0 else np.nan
        dp = ((u[i] + u[i + 1])/abs(d1) + (u[i + 1] + u[i + 2])/abs(d2))/L
        row.append(f"{p:8.4f}+-{dp:5.0e}" if dp < 10 else f"{'n/a':>15s}")
    print(f"  {tt[i+1]:9.6f} " + "".join(row))

print("\n=== T6a: power-law fits dE = c tau^p on windows of 4 consecutive tau (weighted by u) ===")
for q in quant:
    name, y, u = q
    out = []
    for i0 in range(0, len(tt) - 3):
        sl = slice(i0, i0 + 4)
        x = np.log(tt[sl]); z = np.log(np.abs(y[sl])); w = 1/np.maximum(u[sl]/np.abs(y[sl]), 1e-6)
        A = np.vstack([np.ones_like(x), x]).T*w[:, None]
        coef, *_ = np.linalg.lstsq(A, z*w, rcond=None)
        out.append(f"[{tt[sl][0]:.4g},{tt[sl][-1]:.4g}]: p={coef[1]:.4f}, c={np.exp(coef[0])*np.sign(y[0]):.4e}")
    print(f" {name}: " + "; ".join(out))

print("\n=== T6b: 3-parameter fits E(tau) = E0 + c tau^p (exact value NOT used) on the smallest taus ===")
for s in STATES:
    name = s[0]
    for nfit in (5, 6, len(tt)):
        sl = slice(len(tt) - nfit, len(tt))
        t_ = tt[sl]; e_ = E[name][sl]; u_ = np.maximum(U[name][sl], 1e-14)
        def res(prm):
            E0, c, p = prm
            return (E0 + c*t_**p - e_)/u_
        p0 = [e_[-1] - (e_[-2] - e_[-1]), (e_[0] - e_[-1])/t_[0], 1.5]
        sol = least_squares(res, p0, x_scale=[1e-3, 1e-2, 0.1], max_nfev=20000)
        J = sol.jac; cov = np.linalg.pinv(J.T @ J)*max(1.0, np.sum(sol.fun**2)/max(1, nfit - 3))
        err = np.sqrt(np.diag(cov))
        E0, c, p = sol.x
        print(f" {name} (n_fit={nfit}, tau in [{t_[-1]:.4g},{t_[0]:.4g}]): E0={E0:.10f}+-{err[0]:.1e} "
              f"(exact {Eex[name]:.10f}, E0-exact={E0-Eex[name]:+.2e}), p={p:.4f}+-{err[2]:.1e}, c={c:.4e}, "
              f"chi2/dof={np.sum(sol.fun**2)/max(1,nfit-3):.2e}")

print("\n=== T7: comparison quantities ===")
print("  s states: n^3 (E_ns - E_n)/tau^1.5   (a common limit would indicate a |psi_ns(0)|^2 ~ 1/n^3 dominated error)")
for i, t in enumerate(taus):
    print(f"   tau={t:9.6f}: " + "  ".join(f"{s[0]}: {s[3]**3*(E[s[0]][i]-Eex[s[0]])/t**1.5:9.6f}" for s in STATES[:3]))
print("  l>=1: (E_nl - E_n)/tau^2  vs  <r^-4>_nl/24 :  " +
      ", ".join(f"{k}: {v/24:.6e}" for k, v in RM4.items()))
for i, t in enumerate(taus):
    print(f"   tau={t:9.6f}: " + "  ".join(f"{s[0]}: {(E[s[0]][i]-Eex[s[0]])/t**2:12.6e} (ratio {(E[s[0]][i]-Eex[s[0]])/t**2/(RM4[s[0]]/24):7.4f})"
                                        for s in STATES[3:]))

print("\n=== T8: inequality checks ===")
viol = 0; tot = 0
for r in recs:
    t = r["tau"]
    e1s = -np.log(r["eig"]["0"][0])/t
    tot += 1
    if (not np.isfinite(e1s)) or e1s < -0.5:      # round 2: NaN counts as violation
        viol += 1
        print(f"  VIOLATION E_1s >= -1/2: {r['config']} tau={t}: E_1s = {e1s:.12f}")
print(f"  E_1s(tau) >= -1/2 over {tot} runs (all configs): violations = {viol}; "
      f"min over runs of E_1s + 1/2 = {min(-np.log(r['eig']['0'][0])/r['tau'] + 0.5 for r in recs):.3e}")
viol = 0
for r in recs:
    for l in ("0", "1", "2"):
        Etop = -np.log(r["eig"][l][0])/r["tau"]
        ER = -np.log(r["rayleigh"][l])/r["tau"]
        if (not np.isfinite(ER)) or (not np.isfinite(Etop)) or ER < Etop - 1e-13:   # round 2: NaN guard
            viol += 1
print(f"  Rayleigh bound E_R(exact 1s/2p/3d) >= E_top(l) over {3*len(recs)} cases: violations = {viol}")
for i, t in enumerate(taus):
    r = by[("REF", t)]
    print(f"   tau={t:9.6f}: " + "  ".join(
        f"l={l}: E_R - E_top = {-np.log(r['rayleigh'][str(l)])/t - (-np.log(r['eig'][str(l)][0])/t):.2e}" for l in (0, 1, 2)))
```

`out/analyze_9tau.out`:

```text
node-count identification asserted for every record used (n - l - 1 nodes).
tau values (REF): 0.5, 0.353553, 0.25, 0.176777, 0.125, 0.0883883, 0.0625, 0.0441942, 0.03125

=== T1: E_nl(tau) [hartree], REF configuration ===
   tau                      1s                 2s                 3s                 2p                 3p                 3d
  0.500000     -0.478746265792    -0.122489779604    -0.054817762003    -0.124772052729    -0.055483784355    -0.055550196865
  0.353553     -0.485028195271    -0.123220840710    -0.055032282887    -0.124876094239    -0.055516335727    -0.055552832892
  0.250000     -0.489649821005    -0.123762621754    -0.055191375362    -0.124933330705    -0.055534348077    -0.055554177496
  0.176777     -0.492965887992    -0.124154231588    -0.055306456584    -0.124964446991    -0.055544195124    -0.055554860115
  0.125000     -0.495292262030    -0.124430938178    -0.055387836142    -0.124981189552    -0.055549520708    -0.055555205396
  0.088388     -0.496892009268    -0.124622501521    -0.055444221001    -0.124990117049    -0.055552373558    -0.055555379555
  0.062500     -0.497972864787    -0.124752727694    -0.055482582701    -0.124994839617    -0.055553888880    -0.055555467210
  0.044194     -0.498691932720    -0.124839841511    -0.055508264120    -0.124997320283    -0.055554687714    -0.055555511254
  0.031250     -0.499163886400    -0.124897294528    -0.055525213413    -0.124998615225    -0.055555106027    -0.055555533356

    E_nl(tau) - E_n  [hartree]
   tau                 1s            2s            3s            2p            3p            3d
  0.500000   2.125373e-02  2.510220e-03  7.377936e-04  2.279473e-04  7.177120e-05  5.358691e-06
  0.353553   1.497180e-02  1.779159e-03  5.232727e-04  1.239058e-04  3.921983e-05  2.722664e-06
  0.250000   1.035018e-02  1.237378e-03  3.641802e-04  6.666930e-05  2.120748e-05  1.378059e-06
  0.176777   7.034112e-03  8.457684e-04  2.490990e-04  3.555301e-05  1.136043e-05  6.954407e-07
  0.125000   4.707738e-03  5.690618e-04  1.677194e-04  1.881045e-05  6.034848e-06  3.501591e-07
  0.088388   3.107991e-03  3.774985e-04  1.113346e-04  9.882951e-06  3.181998e-06  1.760006e-07
  0.062500   2.027135e-03  2.472723e-04  7.297285e-05  5.160383e-06  1.666676e-06  8.834589e-08
  0.044194   1.308067e-03  1.601585e-04  4.729144e-05  2.679717e-06  8.678412e-07  4.430193e-08
  0.031250   8.361136e-04  1.027055e-04  3.034214e-05  1.384775e-06  4.495281e-07  2.219906e-08

=== T2: convergence, E(variant) - E(REF) [hartree] ===
 state 1s:
   tau             G10        G12        B60        B70       F128        V48
  0.500000   -2.94e-14  -3.85e-14   0.00e+00   0.00e+00   3.44e-13  -4.86e-14
  0.353553    1.27e-14   2.54e-14   0.00e+00   0.00e+00   4.02e-13  -9.21e-14
  0.250000    6.27e-15   1.55e-15   7.77e-16   0.00e+00  -1.52e-13  -1.70e-13
  0.176777   -3.50e-15  -3.50e-15   1.17e-15   0.00e+00  -2.27e-13  -3.00e-13
  0.125000    1.34e-14   1.00e-14   3.33e-15   3.33e-15   9.69e-14  -5.04e-13
  0.088388    9.66e-15   4.88e-15  -2.33e-15   0.00e+00   6.26e-14  -8.22e-13
  0.062500    3.44e-15   6.88e-15  -3.44e-15   0.00e+00   4.14e-14  -1.29e-12
  0.044194    1.48e-14   4.94e-15   4.94e-15   4.94e-15   3.44e-14  -1.98e-12
  0.031250    1.40e-14   1.40e-14   0.00e+00   0.00e+00   2.80e-14  -2.97e-12
 state 2s:
   tau             G10        G12        B60        B70       F128        V48
  0.500000   -2.91e-15  -4.18e-15   0.00e+00   0.00e+00   4.55e-14  -1.98e-13
  0.353553    2.39e-15   4.80e-15   0.00e+00   0.00e+00   5.29e-14  -2.83e-13
  0.250000    0.00e+00   0.00e+00  -8.60e-16   0.00e+00  -2.07e-14  -4.03e-13
  0.176777    0.00e+00   1.24e-15   0.00e+00  -1.22e-15  -2.95e-14  -5.70e-13
  0.125000    3.50e-15   0.00e+00   0.00e+00   0.00e+00   1.05e-14  -8.12e-13
  0.088388    4.97e-15   4.97e-15   0.00e+00   0.00e+00   9.94e-15  -1.15e-12
  0.062500    7.05e-15   0.00e+00  -3.52e-15   0.00e+00   3.52e-15  -1.65e-12
  0.044194    1.50e-14   1.50e-14   5.01e-15   5.01e-15   5.01e-15  -2.33e-12
  0.031250    1.42e-14   1.42e-14   0.00e+00   0.00e+00   0.00e+00  -3.33e-12
 state 3s:
   tau             G10        G12        B60        B70       F128        V48
  0.500000   -8.67e-16  -8.67e-16   3.52e-11   1.27e-13   1.30e-14  -2.07e-13
  0.353553    1.23e-15   2.46e-15   3.34e-11   1.19e-13   1.60e-14  -2.93e-13
  0.250000    1.76e-15   8.81e-16   3.23e-11   1.14e-13  -5.25e-15  -4.17e-13
  0.176777    2.48e-15   1.24e-15   3.16e-11   1.11e-13  -8.72e-15  -5.88e-13
  0.125000    3.52e-15   3.52e-15   3.12e-11   1.09e-13   3.52e-15  -8.33e-13
  0.088388    5.00e-15   5.00e-15   3.11e-11   1.10e-13   5.00e-15  -1.18e-12
  0.062500    7.08e-15   7.08e-15   3.11e-11   1.06e-13   0.00e+00  -1.67e-12
  0.044194    0.00e+00   0.00e+00   3.12e-11   1.05e-13   0.00e+00  -2.38e-12
  0.031250    1.42e-14   1.42e-14   3.13e-11   1.13e-13   0.00e+00  -3.35e-12
 state 2p:
   tau             G10        G12        B60        B70       F128        V48
  0.500000    4.16e-16   8.33e-16   0.00e+00   0.00e+00  -8.33e-16  -1.95e-13
  0.353553    5.83e-16   5.83e-16   0.00e+00  -6.11e-16  -1.22e-15  -2.87e-13
  0.250000    0.00e+00   0.00e+00   0.00e+00   0.00e+00   0.00e+00  -4.15e-13
  0.176777    2.46e-15   2.46e-15   0.00e+00   1.21e-15   0.00e+00  -5.92e-13
  0.125000    0.00e+00   0.00e+00   0.00e+00  -3.50e-15   0.00e+00  -8.43e-13
  0.088388    4.97e-15   2.50e-15   0.00e+00   0.00e+00   0.00e+00  -1.20e-12
  0.062500    7.05e-15   0.00e+00   0.00e+00   3.52e-15   0.00e+00  -1.69e-12
  0.044194    9.99e-15   9.99e-15   0.00e+00   0.00e+00   0.00e+00  -2.39e-12
  0.031250    1.42e-14   1.42e-14   0.00e+00   0.00e+00   0.00e+00  -3.38e-12
 state 3p:
   tau             G10        G12        B60        B70       F128        V48
  0.500000    0.00e+00   0.00e+00   1.49e-11   5.01e-14  -8.60e-16  -2.06e-13
  0.353553    0.00e+00   0.00e+00   1.53e-11   5.17e-14  -6.18e-16  -2.94e-13
  0.250000    0.00e+00   0.00e+00   1.56e-11   5.17e-14   0.00e+00  -4.20e-13
  0.176777    2.48e-15   2.48e-15   1.60e-11   5.35e-14   0.00e+00  -5.95e-13
  0.125000    0.00e+00   0.00e+00   1.63e-11   5.29e-14   0.00e+00  -8.45e-13
  0.088388    5.01e-15   5.01e-15   1.66e-11   5.50e-14   0.00e+00  -1.19e-12
  0.062500    0.00e+00   0.00e+00   1.68e-11   5.66e-14   0.00e+00  -1.69e-12
  0.044194    5.00e-15   0.00e+00   1.71e-11   5.01e-14   0.00e+00  -2.39e-12
  0.031250    1.42e-14   1.42e-14   1.72e-11   5.67e-14   0.00e+00  -3.38e-12
 state 3d:
   tau             G10        G12        B60        B70       F128        V48
  0.500000    8.60e-16   8.60e-16   3.61e-12   1.21e-14   0.00e+00  -2.14e-13
  0.353553    0.00e+00   6.04e-16   3.74e-12   1.17e-14   0.00e+00  -3.02e-13
  0.250000    1.75e-15   1.75e-15   3.86e-12   1.40e-14   0.00e+00  -4.26e-13
  0.176777    1.25e-15   1.25e-15   3.96e-12   1.37e-14   0.00e+00  -6.00e-13
  0.125000    3.52e-15   3.52e-15   4.04e-12   1.41e-14   0.00e+00  -8.47e-13
  0.088388    5.01e-15   7.51e-15   4.12e-12   1.50e-14   2.50e-15  -1.20e-12
  0.062500    7.08e-15   7.08e-15   4.18e-12   1.42e-14   0.00e+00  -1.69e-12
  0.044194    1.00e-14   5.02e-15   4.24e-12   1.50e-14   5.02e-15  -2.39e-12
  0.031250    1.42e-14   1.42e-14   4.28e-12   1.42e-14   0.00e+00  -3.38e-12

=== T3: numerical uncertainty u(tau) = max|G12,B70,F128,V48 - REF| [hartree] ===
   tau              1s         2s         3s         2p         3p         3d
  0.500000     3.4e-13    2.0e-13    2.1e-13    2.0e-13    2.1e-13    2.1e-13
  0.353553     4.0e-13    2.8e-13    2.9e-13    2.9e-13    2.9e-13    3.0e-13
  0.250000     1.7e-13    4.0e-13    4.2e-13    4.1e-13    4.2e-13    4.3e-13
  0.176777     3.0e-13    5.7e-13    5.9e-13    5.9e-13    5.9e-13    6.0e-13
  0.125000     5.0e-13    8.1e-13    8.3e-13    8.4e-13    8.4e-13    8.5e-13
  0.088388     8.2e-13    1.2e-12    1.2e-12    1.2e-12    1.2e-12    1.2e-12
  0.062500     1.3e-12    1.6e-12    1.7e-12    1.7e-12    1.7e-12    1.7e-12
  0.044194     2.0e-12    2.3e-12    2.4e-12    2.4e-12    2.4e-12    2.4e-12
  0.031250     3.0e-12    3.3e-12    3.3e-12    3.4e-12    3.4e-12    3.4e-12

=== T4: splittings [hartree] (exact value 0) ===
   tau              2s-2p        u         3s-3p        u         3p-3d        u
  0.500000   2.282273e-03  3.9e-13  6.660224e-04  4.1e-13  6.641251e-05  4.2e-13
  0.353553   1.655254e-03  5.7e-13  4.840528e-04  5.9e-13  3.649716e-05  6.0e-13
  0.250000   1.170709e-03  8.2e-13  3.429727e-04  8.4e-13  1.982942e-05  8.5e-13
  0.176777   8.102154e-04  1.2e-12  2.377385e-04  1.2e-12  1.066499e-05  1.2e-12
  0.125000   5.502514e-04  1.7e-12  1.616846e-04  1.7e-12  5.684689e-06  1.7e-12
  0.088388   3.676155e-04  2.4e-12  1.081526e-04  2.4e-12  3.005997e-06  2.4e-12
  0.062500   2.421119e-04  3.3e-12  7.130618e-05  3.4e-12  1.578330e-06  3.4e-12
  0.044194   1.574788e-04  4.7e-12  4.642359e-05  4.8e-12  8.235393e-07  4.8e-12
  0.031250   1.013207e-04  6.7e-12  2.989261e-05  6.7e-12  4.273290e-07  6.8e-12

=== T5a: local exponents p_k = ln(dE_k/dE_k+1)/ln(tau_k/tau_k+1), dE = E - E_exact ===
  tau-pair (geo-mean)              1s             2s             3s             2p             3p             3d          2s-2p          3s-3p          3p-3d
   0.420448            1.0109+-1e-10  0.9932+-7e-10  0.9913+-2e-09  1.7589+-9e-09  1.7436+-3e-08  1.9537+-4e-07  0.9268+-1e-09  0.9208+-5e-09  1.7273+-7e-08
   0.297302            1.0652+-1e-10  1.0478+-1e-09  1.0458+-5e-09  1.7883+-2e-08  1.7740+-8e-08  1.9648+-1e-06  0.9993+-3e-09  0.9941+-1e-08  1.7603+-2e-07
   0.210224            1.1144+-2e-10  1.0979+-3e-09  1.0959+-1e-08  1.8141+-7e-08  1.8011+-2e-07  1.9733+-3e-06  1.0620+-6e-09  1.0574+-2e-08  1.7895+-4e-07
   0.148651            1.1587+-4e-10  1.1434+-6e-09  1.1413+-2e-08  1.8369+-2e-07  1.8253+-6e-07  1.9798+-9e-06  1.1164+-1e-08  1.1124+-4e-08  1.8155+-1e-06
   0.105112            1.1981+-1e-09  1.1842+-1e-08  1.1823+-4e-08  1.8570+-5e-07  1.8468+-1e-06  1.9849+-3e-05  1.1638+-3e-08  1.1602+-9e-08  1.8385+-3e-06
   0.074325            1.2331+-3e-09  1.2207+-3e-08  1.2189+-1e-07  1.8749+-1e-06  1.8659+-4e-06  1.9887+-7e-05  1.2050+-6e-08  1.2019+-2e-07  1.8589+-8e-06
   0.052556            1.2640+-6e-09  1.2532+-6e-08  1.2516+-2e-07  1.8908+-4e-06  1.8829+-1e-05  1.9916+-2e-04  1.2410+-1e-07  1.2383+-4e-07  1.8770+-2e-05
   0.037163            1.2913+-1e-08  1.2820+-1e-07  1.2805+-5e-07  1.9049+-1e-05  1.8980+-3e-05  1.9937+-6e-04  1.2725+-3e-07  1.2701+-9e-07  1.8930+-6e-05

=== T5b: exact-free local exponents from triples: (E_k - E_k+1)/(E_k+1 - E_k+2) = (tau_k/tau_k+1)^p ===
  middle tau              1s             2s             3s             2p             3p             3d
   0.353553   0.8856+-7e-10  0.8646+-6e-09  0.8625+-2e-08  1.7243+-5e-08  1.7075+-2e-07  1.9424+-2e-06
   0.250000   0.9579+-8e-10  0.9366+-1e-08  0.9344+-4e-08  1.7585+-1e-07  1.7424+-4e-07  1.9561+-6e-06
   0.176777   1.0228+-1e-09  1.0021+-2e-08  0.9998+-8e-08  1.7883+-3e-07  1.7735+-1e-06  1.9666+-2e-05
   0.125000   1.0805+-3e-09  1.0611+-4e-08  1.0587+-2e-07  1.8144+-9e-07  1.8011+-3e-06  1.9747+-5e-05
   0.088388   1.1313+-8e-09  1.1136+-9e-08  1.1113+-3e-07  1.8374+-2e-06  1.8256+-8e-06  1.9810+-1e-04
   0.062500   1.1759+-2e-08  1.1601+-2e-07  1.1579+-7e-07  1.8577+-7e-06  1.8473+-2e-05  1.9858+-4e-04
   0.044194   1.2150+-4e-08  1.2010+-4e-07  1.1990+-1e-06  1.8757+-2e-05  1.8666+-5e-05  1.9894+-1e-03

=== T6a: power-law fits dE = c tau^p on windows of 4 consecutive tau (weighted by u) ===
 1s: [0.5,0.1768]: p=1.0637, c=4.4830e-02; [0.3536,0.125]: p=1.1129, c=4.8014e-02; [0.25,0.08839]: p=1.1572, c=5.1862e-02; [0.1768,0.0625]: p=1.1968, c=5.6325e-02; [0.125,0.04419]: p=1.2319, c=6.1349e-02; [0.08839,0.03125]: p=1.2629, c=6.6885e-02
 2s: [0.5,0.1768]: p=1.0465, c=5.2324e-03; [0.3536,0.125]: p=1.0965, c=5.6101e-03; [0.25,0.08839]: p=1.1420, c=6.0719e-03; [0.1768,0.0625]: p=1.1829, c=6.6135e-03; [0.125,0.04419]: p=1.2195, c=7.2298e-03; [0.08839,0.03125]: p=1.2521, c=7.9152e-03
 3s: [0.5,0.1768]: p=1.0445, c=1.5358e-03; [0.3536,0.125]: p=1.0945, c=1.6465e-03; [0.25,0.08839]: p=1.1400, c=1.7821e-03; [0.1768,0.0625]: p=1.1810, c=1.9414e-03; [0.125,0.04419]: p=1.2177, c=2.1230e-03; [0.08839,0.03125]: p=1.2505, c=2.3252e-03
 2p: [0.5,0.1768]: p=1.7872, c=7.9058e-04; [0.3536,0.125]: p=1.8132, c=8.1975e-04; [0.25,0.08839]: p=1.8361, c=8.5310e-04; [0.1768,0.0625]: p=1.8564, c=8.8997e-04; [0.125,0.04419]: p=1.8743, c=9.2975e-04; [0.08839,0.03125]: p=1.8858, c=9.6051e-04
 3p: [0.5,0.1768]: p=1.7730, c=2.4653e-04; [0.3536,0.125]: p=1.8002, c=2.5606e-04; [0.25,0.08839]: p=1.8245, c=2.6709e-04; [0.1768,0.0625]: p=1.8460, c=2.7936e-04; [0.125,0.04419]: p=1.8594, c=2.8881e-04; [0.08839,0.03125]: p=1.8719, c=2.9870e-04
 3d: [0.5,0.1768]: p=1.9640, c=2.0943e-05; [0.3536,0.125]: p=1.9705, c=2.1141e-05; [0.25,0.08839]: p=1.9758, c=2.1328e-05; [0.1768,0.0625]: p=1.9811, c=2.1538e-05; [0.125,0.04419]: p=1.9858, c=2.1759e-05; [0.08839,0.03125]: p=1.9894, c=2.1957e-05
 2s-2p: [0.5,0.1768]: p=0.9964, c=4.6076e-03; [0.3536,0.125]: p=1.0595, c=5.0322e-03; [0.25,0.08839]: p=1.1143, c=5.5362e-03; [0.1768,0.0625]: p=1.1620, c=6.1156e-03; [0.125,0.04419]: p=1.2035, c=6.7662e-03; [0.08839,0.03125]: p=1.2397, c=7.4831e-03
 3s-3p: [0.5,0.1768]: p=0.9911, c=1.3399e-03; [0.3536,0.125]: p=1.0549, c=1.4647e-03; [0.25,0.08839]: p=1.1103, c=1.6129e-03; [0.1768,0.0625]: p=1.1584, c=1.7836e-03; [0.125,0.04419]: p=1.2003, c=1.9755e-03; [0.08839,0.03125]: p=1.2370, c=2.1873e-03
 3p-3d: [0.5,0.1768]: p=1.7592, c=2.2604e-04; [0.3536,0.125]: p=1.7885, c=2.3548e-04; [0.25,0.08839]: p=1.8146, c=2.4641e-04; [0.1768,0.0625]: p=1.8321, c=2.5578e-04; [0.125,0.04419]: p=1.8475, c=2.6525e-04; [0.08839,0.03125]: p=1.8639, c=2.7662e-04

=== T6b: 3-parameter fits E(tau) = E0 + c tau^p (exact value NOT used) on the smallest taus ===
 1s (n_fit=5, tau in [0.03125,0.125]): E0=-0.5001590049+-2.4e-05 (exact -0.5000000000, E0-exact=-1.59e-04), p=1.1518+-8.8e-03, c=5.3393e-02, chi2/dof=1.39e+13
 1s (n_fit=6, tau in [0.03125,0.1768]): E0=-0.5002634907+-4.2e-05 (exact -0.5000000000, E0-exact=-2.63e-04), p=1.1106+-1.0e-02, c=5.0004e-02, chi2/dof=1.30e+14
 1s (n_fit=9, tau in [0.03125,0.5]): E0=-0.5010962489+-1.7e-04 (exact -0.5000000000, E0-exact=-1.10e-03), p=0.9682+-1.3e-02, c=4.3779e-02, chi2/dof=1.98e+16
 2s (n_fit=5, tau in [0.03125,0.125]): E0=-0.1250201440+-3.0e-06 (exact -0.1250000000, E0-exact=-2.01e-05), p=1.1370+-9.5e-03, c=6.2683e-03, chi2/dof=1.44e+11
 2s (n_fit=6, tau in [0.03125,0.1768]): E0=-0.1250321325+-5.2e-06 (exact -0.1250000000, E0-exact=-3.21e-05), p=1.0967+-1.1e-02, c=5.8730e-03, chi2/dof=1.16e+12
 2s (n_fit=9, tau in [0.03125,0.5]): E0=-0.1251463583+-2.5e-05 (exact -0.1250000000, E0-exact=-1.46e-04), p=0.9386+-1.5e-02, c=5.0940e-03, chi2/dof=2.39e+14
 3s (n_fit=5, tau in [0.03125,0.125]): E0=-0.0555615281+-9.0e-07 (exact -0.0555555556, E0-exact=-5.97e-06), p=1.1350+-9.5e-03, c=1.8399e-03, chi2/dof=1.23e+10
 3s (n_fit=6, tau in [0.03125,0.1768]): E0=-0.0555650646+-1.5e-06 (exact -0.0555555556, E0-exact=-9.51e-06), p=1.0946+-1.1e-02, c=1.7238e-03, chi2/dof=9.76e+10
 3s (n_fit=9, tau in [0.03125,0.5]): E0=-0.0555984758+-7.4e-06 (exact -0.0555555556, E0-exact=-4.29e-05), p=0.9371+-1.5e-02, c=1.4955e-03, chi2/dof=1.96e+13
 2p (n_fit=5, tau in [0.03125,0.125]): E0=-0.1250000933+-1.9e-08 (exact -0.1250000000, E0-exact=-9.33e-08), p=1.8453+-3.7e-03, c=8.7700e-04, chi2/dof=2.28e+07
 2p (n_fit=6, tau in [0.03125,0.1768]): E0=-0.1250001782+-3.9e-08 (exact -0.1250000000, E0-exact=-1.78e-07), p=1.8258+-4.1e-03, c=8.4550e-04, chi2/dof=2.52e+08
 2p (n_fit=9, tau in [0.03125,0.5]): E0=-0.1250015512+-3.4e-07 (exact -0.1250000000, E0-exact=-1.55e-06), p=1.7461+-5.3e-03, c=7.6993e-04, chi2/dof=1.88e+11
 3p (n_fit=5, tau in [0.03125,0.125]): E0=-0.0555555881+-6.6e-09 (exact -0.0555555556, E0-exact=-3.26e-08), p=1.8340+-4.0e-03, c=2.7499e-04, chi2/dof=2.73e+06
 3p (n_fit=6, tau in [0.03125,0.1768]): E0=-0.0555556174+-1.3e-08 (exact -0.0555555556, E0-exact=-6.19e-08), p=1.8133+-4.4e-03, c=2.6451e-04, chi2/dof=2.97e+07
 3p (n_fit=9, tau in [0.03125,0.5]): E0=-0.0555560726+-1.1e-07 (exact -0.0555555556, E0-exact=-5.17e-07), p=1.7304+-5.5e-03, c=2.3988e-04, chi2/dof=1.99e+10
 3d (n_fit=5, tau in [0.03125,0.125]): E0=-0.0555555558+-2.7e-11 (exact -0.0555555556, E0-exact=-2.91e-10), p=1.9827+-8.7e-14, c=2.1638e-05, chi2/dof=3.80e+02
 3d (n_fit=6, tau in [0.03125,0.1768]): E0=-0.0555555562+-7.1e-11 (exact -0.0555555556, E0-exact=-6.59e-10), p=1.9776+-9.4e-14, c=2.1426e-05, chi2/dof=5.73e+03
 3d (n_fit=9, tau in [0.03125,0.5]): E0=-0.0555555651+-2.4e-09 (exact -0.0555555556, E0-exact=-9.56e-09), p=1.9500+-1.9e-03, c=2.0743e-05, chi2/dof=1.12e+07

=== T7: comparison quantities ===
  s states: n^3 (E_ns - E_n)/tau^1.5   (a common limit would indicate a |psi_ns(0)|^2 ~ 1/n^3 dominated error)
   tau= 0.500000: 1s:  0.060115  2s:  0.056800  3s:  0.056343
   tau= 0.353553: 1s:  0.071218  2s:  0.067705  3s:  0.067206
   tau= 0.250000: 1s:  0.082801  2s:  0.079192  3s:  0.078663
   tau= 0.176777: 1s:  0.094639  2s:  0.091034  3s:  0.090489
   tau= 0.125000: 1s:  0.106524  2s:  0.103011  3s:  0.102467
   tau= 0.088388: 1s:  0.118273  2s:  0.114925  3s:  0.114393
   tau= 0.062500: 1s:  0.129737  2s:  0.126603  3s:  0.126097
   tau= 0.044194: 1s:  0.140793  2s:  0.137909  3s:  0.137435
   tau= 0.031250: 1s:  0.151353  2s:  0.148733  3s:  0.148298
  l>=1: (E_nl - E_n)/tau^2  vs  <r^-4>_nl/24 :  2p: 1.736111e-03, 3p: 5.715592e-04, 3d: 2.286237e-05
   tau= 0.500000: 2p: 9.117891e-04 (ratio  0.5252)  3p: 2.870848e-04 (ratio  0.5023)  3d: 2.143476e-05 (ratio  0.9376)
   tau= 0.353553: 2p: 9.912461e-04 (ratio  0.5710)  3p: 3.137586e-04 (ratio  0.5490)  3d: 2.178131e-05 (ratio  0.9527)
   tau= 0.250000: 2p: 1.066709e-03 (ratio  0.6144)  3p: 3.393197e-04 (ratio  0.5937)  3d: 2.204895e-05 (ratio  0.9644)
   tau= 0.176777: 2p: 1.137696e-03 (ratio  0.6553)  3p: 3.635338e-04 (ratio  0.6360)  3d: 2.225410e-05 (ratio  0.9734)
   tau= 0.125000: 2p: 1.203869e-03 (ratio  0.6934)  3p: 3.862303e-04 (ratio  0.6757)  3d: 2.241018e-05 (ratio  0.9802)
   tau= 0.088388: 2p: 1.265018e-03 (ratio  0.7287)  3p: 4.072957e-04 (ratio  0.7126)  3d: 2.252808e-05 (ratio  0.9854)
   tau= 0.062500: 2p: 1.321058e-03 (ratio  0.7609)  3p: 4.266690e-04 (ratio  0.7465)  3d: 2.261655e-05 (ratio  0.9892)
   tau= 0.044194: 2p: 1.372015e-03 (ratio  0.7903)  3p: 4.443347e-04 (ratio  0.7774)  3d: 2.268259e-05 (ratio  0.9921)
   tau= 0.031250: 2p: 1.418010e-03 (ratio  0.8168)  3p: 4.603167e-04 (ratio  0.8054)  3d: 2.273184e-05 (ratio  0.9943)

=== T8: inequality checks ===
  E_1s(tau) >= -1/2 over 63 runs (all configs): violations = 0; min over runs of E_1s + 1/2 = 8.361e-04
  Rayleigh bound E_R(exact 1s/2p/3d) >= E_top(l) over 189 cases: violations = 0
   tau= 0.500000: l=0: E_R - E_top = 7.42e-04  l=1: E_R - E_top = 1.86e-06  l=2: E_R - E_top = 3.39e-09
   tau= 0.353553: l=0: E_R - E_top = 4.28e-04  l=1: E_R - E_top = 6.24e-07  l=2: E_R - E_top = 9.41e-10
   tau= 0.250000: l=0: E_R - E_top = 2.35e-04  l=1: E_R - E_top = 2.06e-07  l=2: E_R - E_top = 2.57e-10
   tau= 0.176777: l=0: E_R - E_top = 1.23e-04  l=1: E_R - E_top = 6.67e-08  l=2: E_R - E_top = 6.95e-11
   tau= 0.125000: l=0: E_R - E_top = 6.22e-05  l=1: E_R - E_top = 2.13e-08  l=2: E_R - E_top = 1.86e-11
   tau= 0.088388: l=0: E_R - E_top = 3.04e-05  l=1: E_R - E_top = 6.73e-09  l=2: E_R - E_top = 4.91e-12
   tau= 0.062500: l=0: E_R - E_top = 1.45e-05  l=1: E_R - E_top = 2.10e-09  l=2: E_R - E_top = 1.29e-12
   tau= 0.044194: l=0: E_R - E_top = 6.71e-06  l=1: E_R - E_top = 6.51e-10  l=2: E_R - E_top = 3.36e-13
   tau= 0.031250: l=0: E_R - E_top = 3.05e-06  l=1: E_R - E_top = 2.00e-10  l=2: E_R - E_top = 9.22e-14
```

`code/analyze_small.py`:

```python
"""
analyze_small.py -- merges the main study (REF, R=80, tau >= 1/32) with the
small-tau extension (XREF, R=40, tau < 1/32) for 1s, 2s, 2p, and repeats the
order analysis over tau in [1/256, 1/2] (factor 128).

Uncertainty of an XREF value: max(|XG12-XREF|, |XF128-XREF|, |XV48-XREF|) plus a
box term = max over the two overlap taus (1/16, 1/32) of |XREF - REF| (REF has
R=80).  XB30 (R=30) is printed to show box sensitivity but not used: R=30 is
too small for 2s at this precision, so |XB30-XREF| over-estimates the R=40 error.
Library versions: python 3.13.18, numpy 2.5.3, scipy 1.18.1
Run (from this directory):  python3 analyze_small.py
"""
import json
import numpy as np

main = [json.loads(l) for l in open("../out/spectrum.jsonl")]
small = [json.loads(l) for l in open("../out/spectrum_small.jsonl")]
M = {(r["config"], round(r["tau"], 12)): r for r in main}
S = {(r["config"], round(r["tau"], 12)): r for r in small}
STATES = [("1s", 0, 0, 1), ("2s", 0, 1, 2), ("2p", 1, 0, 2)]
Eex = {"1s": -0.5, "2s": -0.125, "2p": -0.125}

def E(rec, st):
    name, l, j, n = st
    assert rec["nodes"][str(l)][j] == n - l - 1
    return -np.log(rec["eig"][str(l)][j])/rec["tau"]

print("=== overlap: XREF (R=40, m=10) vs REF (R=80, m=14) ===")
box = {}
for st in STATES:
    d = [E(S[("XREF", round(t, 12))], st) - E(M[("REF", round(t, 12))], st) for t in (1/16, 1/32)]
    box[st[0]] = max(abs(x) for x in d)
    print(f"  {st[0]}: tau=1/16: {d[0]:+.2e}   tau=1/32: {d[1]:+.2e}")

taus_s = sorted({round(r["tau"], 12) for r in small if r["config"] == "XREF" and r["tau"] < 0.03}, reverse=True)
print("\n=== extension convergence: E(variant) - E(XREF) [hartree] ===")
U = {st[0]: [] for st in STATES}
for st in STATES:
    print(f" state {st[0]}:   tau      XG12       XF128      XV48       XB30(not used)")
    for t in taus_s:
        x = E(S[("XREF", t)], st)
        d = {v: E(S[(v, t)], st) - x for v in ("XG12", "XF128", "XV48", "XB30")}
        U[st[0]].append(max(abs(d["XG12"]), abs(d["XF128"]), abs(d["XV48"])) + box[st[0]])
        print(f"            {t:9.7f}  {d['XG12']:+.2e}  {d['XF128']:+.2e}  {d['XV48']:+.2e}  {d['XB30']:+.2e}")

# merged series
taus_m = sorted({round(r["tau"], 12) for r in main if r["config"] == "REF"}, reverse=True)
def u_main(t, st):
    x = E(M[("REF", t)], st)
    return max(abs(E(M[(v, t)], st) - x) for v in ("G12", "B70", "F128", "V48"))
T = np.array(taus_m + taus_s)
EE = {st[0]: np.array([E(M[("REF", t)], st) for t in taus_m] + [E(S[("XREF", t)], st) for t in taus_s]) for st in STATES}
UU = {st[0]: np.array([u_main(t, st) for t in taus_m] + U[st[0]]) for st in STATES}

print("\n=== merged table: E(tau), E - E_exact, uncertainty u ===")
print("   tau        " + "".join(f"{s[0]:>17s}{'E-Eex':>13s}{'u':>9s}" for s in STATES))
for i, t in enumerate(T):
    print(f" {t:10.7f} " + "".join(f"{EE[s[0]][i]:17.12f}{EE[s[0]][i]-Eex[s[0]]:13.5e}{UU[s[0]][i]:9.1e}" for s in STATES))

print("\n=== local exponents over the merged range (dE = E - E_exact; factor sqrt2 steps) ===")
q = {s[0]: EE[s[0]] - Eex[s[0]] for s in STATES}
q["2s-2p"] = EE["2s"] - EE["2p"]; UU["2s-2p"] = UU["2s"] + UU["2p"]
names = ["1s", "2s", "2p", "2s-2p"]
print("   tau(geo)   " + "".join(f"{n:>17s}" for n in names))
for i in range(len(T) - 1):
    L = np.log(T[i]/T[i + 1]); row = ""
    for n in names:
        p = np.log(q[n][i]/q[n][i + 1])/L
        dp = (UU[n][i]/abs(q[n][i]) + UU[n][i + 1]/abs(q[n][i + 1]))/L
        row += f"{p:9.4f}+-{dp:6.0e}"
    print(f"  {np.sqrt(T[i]*T[i+1]):9.7f} " + row)

print("\n=== comparison quantities over the merged range ===")
print("   tau          8^0*dE1s/t^1.5   8*dE2s/t^1.5    dE2p/t^2 / (1/576)")
for i, t in enumerate(T):
    print(f"  {t:10.7f}   {q['1s'][i]/t**1.5:12.6f}   {8*q['2s'][i]/t**1.5:12.6f}   {q['2p'][i]/t**2*576:12.6f}")

print("\n=== power-law fits dE = c tau^p on windows of 4 consecutive tau (unweighted, log-log) ===")
for n in names:
    out = []
    for i0 in range(len(T) - 3):
        sl = slice(i0, i0 + 4)
        A = np.vstack([np.ones(4), np.log(T[sl])]).T
        coef = np.linalg.lstsq(A, np.log(np.abs(q[n][sl])), rcond=None)[0]
        out.append(f"[{T[sl][0]:.3g},{T[sl][-1]:.3g}] p={coef[1]:.4f}")
    print(f" {n}: " + "; ".join(out))

print("\n=== descriptive model fits on the merged range (labelled models, not assumptions of the result) ===")
for n in ("1s", "2s"):
    y = q[n]      # round 2: unused weight array removed (audit F1.6)
    for label, cols in (("dE = a t^1.5 + b t^2 ln t + c t^2",
                         [T**1.5, T**2*np.log(T), T**2]),
                        ("dE = a t^1.5 + b t^2 + c t^2.5",
                         [T**1.5, T**2, T**2.5]),
                        ("dE = a t^1.5 ln(1/t) + b t^1.5 + c t^2",
                         [T**1.5*np.log(1/T), T**1.5, T**2])):
        for sel_name, sel in (("all 15 taus", slice(0, len(T))), ("tau <= 1/8 (11 taus)", T <= 0.125 + 1e-12)):
            A = np.vstack(cols).T[sel]; yy = y[sel]
            coef, res, *_ = np.linalg.lstsq(A, yy, rcond=None)
            r = yy - A @ coef
            print(f"  {n}: {label:42s} [{sel_name}]: coef = {', '.join(f'{c:+.5e}' for c in coef)};"
                  f" max|resid|/u = {np.max(np.abs(r)/UU[n][sel]):.1e}; max|resid|/dE = {np.max(np.abs(r/yy)):.1e}")
```

`out/analyze_small.out`:

```text
=== overlap: XREF (R=40, m=10) vs REF (R=80, m=14) ===
  1s: tau=1/16: +6.88e-15   tau=1/32: +1.40e-14
  2s: tau=1/16: +5.04e-13   tau=1/32: +5.24e-13
  2p: tau=1/16: +1.83e-13   tau=1/32: +1.98e-13

=== extension convergence: E(variant) - E(XREF) [hartree] ===
 state 1s:   tau      XG12       XF128      XV48       XB30(not used)
            0.0220971  -9.88e-15  +9.99e-15  -4.39e-12  +0.00e+00
            0.0156250  -1.41e-14  +0.00e+00  -6.37e-12  +0.00e+00
            0.0110485  +0.00e+00  +0.00e+00  -9.19e-12  +0.00e+00
            0.0078125  -5.66e-14  +0.00e+00  -1.32e-11  +0.00e+00
            0.0055243  +0.00e+00  +0.00e+00  -1.87e-11  +8.02e-14
            0.0039062  -5.67e-14  -5.67e-14  -2.67e-11  -5.67e-14
 state 2s:   tau      XG12       XF128      XV48       XB30(not used)
            0.0220971  +0.00e+00  +0.00e+00  -4.71e-12  +3.31e-09
            0.0156250  -1.42e-14  +0.00e+00  -6.72e-12  +3.34e-09
            0.0110485  +0.00e+00  +0.00e+00  -9.47e-12  +3.36e-09
            0.0078125  +0.00e+00  +0.00e+00  -1.35e-11  +3.39e-09
            0.0055243  -4.01e-14  +0.00e+00  -1.91e-11  +3.41e-09
            0.0039062  -5.68e-14  +5.68e-14  -2.70e-11  +3.43e-09
 state 2p:   tau      XG12       XF128      XV48       XB30(not used)
            0.0220971  +0.00e+00  +0.00e+00  -4.79e-12  +1.26e-09
            0.0156250  -1.42e-14  -1.42e-14  -6.75e-12  +1.28e-09
            0.0110485  -2.01e-14  +2.01e-14  -9.53e-12  +1.29e-09
            0.0078125  +0.00e+00  +0.00e+00  -1.35e-11  +1.30e-09
            0.0055243  +0.00e+00  +0.00e+00  -1.90e-11  +1.31e-09
            0.0039062  +0.00e+00  +0.00e+00  -2.69e-11  +1.32e-09

=== merged table: E(tau), E - E_exact, uncertainty u ===
   tau                       1s        E-Eex        u               2s        E-Eex        u               2p        E-Eex        u
  0.5000000   -0.478746265792  2.12537e-02  3.4e-13  -0.122489779604  2.51022e-03  2.0e-13  -0.124772052729  2.27947e-04  2.0e-13
  0.3535534   -0.485028195271  1.49718e-02  4.0e-13  -0.123220840710  1.77916e-03  2.8e-13  -0.124876094239  1.23906e-04  2.9e-13
  0.2500000   -0.489649821005  1.03502e-02  1.7e-13  -0.123762621754  1.23738e-03  4.0e-13  -0.124933330705  6.66693e-05  4.1e-13
  0.1767767   -0.492965887992  7.03411e-03  3.0e-13  -0.124154231588  8.45768e-04  5.7e-13  -0.124964446991  3.55530e-05  5.9e-13
  0.1250000   -0.495292262030  4.70774e-03  5.0e-13  -0.124430938178  5.69062e-04  8.1e-13  -0.124981189552  1.88104e-05  8.4e-13
  0.0883883   -0.496892009268  3.10799e-03  8.2e-13  -0.124622501521  3.77498e-04  1.2e-12  -0.124990117049  9.88295e-06  1.2e-12
  0.0625000   -0.497972864787  2.02714e-03  1.3e-12  -0.124752727694  2.47272e-04  1.6e-12  -0.124994839617  5.16038e-06  1.7e-12
  0.0441942   -0.498691932720  1.30807e-03  2.0e-12  -0.124839841511  1.60158e-04  2.3e-12  -0.124997320283  2.67972e-06  2.4e-12
  0.0312500   -0.499163886400  8.36114e-04  3.0e-12  -0.124897294528  1.02705e-04  3.3e-12  -0.124998615225  1.38477e-06  3.4e-12
  0.0220971   -0.499470008813  5.29991e-04  4.4e-12  -0.124934716340  6.52837e-05  5.2e-12  -0.124999287480  7.12520e-07  5.0e-12
  0.0156250   -0.499666525713  3.33474e-04  6.4e-12  -0.124958825738  4.11743e-05  7.2e-12  -0.124999634773  3.65227e-07  6.9e-12
  0.0110485   -0.499791542869  2.08457e-04  9.2e-12  -0.124974210095  2.57899e-05  1.0e-11  -0.124999813415  1.86585e-07  9.7e-12
  0.0078125   -0.499870444196  1.29556e-04  1.3e-11  -0.124983944554  1.60554e-05  1.4e-11  -0.124999904958  9.50424e-08  1.4e-11
  0.0055243   -0.499919893375  8.01066e-05  1.9e-11  -0.124990058565  9.94143e-06  2.0e-11  -0.124999951710  4.82900e-08  1.9e-11
  0.0039062   -0.499950693601  4.93064e-05  2.7e-11  -0.124993873685  6.12632e-06  2.8e-11  -0.124999975517  2.44830e-08  2.7e-11

=== local exponents over the merged range (dE = E - E_exact; factor sqrt2 steps) ===
   tau(geo)                  1s               2s               2p            2s-2p
  0.4204482    1.0109+- 1e-10   0.9932+- 7e-10   1.7589+- 9e-09   0.9268+- 1e-09
  0.2973018    1.0652+- 1e-10   1.0478+- 1e-09   1.7883+- 2e-08   0.9993+- 3e-09
  0.2102241    1.1144+- 2e-10   1.0979+- 3e-09   1.8141+- 7e-08   1.0620+- 6e-09
  0.1486509    1.1587+- 4e-10   1.1434+- 6e-09   1.8369+- 2e-07   1.1164+- 1e-08
  0.1051121    1.1981+- 1e-09   1.1842+- 1e-08   1.8570+- 5e-07   1.1638+- 3e-08
  0.0743254    1.2331+- 3e-09   1.2207+- 3e-08   1.8749+- 1e-06   1.2050+- 6e-08
  0.0525560    1.2640+- 6e-09   1.2532+- 6e-08   1.8908+- 4e-06   1.2410+- 1e-07
  0.0371627    1.2913+- 1e-08   1.2820+- 1e-07   1.9049+- 1e-05   1.2725+- 3e-07
  0.0262780    1.3155+- 3e-08   1.3074+- 3e-07   1.9173+- 3e-05   1.2999+- 6e-07
  0.0185814    1.3368+- 8e-08   1.3300+- 7e-07   1.9283+- 8e-05   1.3240+- 1e-06
  0.0131390    1.3556+- 2e-07   1.3499+- 2e-06   1.9379+- 2e-04   1.3451+- 3e-06
  0.0092907    1.3724+- 4e-07   1.3675+- 4e-06   1.9464+- 6e-04   1.3637+- 7e-06
  0.0065695    1.3872+- 1e-06   1.3831+- 8e-06   1.9537+- 2e-03   1.3800+- 2e-05
  0.0046453    1.4003+- 2e-06   1.3969+- 2e-05   1.9599+- 4e-03   1.3944+- 4e-05

=== comparison quantities over the merged range ===
   tau          8^0*dE1s/t^1.5   8*dE2s/t^1.5    dE2p/t^2 / (1/576)
   0.5000000       0.060115       0.056800       0.525191
   0.3535534       0.071218       0.067705       0.570958
   0.2500000       0.082801       0.079192       0.614424
   0.1767767       0.094639       0.091034       0.655313
   0.1250000       0.106524       0.103011       0.693428
   0.0883883       0.118273       0.114925       0.728650
   0.0625000       0.129737       0.126603       0.760929
   0.0441942       0.140793       0.137909       0.790281
   0.0312500       0.151353       0.148733       0.816773
   0.0220971       0.161349       0.158998       0.840523
   0.0156250       0.170739       0.168650       0.861679
   0.0110485       0.179498       0.177657       0.880417
   0.0078125       0.187617       0.186006       0.896933
   0.0055243       0.195099       0.193699       0.911442
   0.0039062       0.201959       0.200747       0.924200

=== power-law fits dE = c tau^p on windows of 4 consecutive tau (unweighted, log-log) ===
 1s: [0.5,0.177] p=1.0637; [0.354,0.125] p=1.1129; [0.25,0.0884] p=1.1572; [0.177,0.0625] p=1.1968; [0.125,0.0442] p=1.2319; [0.0884,0.0312] p=1.2629; [0.0625,0.0221] p=1.2904; [0.0442,0.0156] p=1.3146; [0.0312,0.011] p=1.3360; [0.0221,0.00781] p=1.3550; [0.0156,0.00552] p=1.3718; [0.011,0.00391] p=1.3867
 2s: [0.5,0.177] p=1.0465; [0.354,0.125] p=1.0965; [0.25,0.0884] p=1.1420; [0.177,0.0625] p=1.1829; [0.125,0.0442] p=1.2195; [0.0884,0.0312] p=1.2521; [0.0625,0.0221] p=1.2810; [0.0442,0.0156] p=1.3066; [0.0312,0.011] p=1.3292; [0.0221,0.00781] p=1.3492; [0.0156,0.00552] p=1.3669; [0.011,0.00391] p=1.3825
 2p: [0.5,0.177] p=1.7872; [0.354,0.125] p=1.8132; [0.25,0.0884] p=1.8361; [0.177,0.0625] p=1.8564; [0.125,0.0442] p=1.8743; [0.0884,0.0312] p=1.8903; [0.0625,0.0221] p=1.9044; [0.0442,0.0156] p=1.9169; [0.0312,0.011] p=1.9279; [0.0221,0.00781] p=1.9376; [0.0156,0.00552] p=1.9460; [0.011,0.00391] p=1.9534
 2s-2p: [0.5,0.177] p=0.9964; [0.354,0.125] p=1.0595; [0.25,0.0884] p=1.1143; [0.177,0.0625] p=1.1620; [0.125,0.0442] p=1.2035; [0.0884,0.0312] p=1.2397; [0.0625,0.0221] p=1.2713; [0.0442,0.0156] p=1.2989; [0.0312,0.011] p=1.3231; [0.0221,0.00781] p=1.3443; [0.0156,0.00552] p=1.3630; [0.011,0.00391] p=1.3794

=== descriptive model fits on the merged range (labelled models, not assumptions of the result) ===
  1s: dE = a t^1.5 + b t^2 ln t + c t^2          [all 15 taus]: coef = +2.28255e-01, +7.64585e-02, -1.84768e-01; max|resid|/u = 5.6e+07; max|resid|/dE = 5.8e-02
  1s: dE = a t^1.5 + b t^2 ln t + c t^2          [tau <= 1/8 (11 taus)]: coef = +2.46854e-01, +1.03084e-01, -1.82540e-01; max|resid|/u = 1.2e+06; max|resid|/dE = 1.1e-02
  1s: dE = a t^1.5 + b t^2 + c t^2.5             [all 15 taus]: coef = +1.90926e-01, -2.90275e-01, +1.48954e-01; max|resid|/u = 1.7e+08; max|resid|/dE = 1.4e-01
  1s: dE = a t^1.5 + b t^2 + c t^2.5             [tau <= 1/8 (11 taus)]: coef = +2.21716e-01, -4.67894e-01, +4.02017e-01; max|resid|/u = 4.1e+06; max|resid|/dE = 3.9e-02
  1s: dE = a t^1.5 ln(1/t) + b t^1.5 + c t^2     [all 15 taus]: coef = +3.63586e-02, +2.62742e-02, +1.21878e-02; max|resid|/u = 5.8e+07; max|resid|/dE = 1.3e-01
  1s: dE = a t^1.5 ln(1/t) + b t^1.5 + c t^2     [tau <= 1/8 (11 taus)]: coef = +2.45810e-02, +7.63988e-02, -5.94170e-02; max|resid|/u = 3.0e+06; max|resid|/dE = 3.5e-02
  2s: dE = a t^1.5 + b t^2 ln t + c t^2          [all 15 taus]: coef = +2.84419e-02, +9.93480e-03, -2.32927e-02; max|resid|/u = 9.7e+06; max|resid|/dE = 6.2e-02
  2s: dE = a t^1.5 + b t^2 ln t + c t^2          [tau <= 1/8 (11 taus)]: coef = +3.09333e-02, +1.34829e-02, -2.30337e-02; max|resid|/u = 1.1e+05; max|resid|/dE = 1.1e-02
  2s: dE = a t^1.5 + b t^2 + c t^2.5             [all 15 taus]: coef = +2.35893e-02, -3.69943e-02, +1.93480e-02; max|resid|/u = 2.2e+07; max|resid|/dE = 1.5e-01
  2s: dE = a t^1.5 + b t^2 + c t^2.5             [tau <= 1/8 (11 taus)]: coef = +2.76462e-02, -6.03625e-02, +5.25920e-02; max|resid|/u = 3.8e+05; max|resid|/dE = 4.0e-02
  2s: dE = a t^1.5 ln(1/t) + b t^1.5 + c t^2     [all 15 taus]: coef = +4.72630e-03, +2.19071e-03, +2.30620e-03; max|resid|/u = 9.6e+06; max|resid|/dE = 1.4e-01
  2s: dE = a t^1.5 ln(1/t) + b t^1.5 + c t^2     [tau <= 1/8 (11 taus)]: coef = +3.21426e-03, +8.64231e-03, -6.93564e-03; max|resid|/u = 2.9e+05; max|resid|/dE = 3.7e-02
```

`code/analyze_extrap.py`:

```python
"""
analyze_extrap.py -- exact-free extrapolations for part (c).

Data: REF (main, tau = 2^{-1}...2^{-5} in sqrt2 steps) for all six states; for
1s, 2s, 2p additionally XREF (tau down to 2^{-8}).  Log-equally spaced taus,
ratio sqrt2.

(1) Aitken Delta^2 on E(tau_k):  E0_k = E_k - (E_k - E_{k-1})^2 / ((E_k - E_{k-1}) - (E_{k-1} - E_{k-2})).
    Exact for E = E0 + c tau^p with constant p; with a drifting effective p it is biased,
    and the bias shows up as drift of E0_k with k.  The exact E_n is used only
    AFTER the fact, to report E0_k - E_n.
(2) Aitken Delta^2 on the local-exponent sequence p_k (from dE = E - E_exact):
    p_inf_k = p_k - (p_k - p_{k-1})^2/((p_k - p_{k-1}) - (p_{k-1} - p_{k-2})).
    This assumes the increments of p_k decay geometrically; the printed increment
    ratios r_k = (p_k - p_{k-1})/(p_{k-1} - p_{k-2}) show whether they do.
(3) The same Aitken procedure on exact-free exponents from triples of E.
Uncertainties: each E carries u (from analyze*.py logic); every printed quantity is
recomputed under the 2^3 or 2^5 sign combinations of +-u on its inputs and the max
deviation is reported as 'spread' (a worst-case propagation).
Library versions: python 3.13.18, numpy 2.5.3
Run (from this directory):  python3 analyze_extrap.py
"""
import json, itertools
import numpy as np

main = [json.loads(l) for l in open("../out/spectrum.jsonl")]
small = [json.loads(l) for l in open("../out/spectrum_small.jsonl")]
M = {(r["config"], round(r["tau"], 12)): r for r in main}
S = {(r["config"], round(r["tau"], 12)): r for r in small}
ST = {"1s": (0, 0, 1), "2s": (0, 1, 2), "3s": (0, 2, 3), "2p": (1, 0, 2), "3p": (1, 1, 3), "3d": (2, 0, 3)}

def E(rec, name):
    l, j, n = ST[name]
    assert rec["nodes"][str(l)][j] == n - l - 1
    return -np.log(rec["eig"][str(l)][j])/rec["tau"]

taus_m = sorted({round(r["tau"], 12) for r in main if r["config"] == "REF"}, reverse=True)
taus_s = sorted({round(r["tau"], 12) for r in small if r["config"] == "XREF" and r["tau"] < 0.03}, reverse=True)

def series(name):
    t = list(taus_m); e = [E(M[("REF", x)], name) for x in taus_m]
    u = [max(abs(E(M[(v, x)], name) - E(M[("REF", x)], name)) for v in ("G12", "B70", "F128", "V48")) for x in taus_m]
    if name in ("1s", "2s", "2p"):
        box = max(abs(E(S[("XREF", round(x, 12))], name) - E(M[("REF", round(x, 12))], name)) for x in (1/16, 1/32))
        for x in taus_s:
            t.append(x); e.append(E(S[("XREF", x)], name))
            u.append(max(abs(E(S[(v, x)], name) - E(S[("XREF", x)], name)) for v in ("XG12", "XF128", "XV48")) + box)
    return np.array(t), np.array(e), np.array(u)

def aitken(a0, a1, a2):
    d1 = a1 - a0; d2 = a2 - a1
    return a2 - d2*d2/(d2 - d1)

def spread(f, vals, us):
    base = f(*vals); dev = 0.0
    for signs in itertools.product((-1, 1), repeat=len(vals)):
        dev = max(dev, abs(f(*[v + s*w for v, s, w in zip(vals, signs, us)]) - base))
    return base, dev

Eex = {k: -1/(2*v[2]**2) for k, v in ST.items()}
L = np.log(np.sqrt(2))

print("=== (1) Aitken extrapolation of E(tau) to tau -> 0 (exact value not used in the estimate) ===")
for name in ST:
    t, e, u = series(name)
    print(f" {name}:")
    for k in range(max(2, len(t) - 5), len(t)):
        E0, sp = spread(aitken, [e[k - 2], e[k - 1], e[k]], [u[k - 2], u[k - 1], u[k]])
        print(f"    triple ending tau={t[k]:.7f}: E0 = {E0:.12f} +- {sp:.1e}   E0 - E_n = {E0 - Eex[name]:+.3e}"
              f"   (raw E(tau) - E_n = {e[k] - Eex[name]:+.3e})")

def pk(dE0, dE1):
    return np.log(dE0/dE1)/L

print("\n=== (2) local exponents p_k (from E - E_exact), increment ratios, Aitken limits ===")
for name in list(ST) + ["2s-2p", "3s-3p", "3p-3d"]:
    if "-" in name:
        a, b = name.split("-")
        ta, ea, ua = series(a); tb, eb, ub = series(b)
        n = min(len(ta), len(tb)); t = ta[:n]; dE = ea[:n] - eb[:n]; u = ua[:n] + ub[:n]
    else:
        t, e, u = series(name); dE = e - Eex[name]
    p = np.array([pk(dE[i], dE[i + 1]) for i in range(len(t) - 1)])
    tm = np.sqrt(t[:-1]*t[1:])
    print(f" {name}: last p_k = {p[-1]:.4f} at tau~{tm[-1]:.5f}")
    for k in range(max(2, len(p) - 5), len(p)):
        r = (p[k] - p[k - 1])/(p[k - 1] - p[k - 2])
        f = lambda a, b, c, d: aitken(pk(a, b), pk(b, c), pk(c, d))
        pinf, sp = spread(f, [dE[k - 2], dE[k - 1], dE[k], dE[k + 1]], [u[k - 2], u[k - 1], u[k], u[k + 1]])
        print(f"    p_k at tau~{tm[k]:.5f}: {p[k]:.4f}; increment ratio r = {r:.3f}; Aitken p_inf = {pinf:.4f} +- {sp:.1e}")

print("\n=== (3) exact-free exponents from triples, and their Aitken limits ===")
for name in ST:
    t, e, u = series(name)
    q = lambda a, b, c: np.log((a - b)/(b - c))/L
    pf = np.array([q(e[i], e[i + 1], e[i + 2]) for i in range(len(t) - 2)])
    print(f" {name}: last exact-free p = {pf[-1]:.4f} (middle tau {t[-2]:.5f})")
    for k in range(max(2, len(pf) - 4), len(pf)):
        f = lambda a, b, c, d, g: aitken(q(a, b, c), q(b, c, d), q(c, d, g))
        pinf, sp = spread(f, list(e[k - 2:k + 3]), list(u[k - 2:k + 3]))
        print(f"    Aitken limit of exact-free p ending at middle tau {t[k+1]:.5f}: {pinf:.4f} +- {sp:.1e}")

print("\n=== (4) coefficient sequences and their Aitken limits ===")
for name, pw, ref in (("1s", 1.5, None), ("2s", 1.5, None), ("3s", 1.5, None),
                      ("2p", 2.0, 1/24/24), ("3p", 2.0, (10/729)/24), ("3d", 2.0, (2/3645)/24)):
    t, e, u = series(name); n3 = ST[name][2]**3
    c = (e - Eex[name])/t**pw
    k = len(c) - 1
    lim = aitken(c[k - 2], c[k - 1], c[k])
    extra = f"; <r^-4>/24 = {ref:.6e}; Aitken/ref = {lim/ref:.4f}" if ref else f"; n^3*limit = {n3*lim:.4f}"
    print(f" {name}: (E-E_n)/tau^{pw} last three = {c[k-2]:.6e}, {c[k-1]:.6e}, {c[k]:.6e}; Aitken limit = {lim:.6e}{extra}")
    drift = [aitken(c[j - 2], c[j - 1], c[j]) for j in range(k - 3, k + 1)]
    norm = ref if ref else 1.0/n3
    print(f"      drift of Aitken limits over the last four triples (in units of {'<r^-4>/24' if ref else '1/n^3'}): "
          + ", ".join(f"{d/norm:.4f}" for d in drift))
```

`out/analyze_extrap.out`:

```text
=== (1) Aitken extrapolation of E(tau) to tau -> 0 (exact value not used in the estimate) ===
 1s:
    triple ending tau=0.0156250: E0 = -0.500018870147 +- 1.0e-10   E0 - E_n = -1.887e-05   (raw E(tau) - E_n = +3.335e-04)
    triple ending tau=0.0110485: E0 = -0.500010135103 +- 1.4e-10   E0 - E_n = -1.014e-05   (raw E(tau) - E_n = +2.085e-04)
    triple ending tau=0.0078125: E0 = -0.500005439487 +- 2.0e-10   E0 - E_n = -5.439e-06   (raw E(tau) - E_n = +1.296e-04)
    triple ending tau=0.0055243: E0 = -0.500002916903 +- 2.8e-10   E0 - E_n = -2.917e-06   (raw E(tau) - E_n = +8.011e-05)
    triple ending tau=0.0039062: E0 = -0.500001562614 +- 3.9e-10   E0 - E_n = -1.563e-06   (raw E(tau) - E_n = +4.931e-05)
 2s:
    triple ending tau=0.0156250: E0 = -0.125002488964 +- 1.2e-10   E0 - E_n = -2.489e-06   (raw E(tau) - E_n = +4.117e-05)
    triple ending tau=0.0110485: E0 = -0.125001336440 +- 1.6e-10   E0 - E_n = -1.336e-06   (raw E(tau) - E_n = +2.579e-05)
    triple ending tau=0.0078125: E0 = -0.125000716482 +- 2.2e-10   E0 - E_n = -7.165e-07   (raw E(tau) - E_n = +1.606e-05)
    triple ending tau=0.0055243: E0 = -0.125000383570 +- 3.0e-10   E0 - E_n = -3.836e-07   (raw E(tau) - E_n = +9.941e-06)
    triple ending tau=0.0039062: E0 = -0.125000205058 +- 4.1e-10   E0 - E_n = -2.051e-07   (raw E(tau) - E_n = +6.126e-06)
 3s:
    triple ending tau=0.1250000: E0 = -0.055584343724 +- 2.2e-11   E0 - E_n = -2.879e-05   (raw E(tau) - E_n = +1.677e-04)
    triple ending tau=0.0883883: E0 = -0.055571418064 +- 2.8e-11   E0 - E_n = -1.586e-05   (raw E(tau) - E_n = +1.113e-04)
    triple ending tau=0.0625000: E0 = -0.055564234308 +- 3.6e-11   E0 - E_n = -8.679e-06   (raw E(tau) - E_n = +7.297e-05)
    triple ending tau=0.0441942: E0 = -0.055560276793 +- 4.7e-11   E0 - E_n = -4.721e-06   (raw E(tau) - E_n = +4.729e-05)
    triple ending tau=0.0312500: E0 = -0.055558112450 +- 6.2e-11   E0 - E_n = -2.557e-06   (raw E(tau) - E_n = +3.034e-05)
 2p:
    triple ending tau=0.0156250: E0 = -0.125000005932 +- 5.6e-11   E0 - E_n = -5.932e-09   (raw E(tau) - E_n = +3.652e-07)
    triple ending tau=0.0110485: E0 = -0.125000002641 +- 7.7e-11   E0 - E_n = -2.641e-09   (raw E(tau) - E_n = +1.866e-07)
    triple ending tau=0.0078125: E0 = -0.125000001168 +- 1.1e-10   E0 - E_n = -1.168e-09   (raw E(tau) - E_n = +9.504e-08)
    triple ending tau=0.0055243: E0 = -0.125000000511 +- 1.5e-10   E0 - E_n = -5.112e-10   (raw E(tau) - E_n = +4.829e-08)
    triple ending tau=0.0039062: E0 = -0.125000000218 +- 2.1e-10   E0 - E_n = -2.180e-10   (raw E(tau) - E_n = +2.448e-08)
 3p:
    triple ending tau=0.1250000: E0 = -0.055555793423 +- 7.6e-12   E0 - E_n = -2.379e-07   (raw E(tau) - E_n = +6.035e-06)
    triple ending tau=0.0883883: E0 = -0.055555664957 +- 1.1e-11   E0 - E_n = -1.094e-07   (raw E(tau) - E_n = +3.182e-06)
    triple ending tau=0.0625000: E0 = -0.055555605630 +- 1.5e-11   E0 - E_n = -5.007e-08   (raw E(tau) - E_n = +1.667e-06)
    triple ending tau=0.0441942: E0 = -0.055555578360 +- 2.0e-11   E0 - E_n = -2.280e-08   (raw E(tau) - E_n = +8.678e-07)
    triple ending tau=0.0312500: E0 = -0.055555565886 +- 2.8e-11   E0 - E_n = -1.033e-08   (raw E(tau) - E_n = +4.495e-07)
 3d:
    triple ending tau=0.1250000: E0 = -0.055555558809 +- 6.4e-12   E0 - E_n = -3.254e-09   (raw E(tau) - E_n = +3.502e-07)
    triple ending tau=0.0883883: E0 = -0.055555556803 +- 9.0e-12   E0 - E_n = -1.247e-09   (raw E(tau) - E_n = +1.760e-07)
    triple ending tau=0.0625000: E0 = -0.055555556031 +- 1.3e-11   E0 - E_n = -4.752e-10   (raw E(tau) - E_n = +8.835e-08)
    triple ending tau=0.0441942: E0 = -0.055555555735 +- 1.8e-11   E0 - E_n = -1.795e-10   (raw E(tau) - E_n = +4.430e-08)
    triple ending tau=0.0312500: E0 = -0.055555555622 +- 2.5e-11   E0 - E_n = -6.677e-11   (raw E(tau) - E_n = +2.220e-08)

=== (2) local exponents p_k (from E - E_exact), increment ratios, Aitken limits ===
 1s: last p_k = 1.4003 at tau~0.00465
    p_k at tau~0.01858: 1.3368; increment ratio r = 0.884; Aitken p_inf = 1.4989 +- 1.1e-05
    p_k at tau~0.01314: 1.3556; increment ratio r = 0.885; Aitken p_inf = 1.5003 +- 2.6e-05
    p_k at tau~0.00929: 1.3724; increment ratio r = 0.886; Aitken p_inf = 1.5016 +- 6.2e-05
    p_k at tau~0.00657: 1.3872; increment ratio r = 0.886; Aitken p_inf = 1.5026 +- 1.4e-04
    p_k at tau~0.00465: 1.4003; increment ratio r = 0.887; Aitken p_inf = 1.5034 +- 3.4e-04
 2s: last p_k = 1.3969 at tau~0.00465
    p_k at tau~0.01858: 1.3300; increment ratio r = 0.884; Aitken p_inf = 1.5022 +- 1.1e-04
    p_k at tau~0.01314: 1.3499; increment ratio r = 0.884; Aitken p_inf = 1.5021 +- 2.4e-04
    p_k at tau~0.00929: 1.3675; increment ratio r = 0.885; Aitken p_inf = 1.5024 +- 5.3e-04
    p_k at tau~0.00657: 1.3831; increment ratio r = 0.885; Aitken p_inf = 1.5028 +- 1.2e-03
    p_k at tau~0.00465: 1.3969; increment ratio r = 0.885; Aitken p_inf = 1.5032 +- 2.8e-03
 3s: last p_k = 1.2805 at tau~0.03716
    p_k at tau~0.14865: 1.1413; increment ratio r = 0.909; Aitken p_inf = 1.5934 +- 5.2e-06
    p_k at tau~0.10511: 1.1823; increment ratio r = 0.901; Aitken p_inf = 1.5539 +- 9.3e-06
    p_k at tau~0.07433: 1.2189; increment ratio r = 0.895; Aitken p_inf = 1.5301 +- 1.7e-05
    p_k at tau~0.05256: 1.2516; increment ratio r = 0.890; Aitken p_inf = 1.5163 +- 3.5e-05
    p_k at tau~0.03716: 1.2805; increment ratio r = 0.887; Aitken p_inf = 1.5087 +- 7.2e-05
 2p: last p_k = 1.9599 at tau~0.00465
    p_k at tau~0.01858: 1.9283; increment ratio r = 0.882; Aitken p_inf = 2.0107 +- 1.0e-02
    p_k at tau~0.01314: 1.9379; increment ratio r = 0.879; Aitken p_inf = 2.0083 +- 3.5e-02
    p_k at tau~0.00929: 1.9464; increment ratio r = 0.875; Aitken p_inf = 2.0055 +- 5.0e-01
    p_k at tau~0.00657: 1.9537; increment ratio r = 0.867; Aitken p_inf = 2.0014 +- 1.6e-01
    p_k at tau~0.00465: 1.9599; increment ratio r = 0.846; Aitken p_inf = 1.9939 +- 2.7e+00
 3p: last p_k = 1.8980 at tau~0.03716
    p_k at tau~0.14865: 1.8253; increment ratio r = 0.891; Aitken p_inf = 2.0233 +- 8.4e-05
    p_k at tau~0.10511: 1.8468; increment ratio r = 0.891; Aitken p_inf = 2.0225 +- 2.2e-04
    p_k at tau~0.07433: 1.8659; increment ratio r = 0.890; Aitken p_inf = 2.0211 +- 5.9e-04
    p_k at tau~0.05256: 1.8829; increment ratio r = 0.889; Aitken p_inf = 2.0191 +- 1.6e-03
    p_k at tau~0.03716: 1.8980; increment ratio r = 0.887; Aitken p_inf = 2.0166 +- 4.2e-03
 3d: last p_k = 1.9937 at tau~0.03716
    p_k at tau~0.14865: 1.9798; increment ratio r = 0.770; Aitken p_inf = 2.0018 +- 2.9e-04
    p_k at tau~0.10511: 1.9849; increment ratio r = 0.767; Aitken p_inf = 2.0014 +- 8.2e-04
    p_k at tau~0.07433: 1.9887; increment ratio r = 0.762; Aitken p_inf = 2.0010 +- 2.4e-03
    p_k at tau~0.05256: 1.9916; increment ratio r = 0.756; Aitken p_inf = 2.0005 +- 9.7e-03
    p_k at tau~0.03716: 1.9937; increment ratio r = 0.744; Aitken p_inf = 2.0000 +- 4.6e-01
 2s-2p: last p_k = 1.3944 at tau~0.00465
    p_k at tau~0.01858: 1.3240; increment ratio r = 0.876; Aitken p_inf = 1.4938 +- 1.8e-04
    p_k at tau~0.01314: 1.3451; increment ratio r = 0.877; Aitken p_inf = 1.4961 +- 4.2e-04
    p_k at tau~0.00929: 1.3637; increment ratio r = 0.879; Aitken p_inf = 1.4980 +- 9.6e-04
    p_k at tau~0.00657: 1.3800; increment ratio r = 0.880; Aitken p_inf = 1.4996 +- 2.2e-03
    p_k at tau~0.00465: 1.3944; increment ratio r = 0.881; Aitken p_inf = 1.5008 +- 5.3e-03
 3s-3p: last p_k = 1.2701 at tau~0.03716
    p_k at tau~0.14865: 1.1124; increment ratio r = 0.868; Aitken p_inf = 1.4743 +- 5.1e-06
    p_k at tau~0.10511: 1.1602; increment ratio r = 0.871; Aitken p_inf = 1.4821 +- 1.1e-05
    p_k at tau~0.07433: 1.2019; increment ratio r = 0.872; Aitken p_inf = 1.4857 +- 2.4e-05
    p_k at tau~0.05256: 1.2383; increment ratio r = 0.873; Aitken p_inf = 1.4879 +- 5.3e-05
    p_k at tau~0.03716: 1.2701; increment ratio r = 0.874; Aitken p_inf = 1.4900 +- 1.2e-04
 3p-3d: last p_k = 1.8930 at tau~0.03716
    p_k at tau~0.14865: 1.8155; increment ratio r = 0.887; Aitken p_inf = 2.0196 +- 1.7e-04
    p_k at tau~0.10511: 1.8385; increment ratio r = 0.887; Aitken p_inf = 2.0197 +- 4.4e-04
    p_k at tau~0.07433: 1.8589; increment ratio r = 0.887; Aitken p_inf = 2.0191 +- 1.2e-03
    p_k at tau~0.05256: 1.8770; increment ratio r = 0.886; Aitken p_inf = 2.0177 +- 3.2e-03
    p_k at tau~0.03716: 1.8930; increment ratio r = 0.885; Aitken p_inf = 2.0157 +- 8.7e-03

=== (3) exact-free exponents from triples, and their Aitken limits ===
 1s: last exact-free p = 1.3660 (middle tau 0.00552)
    Aitken limit of exact-free p ending at middle tau 0.01562: 1.4901 +- 6.5e-05
    Aitken limit of exact-free p ending at middle tau 0.01105: 1.4932 +- 1.5e-04
    Aitken limit of exact-free p ending at middle tau 0.00781: 1.4961 +- 3.6e-04
    Aitken limit of exact-free p ending at middle tau 0.00552: 1.4986 +- 8.4e-04
 2s: last exact-free p = 1.3608 (middle tau 0.00552)
    Aitken limit of exact-free p ending at middle tau 0.01562: 1.4946 +- 6.2e-04
    Aitken limit of exact-free p ending at middle tau 0.01105: 1.4958 +- 1.4e-03
    Aitken limit of exact-free p ending at middle tau 0.00781: 1.4974 +- 3.1e-03
    Aitken limit of exact-free p ending at middle tau 0.00552: 1.4990 +- 7.3e-03
 3s: last exact-free p = 1.1990 (middle tau 0.04419)
    Aitken limit of exact-free p ending at middle tau 0.12500: 1.5912 +- 3.2e-05
    Aitken limit of exact-free p ending at middle tau 0.08839: 1.5482 +- 5.6e-05
    Aitken limit of exact-free p ending at middle tau 0.06250: 1.5220 +- 1.1e-04
    Aitken limit of exact-free p ending at middle tau 0.04419: 1.5072 +- 2.1e-04
 2p: last exact-free p = 1.9473 (middle tau 0.00552)
    Aitken limit of exact-free p ending at middle tau 0.01562: 2.0124 +- 8.2e-02
    Aitken limit of exact-free p ending at middle tau 0.01105: 2.0107 +- 1.9e+00
    Aitken limit of exact-free p ending at middle tau 0.00781: 2.0098 +- 7.9e-01
    Aitken limit of exact-free p ending at middle tau 0.00552: 2.0112 +- 1.5e-01
 3p: last exact-free p = 1.8666 (middle tau 0.04419)
    Aitken limit of exact-free p ending at middle tau 0.12500: 2.0191 +- 4.0e-04
    Aitken limit of exact-free p ending at middle tau 0.08839: 2.0201 +- 1.1e-03
    Aitken limit of exact-free p ending at middle tau 0.06250: 2.0204 +- 2.9e-03
    Aitken limit of exact-free p ending at middle tau 0.04419: 2.0196 +- 8.0e-03
 3d: last exact-free p = 1.9894 (middle tau 0.04419)
    Aitken limit of exact-free p ending at middle tau 0.12500: 2.0020 +- 1.5e-03
    Aitken limit of exact-free p ending at middle tau 0.08839: 2.0017 +- 4.5e-03
    Aitken limit of exact-free p ending at middle tau 0.06250: 2.0014 +- 2.0e-02
    Aitken limit of exact-free p ending at middle tau 0.04419: 2.0011 +- 1.1e-01

=== (4) coefficient sequences and their Aitken limits ===
 1s: (E-E_n)/tau^1.5 last three = 1.876168e-01, 1.950994e-01, 2.019590e-01; Aitken limit = 2.775003e-01; n^3*limit = 0.2775
      drift of Aitken limits over the last four triples (in units of 1/n^3): 0.3011, 0.2906, 0.2831, 0.2775
 2s: (E-E_n)/tau^1.5 last three = 2.325077e-02, 2.421233e-02, 2.509339e-02; Aitken limit = 3.473679e-02; n^3*limit = 0.2779
      drift of Aitken limits over the last four triples (in units of 1/n^3): 0.3035, 0.2920, 0.2838, 0.2779
 3s: (E-E_n)/tau^1.5 last three = 4.670263e-03, 5.090201e-03, 5.492515e-03; Aitken limit = 1.467548e-02; n^3*limit = 0.3962
      drift of Aitken limits over the last four triples (in units of 1/n^3): 2.9526, 0.7395, 0.4894, 0.3962
 2p: (E-E_n)/tau^2.0 last three = 1.557175e-03, 1.582365e-03, 1.604515e-03; Aitken limit = 1.765843e-03; <r^-4>/24 = 1.736111e-03; Aitken/ref = 1.0171
      drift of Aitken limits over the last four triples (in units of <r^-4>/24): 1.0256, 1.0197, 1.0164, 1.0171
 3p: (E-E_n)/tau^2.0 last three = 4.266690e-04, 4.443347e-04, 4.603167e-04; Aitken limit = 6.120205e-04; <r^-4>/24 = 5.715592e-04; Aitken/ref = 1.0708
      drift of Aitken limits over the last four triples (in units of <r^-4>/24): 1.1886, 1.1346, 1.0972, 1.0708
 3d: (E-E_n)/tau^2.0 last three = 2.261655e-05, 2.268259e-05, 2.273184e-05; Aitken limit = 2.287632e-05; <r^-4>/24 = 2.286237e-05; Aitken/ref = 1.0006
      drift of Aitken limits over the last four triples (in units of <r^-4>/24): 1.0013, 1.0009, 1.0006, 1.0006
```

`code/make_tables.py`:

```python
"""
make_tables.py -- prints the markdown result tables of §3.4 of the answer directly
from ../out/spectrum.jsonl and ../out/spectrum_small.jsonl (no hand transcription).
Uncertainty Upsilon (eq. (C9) of the answer): as in analyze.py / analyze_small.py.
Round 2: docstring section reference corrected (§3.4, was §5); captions and
headers put in LaTeX math (audit F1.6); numerical content unchanged.
Library versions: python 3.13.18, numpy 2.5.3
Run (from this directory):  python3 make_tables.py
"""
import json
import numpy as np

main = [json.loads(l) for l in open("../out/spectrum.jsonl")]
small = [json.loads(l) for l in open("../out/spectrum_small.jsonl")]
M = {(r["config"], round(r["tau"], 12)): r for r in main}
S = {(r["config"], round(r["tau"], 12)): r for r in small}
ST = [("1s", 0, 0, 1), ("2s", 0, 1, 2), ("3s", 0, 2, 3), ("2p", 1, 0, 2), ("3p", 1, 1, 3), ("3d", 2, 0, 3)]

def E(rec, st):
    name, l, j, n = st
    assert rec["nodes"][str(l)][j] == n - l - 1
    return -np.log(rec["eig"][str(l)][j])/rec["tau"]

taus = sorted({round(r["tau"], 12) for r in main if r["config"] == "REF"}, reverse=True)
def u(t, st):
    x = E(M[("REF", t)], st)
    return max(abs(E(M[(v, t)], st) - x) for v in ("G12", "B70", "F128", "V48"))

print("Table 1. $E_{nl}(\\tau)$ in hartree (REF: $R = 80$, $n_{\\mathrm{pan}} = 14$, $n_\\varphi = 192$, $n_v = 64$); "
      "$\\Upsilon$ is the largest numerical uncertainty (C9) over the six states.\n")
print("| $\\tau$ | " + " | ".join(s[0] for s in ST) + " | $\\Upsilon$ |")
print("|---|" + "---|"*7)
for t in taus:
    print(f"| {t:.6f} | " + " | ".join(f"{E(M[('REF', t)], s):.12f}" for s in ST) +
          f" | {max(u(t, s) for s in ST):.0e} |")
print("| exact | " + " | ".join(f"{-1/(2*s[3]**2):.12f}" for s in ST) + " | |")

print("\nTable 2. $E_{nl}(\\tau) - E_n$ in hartree.\n")
print("| $\\tau$ | " + " | ".join(s[0] for s in ST) + " |")
print("|---|" + "---|"*6)
for t in taus:
    print(f"| {t:.6f} | " + " | ".join(f"{E(M[('REF', t)], s) + 1/(2*s[3]**2):.6e}" for s in ST) + " |")

print("\nTable 3. Splittings in hartree (exact value $0$).\n")
print("| $\\tau$ | $E_{2s} - E_{2p}$ | $E_{3s} - E_{3p}$ | $E_{3p} - E_{3d}$ |")
print("|---|---|---|---|")
for t in taus:
    e = {s[0]: E(M[("REF", t)], s) for s in ST}
    print(f"| {t:.6f} | {e['2s']-e['2p']:.6e} | {e['3s']-e['3p']:.6e} | {e['3p']-e['3d']:.6e} |")

print("\nTable 4. Extension (XREF: $R = 40$, $n_{\\mathrm{pan}} = 10$, $n_\\varphi = 192$, $n_v = 64$), 1s, 2s, 2p only.\n")
box = {s[0]: max(abs(E(S[("XREF", round(x, 12))], s) - E(M[("REF", round(x, 12))], s)) for x in (1/16, 1/32))
       for s in ST if s[0] in ("1s", "2s", "2p")}
ts = sorted({round(r["tau"], 12) for r in small if r["config"] == "XREF" and r["tau"] < 0.03}, reverse=True)
print("| $\\tau$ | $E_{1s}$ | $E_{1s} - E_1$ | $E_{2s}$ | $E_{2s} - E_2$ | $E_{2p}$ | $E_{2p} - E_2$ | $\\Upsilon$ |")
print("|---|---|---|---|---|---|---|---|")
for t in ts:
    cells = []; uu = 0
    for s in ST:
        if s[0] not in ("1s", "2s", "2p"):
            continue
        x = E(S[("XREF", t)], s)
        uu = max(uu, max(abs(E(S[(v, t)], s) - x) for v in ("XG12", "XF128", "XV48")) + box[s[0]])
        cells += [f"{x:.12f}", f"{x + 1/(2*s[3]**2):.6e}"]
    print(f"| {t:.7f} | " + " | ".join(cells) + f" | {uu:.0e} |")

# ---------------------------------------------------------------- Table 5
VAR = ["G10", "G12", "B60", "B70", "F128", "V48"]
print("\nTable 5. Convergence: maximum over the nine values of $\\tau$ of $\\vert E^{\\mathrm{variant}} - E^{\\mathrm{REF}}\\vert$ in hartree.\n")
print("| state | " + " | ".join(VAR) + " |")
print("|---|" + "---|"*6)
for s in ST:
    row = []
    for v in VAR:
        row.append(f"{max(abs(E(M[(v, t)], s) - E(M[('REF', t)], s)) for t in taus):.1e}")
    print(f"| {s[0]} | " + " | ".join(row) + " |")
print("\n| state (extension) | XG12 | XF128 | XV48 | XB30 (not used) | XREF $-$ REF at $\\tau = 1/16, 1/32$ |")
print("|---|---|---|---|---|---|")
for s in ST:
    if s[0] not in ("1s", "2s", "2p"):
        continue
    row = [f"{max(abs(E(S[(v, t)], s) - E(S[('XREF', t)], s)) for t in ts):.1e}" for v in ("XG12", "XF128", "XV48", "XB30")]
    ov = [E(S[("XREF", round(x, 12))], s) - E(M[("REF", round(x, 12))], s) for x in (1/16, 1/32)]
    print(f"| {s[0]} | " + " | ".join(row) + f" | {ov[0]:.1e}, {ov[1]:.1e} |")

# ---------------------------------------------------------------- Table 6
def full_series(s):
    t = list(taus); e = [E(M[("REF", x)], s) for x in taus]
    if s[0] in ("1s", "2s", "2p"):
        t += ts; e += [E(S[("XREF", x)], s) for x in ts]
    return np.array(t), np.array(e)
print("\nTable 6. Local exponents $p_k = \\ln(\\Delta E_k/\\Delta E_{k+1})/\\ln\\sqrt2$, with $\\Delta E = E_{nl}(\\tau) - E_n$, "
      "at the geometric-mean $\\tau$ of each pair.\n")
names = [s[0] for s in ST] + ["2s-2p", "3s-3p", "3p-3d"]
ser = {}
for s in ST:
    t, e = full_series(s); ser[s[0]] = (t, e + 1/(2*s[3]**2))
for k in ("2s-2p", "3s-3p", "3p-3d"):
    a, b = k.split("-"); ta, ea = full_series(next(x for x in ST if x[0] == a)); tb, eb = full_series(next(x for x in ST if x[0] == b))
    n = min(len(ta), len(tb)); ser[k] = (ta[:n], ea[:n] - eb[:n])
tall = ser["1s"][0]
print("| $\\tau$ | " + " | ".join(names) + " |")
print("|---|" + "---|"*len(names))
for i in range(len(tall) - 1):
    cells = []
    for k in names:
        t, d = ser[k]
        cells.append(f"{np.log(d[i]/d[i+1])/np.log(np.sqrt(2)):.4f}" if i + 1 < len(t) else "")
    print(f"| {np.sqrt(tall[i]*tall[i+1]):.5f} | " + " | ".join(cells) + " |")

# ---------------------------------------------------------------- Table 7
def aitken(a0, a1, a2):
    d1 = a1 - a0; d2 = a2 - a1
    return a2 - d2*d2/(d2 - d1)
print("\nTable 7. Extrapolation to $\\tau \\to 0$ by Aitken $\\Delta^2$ on the last three values of $E(\\tau)$ (exact value not used); "
      "drift is the difference from the estimate one step earlier, taken as the extrapolation uncertainty.\n")
print("| state | $\\tau_{\\min}$ | $E(\\tau_{\\min})$ | $E_0$ (Aitken) | drift | $E_0 - E_n$ | $E(\\tau_{\\min}) - E_n$ |")
print("|---|---|---|---|---|---|---|")
for s in ST:
    t, e = full_series(s)
    k = len(t) - 1
    E0 = aitken(e[k-2], e[k-1], e[k]); E0p = aitken(e[k-3], e[k-2], e[k-1])
    En = -1/(2*s[3]**2)
    print(f"| {s[0]} | {t[k]:.7f} | {e[k]:.12f} | {E0:.12f} | {abs(E0-E0p):.1e} | {E0-En:+.2e} | {e[k]-En:+.2e} |")
```

`out/make_tables.out`:

```text
Table 1. $E_{nl}(\tau)$ in hartree (REF: $R = 80$, $n_{\mathrm{pan}} = 14$, $n_\varphi = 192$, $n_v = 64$); $\Upsilon$ is the largest numerical uncertainty (C9) over the six states.

| $\tau$ | 1s | 2s | 3s | 2p | 3p | 3d | $\Upsilon$ |
|---|---|---|---|---|---|---|---|
| 0.500000 | -0.478746265792 | -0.122489779604 | -0.054817762003 | -0.124772052729 | -0.055483784355 | -0.055550196865 | 3e-13 |
| 0.353553 | -0.485028195271 | -0.123220840710 | -0.055032282887 | -0.124876094239 | -0.055516335727 | -0.055552832892 | 4e-13 |
| 0.250000 | -0.489649821005 | -0.123762621754 | -0.055191375362 | -0.124933330705 | -0.055534348077 | -0.055554177496 | 4e-13 |
| 0.176777 | -0.492965887992 | -0.124154231588 | -0.055306456584 | -0.124964446991 | -0.055544195124 | -0.055554860115 | 6e-13 |
| 0.125000 | -0.495292262030 | -0.124430938178 | -0.055387836142 | -0.124981189552 | -0.055549520708 | -0.055555205396 | 8e-13 |
| 0.088388 | -0.496892009268 | -0.124622501521 | -0.055444221001 | -0.124990117049 | -0.055552373558 | -0.055555379555 | 1e-12 |
| 0.062500 | -0.497972864787 | -0.124752727694 | -0.055482582701 | -0.124994839617 | -0.055553888880 | -0.055555467210 | 2e-12 |
| 0.044194 | -0.498691932720 | -0.124839841511 | -0.055508264120 | -0.124997320283 | -0.055554687714 | -0.055555511254 | 2e-12 |
| 0.031250 | -0.499163886400 | -0.124897294528 | -0.055525213413 | -0.124998615225 | -0.055555106027 | -0.055555533356 | 3e-12 |
| exact | -0.500000000000 | -0.125000000000 | -0.055555555556 | -0.125000000000 | -0.055555555556 | -0.055555555556 | |

Table 2. $E_{nl}(\tau) - E_n$ in hartree.

| $\tau$ | 1s | 2s | 3s | 2p | 3p | 3d |
|---|---|---|---|---|---|---|
| 0.500000 | 2.125373e-02 | 2.510220e-03 | 7.377936e-04 | 2.279473e-04 | 7.177120e-05 | 5.358691e-06 |
| 0.353553 | 1.497180e-02 | 1.779159e-03 | 5.232727e-04 | 1.239058e-04 | 3.921983e-05 | 2.722664e-06 |
| 0.250000 | 1.035018e-02 | 1.237378e-03 | 3.641802e-04 | 6.666930e-05 | 2.120748e-05 | 1.378059e-06 |
| 0.176777 | 7.034112e-03 | 8.457684e-04 | 2.490990e-04 | 3.555301e-05 | 1.136043e-05 | 6.954407e-07 |
| 0.125000 | 4.707738e-03 | 5.690618e-04 | 1.677194e-04 | 1.881045e-05 | 6.034848e-06 | 3.501591e-07 |
| 0.088388 | 3.107991e-03 | 3.774985e-04 | 1.113346e-04 | 9.882951e-06 | 3.181998e-06 | 1.760006e-07 |
| 0.062500 | 2.027135e-03 | 2.472723e-04 | 7.297285e-05 | 5.160383e-06 | 1.666676e-06 | 8.834589e-08 |
| 0.044194 | 1.308067e-03 | 1.601585e-04 | 4.729144e-05 | 2.679717e-06 | 8.678412e-07 | 4.430193e-08 |
| 0.031250 | 8.361136e-04 | 1.027055e-04 | 3.034214e-05 | 1.384775e-06 | 4.495281e-07 | 2.219906e-08 |

Table 3. Splittings in hartree (exact value $0$).

| $\tau$ | $E_{2s} - E_{2p}$ | $E_{3s} - E_{3p}$ | $E_{3p} - E_{3d}$ |
|---|---|---|---|
| 0.500000 | 2.282273e-03 | 6.660224e-04 | 6.641251e-05 |
| 0.353553 | 1.655254e-03 | 4.840528e-04 | 3.649716e-05 |
| 0.250000 | 1.170709e-03 | 3.429727e-04 | 1.982942e-05 |
| 0.176777 | 8.102154e-04 | 2.377385e-04 | 1.066499e-05 |
| 0.125000 | 5.502514e-04 | 1.616846e-04 | 5.684689e-06 |
| 0.088388 | 3.676155e-04 | 1.081526e-04 | 3.005997e-06 |
| 0.062500 | 2.421119e-04 | 7.130618e-05 | 1.578330e-06 |
| 0.044194 | 1.574788e-04 | 4.642359e-05 | 8.235393e-07 |
| 0.031250 | 1.013207e-04 | 2.989261e-05 | 4.273290e-07 |

Table 4. Extension (XREF: $R = 40$, $n_{\mathrm{pan}} = 10$, $n_\varphi = 192$, $n_v = 64$), 1s, 2s, 2p only.

| $\tau$ | $E_{1s}$ | $E_{1s} - E_1$ | $E_{2s}$ | $E_{2s} - E_2$ | $E_{2p}$ | $E_{2p} - E_2$ | $\Upsilon$ |
|---|---|---|---|---|---|---|---|
| 0.0220971 | -0.499470008813 | 5.299912e-04 | -0.124934716340 | 6.528366e-05 | -0.124999287480 | 7.125201e-07 | 5e-12 |
| 0.0156250 | -0.499666525713 | 3.334743e-04 | -0.124958825738 | 4.117426e-05 | -0.124999634773 | 3.652270e-07 | 7e-12 |
| 0.0110485 | -0.499791542869 | 2.084571e-04 | -0.124974210095 | 2.578991e-05 | -0.124999813415 | 1.865846e-07 | 1e-11 |
| 0.0078125 | -0.499870444196 | 1.295558e-04 | -0.124983944554 | 1.605545e-05 | -0.124999904958 | 9.504240e-08 | 1e-11 |
| 0.0055243 | -0.499919893375 | 8.010662e-05 | -0.124990058565 | 9.941435e-06 | -0.124999951710 | 4.828995e-08 | 2e-11 |
| 0.0039062 | -0.499950693601 | 4.930640e-05 | -0.124993873685 | 6.126315e-06 | -0.124999975517 | 2.448295e-08 | 3e-11 |

Table 5. Convergence: maximum over the nine values of $\tau$ of $\vert E^{\mathrm{variant}} - E^{\mathrm{REF}}\vert$ in hartree.

| state | G10 | G12 | B60 | B70 | F128 | V48 |
|---|---|---|---|---|---|---|
| 1s | 2.9e-14 | 3.8e-14 | 4.9e-15 | 4.9e-15 | 4.0e-13 | 3.0e-12 |
| 2s | 1.5e-14 | 1.5e-14 | 5.0e-15 | 5.0e-15 | 5.3e-14 | 3.3e-12 |
| 3s | 1.4e-14 | 1.4e-14 | 3.5e-11 | 1.3e-13 | 1.6e-14 | 3.3e-12 |
| 2p | 1.4e-14 | 1.4e-14 | 0.0e+00 | 3.5e-15 | 1.2e-15 | 3.4e-12 |
| 3p | 1.4e-14 | 1.4e-14 | 1.7e-11 | 5.7e-14 | 8.6e-16 | 3.4e-12 |
| 3d | 1.4e-14 | 1.4e-14 | 4.3e-12 | 1.5e-14 | 5.0e-15 | 3.4e-12 |

| state (extension) | XG12 | XF128 | XV48 | XB30 (not used) | XREF $-$ REF at $\tau = 1/16, 1/32$ |
|---|---|---|---|---|---|
| 1s | 5.7e-14 | 5.7e-14 | 2.7e-11 | 8.0e-14 | 6.9e-15, 1.4e-14 |
| 2s | 5.7e-14 | 5.7e-14 | 2.7e-11 | 3.4e-09 | 5.0e-13, 5.2e-13 |
| 2p | 2.0e-14 | 2.0e-14 | 2.7e-11 | 1.3e-09 | 1.8e-13, 2.0e-13 |

Table 6. Local exponents $p_k = \ln(\Delta E_k/\Delta E_{k+1})/\ln\sqrt2$, with $\Delta E = E_{nl}(\tau) - E_n$, at the geometric-mean $\tau$ of each pair.

| $\tau$ | 1s | 2s | 3s | 2p | 3p | 3d | 2s-2p | 3s-3p | 3p-3d |
|---|---|---|---|---|---|---|---|---|---|
| 0.42045 | 1.0109 | 0.9932 | 0.9913 | 1.7589 | 1.7436 | 1.9537 | 0.9268 | 0.9208 | 1.7273 |
| 0.29730 | 1.0652 | 1.0478 | 1.0458 | 1.7883 | 1.7740 | 1.9648 | 0.9993 | 0.9941 | 1.7603 |
| 0.21022 | 1.1144 | 1.0979 | 1.0959 | 1.8141 | 1.8011 | 1.9733 | 1.0620 | 1.0574 | 1.7895 |
| 0.14865 | 1.1587 | 1.1434 | 1.1413 | 1.8369 | 1.8253 | 1.9798 | 1.1164 | 1.1124 | 1.8155 |
| 0.10511 | 1.1981 | 1.1842 | 1.1823 | 1.8570 | 1.8468 | 1.9849 | 1.1638 | 1.1602 | 1.8385 |
| 0.07433 | 1.2331 | 1.2207 | 1.2189 | 1.8749 | 1.8659 | 1.9887 | 1.2050 | 1.2019 | 1.8589 |
| 0.05256 | 1.2640 | 1.2532 | 1.2516 | 1.8908 | 1.8829 | 1.9916 | 1.2410 | 1.2383 | 1.8770 |
| 0.03716 | 1.2913 | 1.2820 | 1.2805 | 1.9049 | 1.8980 | 1.9937 | 1.2725 | 1.2701 | 1.8930 |
| 0.02628 | 1.3155 | 1.3074 |  | 1.9173 |  |  | 1.2999 |  |  |
| 0.01858 | 1.3368 | 1.3300 |  | 1.9283 |  |  | 1.3240 |  |  |
| 0.01314 | 1.3556 | 1.3499 |  | 1.9379 |  |  | 1.3451 |  |  |
| 0.00929 | 1.3724 | 1.3675 |  | 1.9464 |  |  | 1.3637 |  |  |
| 0.00657 | 1.3872 | 1.3831 |  | 1.9537 |  |  | 1.3800 |  |  |
| 0.00465 | 1.4003 | 1.3969 |  | 1.9599 |  |  | 1.3944 |  |  |

Table 7. Extrapolation to $\tau \to 0$ by Aitken $\Delta^2$ on the last three values of $E(\tau)$ (exact value not used); drift is the difference from the estimate one step earlier, taken as the extrapolation uncertainty.

| state | $\tau_{\min}$ | $E(\tau_{\min})$ | $E_0$ (Aitken) | drift | $E_0 - E_n$ | $E(\tau_{\min}) - E_n$ |
|---|---|---|---|---|---|---|
| 1s | 0.0039062 | -0.499950693601 | -0.500001562614 | 1.4e-06 | -1.56e-06 | +4.93e-05 |
| 2s | 0.0039062 | -0.124993873685 | -0.125000205058 | 1.8e-07 | -2.05e-07 | +6.13e-06 |
| 3s | 0.0312500 | -0.055525213413 | -0.055558112450 | 2.2e-06 | -2.56e-06 | +3.03e-05 |
| 2p | 0.0039062 | -0.124999975517 | -0.125000000218 | 2.9e-10 | -2.18e-10 | +2.45e-08 |
| 3p | 0.0312500 | -0.055555106027 | -0.055555565886 | 1.2e-08 | -1.03e-08 | +4.50e-07 |
| 3d | 0.0312500 | -0.055555533356 | -0.055555555622 | 1.1e-10 | -6.68e-11 | +2.22e-08 |
```

Code changes since round 1 (made in round 2; diffs regenerated in round 3):

`out/diff_analyze_r2.txt`:

```diff
--- ../code/analyze.py	2026-11-13 05:06:18.852433419 -0500
+++ code/analyze.py	2026-11-25 14:19:41.173695432 -0500
@@ -165,7 +165,7 @@
     t = r["tau"]
     e1s = -np.log(r["eig"]["0"][0])/t
     tot += 1
-    if e1s < -0.5:
+    if (not np.isfinite(e1s)) or e1s < -0.5:      # round 2: NaN counts as violation
         viol += 1
         print(f"  VIOLATION E_1s >= -1/2: {r['config']} tau={t}: E_1s = {e1s:.12f}")
 print(f"  E_1s(tau) >= -1/2 over {tot} runs (all configs): violations = {viol}; "
@@ -175,7 +175,7 @@
     for l in ("0", "1", "2"):
         Etop = -np.log(r["eig"][l][0])/r["tau"]
         ER = -np.log(r["rayleigh"][l])/r["tau"]
-        if ER < Etop - 1e-13:
+        if (not np.isfinite(ER)) or (not np.isfinite(Etop)) or ER < Etop - 1e-13:   # round 2: NaN guard
             viol += 1
 print(f"  Rayleigh bound E_R(exact 1s/2p/3d) >= E_top(l) over {3*len(recs)} cases: violations = {viol}")
 for i, t in enumerate(taus):
```

`out/diff_analyze_small_r2.txt`:

```diff
--- ../code/analyze_small.py	2026-11-13 05:03:28.183098708 -0500
+++ code/analyze_small.py	2026-11-25 14:19:41.175968590 -0500
@@ -87,7 +87,7 @@
 
 print("\n=== descriptive model fits on the merged range (labelled models, not assumptions of the result) ===")
 for n in ("1s", "2s"):
-    y = q[n]; w = 1/np.maximum(UU[n], 1e-14)
+    y = q[n]      # round 2: unused weight array removed (audit F1.6)
     for label, cols in (("dE = a t^1.5 + b t^2 ln t + c t^2",
                          [T**1.5, T**2*np.log(T), T**2]),
                         ("dE = a t^1.5 + b t^2 + c t^2.5",
```

`out/diff_make_tables_r2.txt`:

```diff
--- ../code/make_tables.py	2026-11-13 05:08:50.503110235 -0500
+++ code/make_tables.py	2026-11-25 14:19:41.181684159 -0500
@@ -1,7 +1,9 @@
 """
-make_tables.py -- prints the markdown result tables of §5 of the answer directly
+make_tables.py -- prints the markdown result tables of §3.4 of the answer directly
 from ../out/spectrum.jsonl and ../out/spectrum_small.jsonl (no hand transcription).
-Uncertainty u: as in analyze.py / analyze_small.py.
+Uncertainty Upsilon (eq. (C9) of the answer): as in analyze.py / analyze_small.py.
+Round 2: docstring section reference corrected (§3.4, was §5); captions and
+headers put in LaTeX math (audit F1.6); numerical content unchanged.
 Library versions: python 3.13.18, numpy 2.5.3
 Run (from this directory):  python3 make_tables.py
 """
@@ -24,32 +26,33 @@
     x = E(M[("REF", t)], st)
     return max(abs(E(M[(v, t)], st) - x) for v in ("G12", "B70", "F128", "V48"))
 
-print("Table 1. E_nl(tau) in hartree (REF: R=80, m=14, nphi=192, nv=64). u = max numerical uncertainty over the six states.\n")
-print("| tau | " + " | ".join(s[0] for s in ST) + " | u |")
+print("Table 1. $E_{nl}(\\tau)$ in hartree (REF: $R = 80$, $n_{\\mathrm{pan}} = 14$, $n_\\varphi = 192$, $n_v = 64$); "
+      "$\\Upsilon$ is the largest numerical uncertainty (C9) over the six states.\n")
+print("| $\\tau$ | " + " | ".join(s[0] for s in ST) + " | $\\Upsilon$ |")
 print("|---|" + "---|"*7)
 for t in taus:
     print(f"| {t:.6f} | " + " | ".join(f"{E(M[('REF', t)], s):.12f}" for s in ST) +
           f" | {max(u(t, s) for s in ST):.0e} |")
 print("| exact | " + " | ".join(f"{-1/(2*s[3]**2):.12f}" for s in ST) + " | |")
 
-print("\nTable 2. E_nl(tau) - E_n in hartree.\n")
-print("| tau | " + " | ".join(s[0] for s in ST) + " |")
+print("\nTable 2. $E_{nl}(\\tau) - E_n$ in hartree.\n")
+print("| $\\tau$ | " + " | ".join(s[0] for s in ST) + " |")
 print("|---|" + "---|"*6)
 for t in taus:
     print(f"| {t:.6f} | " + " | ".join(f"{E(M[('REF', t)], s) + 1/(2*s[3]**2):.6e}" for s in ST) + " |")
 
-print("\nTable 3. Splittings in hartree (exact: 0).\n")
-print("| tau | E_2s - E_2p | E_3s - E_3p | E_3p - E_3d |")
+print("\nTable 3. Splittings in hartree (exact value $0$).\n")
+print("| $\\tau$ | $E_{2s} - E_{2p}$ | $E_{3s} - E_{3p}$ | $E_{3p} - E_{3d}$ |")
 print("|---|---|---|---|")
 for t in taus:
     e = {s[0]: E(M[("REF", t)], s) for s in ST}
     print(f"| {t:.6f} | {e['2s']-e['2p']:.6e} | {e['3s']-e['3p']:.6e} | {e['3p']-e['3d']:.6e} |")
 
-print("\nTable 4. Extension (XREF: R=40, m=10, nphi=192, nv=64), 1s, 2s, 2p only.\n")
+print("\nTable 4. Extension (XREF: $R = 40$, $n_{\\mathrm{pan}} = 10$, $n_\\varphi = 192$, $n_v = 64$), 1s, 2s, 2p only.\n")
 box = {s[0]: max(abs(E(S[("XREF", round(x, 12))], s) - E(M[("REF", round(x, 12))], s)) for x in (1/16, 1/32))
        for s in ST if s[0] in ("1s", "2s", "2p")}
 ts = sorted({round(r["tau"], 12) for r in small if r["config"] == "XREF" and r["tau"] < 0.03}, reverse=True)
-print("| tau | E_1s | E_1s - E_1 | E_2s | E_2s - E_2 | E_2p | E_2p - E_2 | u |")
+print("| $\\tau$ | $E_{1s}$ | $E_{1s} - E_1$ | $E_{2s}$ | $E_{2s} - E_2$ | $E_{2p}$ | $E_{2p} - E_2$ | $\\Upsilon$ |")
 print("|---|---|---|---|---|---|---|---|")
 for t in ts:
     cells = []; uu = 0
@@ -63,7 +66,7 @@
 
 # ---------------------------------------------------------------- Table 5
 VAR = ["G10", "G12", "B60", "B70", "F128", "V48"]
-print("\nTable 5. Convergence: max over the nine tau of |E(variant) - E(REF)| in hartree.\n")
+print("\nTable 5. Convergence: maximum over the nine values of $\\tau$ of $\\vert E^{\\mathrm{variant}} - E^{\\mathrm{REF}}\\vert$ in hartree.\n")
 print("| state | " + " | ".join(VAR) + " |")
 print("|---|" + "---|"*6)
 for s in ST:
@@ -71,7 +74,7 @@
     for v in VAR:
         row.append(f"{max(abs(E(M[(v, t)], s) - E(M[('REF', t)], s)) for t in taus):.1e}")
     print(f"| {s[0]} | " + " | ".join(row) + " |")
-print("\n| state (extension) | XG12 | XF128 | XV48 | XB30 (not used) | XREF-REF at tau=1/16, 1/32 |")
+print("\n| state (extension) | XG12 | XF128 | XV48 | XB30 (not used) | XREF $-$ REF at $\\tau = 1/16, 1/32$ |")
 print("|---|---|---|---|---|---|")
 for s in ST:
     if s[0] not in ("1s", "2s", "2p"):
@@ -86,7 +89,8 @@
     if s[0] in ("1s", "2s", "2p"):
         t += ts; e += [E(S[("XREF", x)], s) for x in ts]
     return np.array(t), np.array(e)
-print("\nTable 6. Local exponents p = ln(dE_k/dE_{k+1})/ln(sqrt 2), dE = E - E_n, at the geometric-mean tau of each pair.\n")
+print("\nTable 6. Local exponents $p_k = \\ln(\\Delta E_k/\\Delta E_{k+1})/\\ln\\sqrt2$, with $\\Delta E = E_{nl}(\\tau) - E_n$, "
+      "at the geometric-mean $\\tau$ of each pair.\n")
 names = [s[0] for s in ST] + ["2s-2p", "3s-3p", "3p-3d"]
 ser = {}
 for s in ST:
@@ -95,7 +99,7 @@
     a, b = k.split("-"); ta, ea = full_series(next(x for x in ST if x[0] == a)); tb, eb = full_series(next(x for x in ST if x[0] == b))
     n = min(len(ta), len(tb)); ser[k] = (ta[:n], ea[:n] - eb[:n])
 tall = ser["1s"][0]
-print("| tau | " + " | ".join(names) + " |")
+print("| $\\tau$ | " + " | ".join(names) + " |")
 print("|---|" + "---|"*len(names))
 for i in range(len(tall) - 1):
     cells = []
@@ -108,9 +112,9 @@
 def aitken(a0, a1, a2):
     d1 = a1 - a0; d2 = a2 - a1
     return a2 - d2*d2/(d2 - d1)
-print("\nTable 7. Extrapolation to tau -> 0 by Aitken Delta^2 on the last three E(tau) (exact value not used);"
-      " 'drift' = difference from the estimate one step earlier, taken as the extrapolation uncertainty.\n")
-print("| state | smallest tau used | E(smallest tau) | E0 (Aitken) | drift | E0 - E_n | E(smallest tau) - E_n |")
+print("\nTable 7. Extrapolation to $\\tau \\to 0$ by Aitken $\\Delta^2$ on the last three values of $E(\\tau)$ (exact value not used); "
+      "drift is the difference from the estimate one step earlier, taken as the extrapolation uncertainty.\n")
+print("| state | $\\tau_{\\min}$ | $E(\\tau_{\\min})$ | $E_0$ (Aitken) | drift | $E_0 - E_n$ | $E(\\tau_{\\min}) - E_n$ |")
 print("|---|---|---|---|---|---|---|")
 for s in ST:
     t, e = full_series(s)
```

### 4.9 Round-3 run log

Every run made in round 3, in order, with its outcome. The round-2 run log is in `answer-2.md` §4.9. The two production scripts ran on one core in the background while the checks ran on the other. Wall-clock times therefore differ from round 2: in the two production logs and in the t[s] column of the B2 table in `check_b.out`. Nothing else differs.

| script | outcome |
|---|---|
| `run_spectrum.py`, `run_spectrum_small.py` | 95 records; identical to rounds 1 and 2 apart from timings (`compare_runs.py`, `compare_r3.py`) |
| `check_a.py` | identical to round 2 (and to round 1's run 2); 0 failures |
| `hydrogen_exact.py` | identical to rounds 1 and 2 |
| `check_c_controls.py` | identical to rounds 1 and 2; 0 of 27 failures |
| `check_c_kernel.py` | identical to round 2: C1 0 failures; C2 0 of 24 under the combined criterion (2 of 24 plain, cancellation); C3 0 of 4; C4 pass |
| `check_b.py` | identical to round 2 apart from the B2 wall-clock column t[s]: B1–B5 and B7 pass; B6(i), (ii) pass; B6(iii) fails 1 of 4 ($4.8\times10^{-12}$ against $10^{-12}$), the same case as in round 2, with the reference side shown to be the inaccurate one (R18); 47 warned calls, all within $2.7\times10^{-15}$ of mpmath |
| `diag_b6iii.py` | identical to round 2 |
| `ast_compare.py` | identical to round 2 (it compares the round-1 and round-2 trees) |
| `diff -u` of the six scripts changed in round 2 against round 1 | identical to round 2 |
| `analyze.py`, `analyze_small.py`, `analyze_extrap.py`, `make_tables.py` | identical to round 2 |
| `compare_runs.py` | 0 failures |
| `compare_r3.py`, run 1 | 1 failure: `check_b.out` lines 14–21 differ only in the B2 column t[s], a wall-clock time that the run-1 normalisation did not remove (§4.10) |
| `compare_r3.py`, run 2 (normalisation extended to that column) | 0 failures |
| `lint_doc.py` on `answer-2.md` (positive control) | 4 defects: exactly the three items of F2.1 |
| `lint_doc.py` on `answer-3.md` | 0 defects |

### 4.10 Round-3 checks: reproducibility and presentation

Two checks are new in round 3. Neither touches the physics.

`compare_r3.py` [N] establishes that round 3 is a re-run of the same computation. (1) Every script of round 2 is byte-identical (SHA-256) in round 3. (2) Every round-2 log has a round-3 counterpart with identical content. The only normalisation is the removal of wall-clock times: the time fields of the two production logs and, from run 2 on, the t[s] column of the B2 table in `check_b.out`. (3) Every spectrum record equals the round-2 and the round-1 record in every field except the two timing fields; eigenvalues and Rayleigh quotients are compared bitwise.
- Would have caught: an edit to any script between rounds; nondeterminism; a missing, truncated or corrupted log; a change in the regenerated diffs.
- Would not catch: anything about correctness, since an error present in both rounds passes; a difference confined to the removed timing fields.

Run 1 failed. It normalised only the production logs, and `check_b.out` differed in lines 14–21. Every differing line differs only in its last field, the t[s] column of B2, which `check_b.py` fills with `time.time()` around the direct quadrature. All numerical columns of those lines are identical. I extended the normalisation to that one column and re-ran. This changes the check, not anything it checks, and it removes nothing but a wall-clock time. Run-1 output, then the change, then the final script and its run-2 output:

`out/compare_r3_run1.out`:

```text
=== (1) code: round 3 against round 2 (SHA-256) ===
  round-2 scripts: 15; byte-identical in round 3: 15
  new in round 3: ['compare_r3.py']
=== (2) outputs: round 3 against round 2 ===
  analyze_9tau.out             identical (205 lines)
  analyze_extrap.out           identical (139 lines)
  analyze_small.out            identical (100 lines)
  ast_compare.out              identical (6 lines)
  check_a.out                  identical (30 lines)
  check_b.out                  DIFFERS (202 vs 202 lines)
     line 14: r2 ' H  origin          -1.2533141373156e+00 -1.2533141373155e+00 -1.2533141373155e+00    5.4e-14   5.4e-14   21.7'
              r3 ' H  origin          -1.2533141373156e+00 -1.2533141373155e+00 -1.2533141373155e+00    5.4e-14   5.4e-14   20.6'
     line 15: r2 " H  x=0, x' near    -1.1946958298627e+00 -1.1946958298627e+00 -1.1946958298627e+00    1.3e-14   9.9e-15   96.2"
              r3 " H  x=0, x' near    -1.1946958298627e+00 -1.1946958298627e+00 -1.1946958298627e+00    1.3e-14   9.9e-15   97.1"
     line 16: r2 ' H  both near       -1.2305368027521e+00 -1.2305368027521e+00 -1.2305368027592e+00    2.4e-15   5.8e-12  302.9'
              r3 ' H  both near       -1.2305368027521e+00 -1.2305368027521e+00 -1.2305368027592e+00    2.4e-15   5.8e-12  293.7'
     line 17: r2 ' H  through origin  -7.9551387465550e-01 -7.9551387465550e-01 -7.9551387465551e-01    1.6e-15   6.9e-15   85.0'
              r3 ' H  through origin  -7.9551387465550e-01 -7.9551387465550e-01 -7.9551387465551e-01    1.6e-15   6.9e-15   85.6'
     line 18: r2 ' gen generic        -2.1677509028156e+00 -2.1677509028156e+00 -2.1677509028156e+00    1.1e-14   1.6e-14   52.6'
              r3 ' gen generic        -2.1677509028156e+00 -2.1677509028156e+00 -2.1677509028156e+00    1.1e-14   1.6e-14   51.9'
     line 19: r2 ' gen far            -3.7900179881858e-01 -3.7900179881858e-01 -3.7900179881858e-01    3.3e-16   5.8e-15   10.4'
              r3 ' gen far            -3.7900179881858e-01 -3.7900179881858e-01 -3.7900179881858e-01    3.3e-16   5.8e-15   10.5'
     line 20: r2 ' H  tau=.5 mid      -2.6505573984670e-01 -2.6505573984665e-01 -2.6505573984665e-01    2.0e-13   1.9e-13    7.9'
              r3 ' H  tau=.5 mid      -2.6505573984670e-01 -2.6505573984665e-01 -2.6505573984665e-01    2.0e-13   1.9e-13    8.3'
     line 21: r2 ' gen very near      -2.9359490487333e-01 -2.9359490487334e-01 -2.9359490205795e-01    2.7e-14   9.6e-09  481.4'
              r3 ' gen very near      -2.9359490487333e-01 -2.9359490487334e-01 -2.9359490205795e-01    2.7e-14   9.6e-09  473.3'
  check_c_controls.out         identical (30 lines)
  check_c_kernel.out           identical (58 lines)
  compare_runs.out             identical (3 lines)
  diag_b6iii.out               identical (6 lines)
  diff_analyze_r2.txt          identical (20 lines)
  diff_analyze_small_r2.txt    identical (11 lines)
  diff_check_b_r2.txt          identical (269 lines)
  diff_check_c_kernel_r2.txt   identical (80 lines)
  diff_make_tables_r2.txt      identical (106 lines)
  diff_slice_kernel_r2.txt     identical (16 lines)
  hydrogen_exact.out           identical (6 lines)
  make_tables.out              identical (100 lines)
  run_spectrum.log             identical after removing timings (63 lines)
  run_spectrum_small.log       identical after removing timings (32 lines)
  files only in round 3: ['checks_status.txt', 'compare_r3.out', 'run_spectrum.exit', 'run_spectrum_small.exit']
=== (3) spectrum records: round 3 against round 2 and round 1 ===
  spectrum.jsonl vs round 2: 63 records, 756 eigenvalues, records differing in any non-timing field: 0
  spectrum.jsonl vs round 1: 63 records, 756 eigenvalues, records differing in any non-timing field: 0
  spectrum_small.jsonl vs round 2: 32 records, 160 eigenvalues, records differing in any non-timing field: 0
  spectrum_small.jsonl vs round 1: 32 records, 160 eigenvalues, records differing in any non-timing field: 0
=== failures: 1 ===
```

`out/diff_compare_r3_run1_run2.txt`:

```diff
--- out/compare_r3_run1.py.txt	2026-11-26 13:16:29.171141903 -0500
+++ code/compare_r3.py	2026-11-26 13:16:29.182952704 -0500
@@ -10,8 +10,12 @@
      same name in ../code.  New round-3 files are listed separately.
  (2) Every output file in ../../r2/out has a round-3 counterpart in ../out
      with identical content.  The only normalisation is the removal of
-     wall-clock timings: the 't=  12.3s' fields of the two production logs.
+     wall-clock timings: the 't=  12.3s' fields of the two production logs,
+     and the last column, t[s], of the B2 table in check_b.out, which is the
+     wall-clock time of the direct quadrature (time.time() in check_b.py).
      Any other differing line is printed verbatim and counts as a failure.
+     Run 1 of this script removed only the production-log timings and failed
+     on the B2 t[s] column; run 2 adds that column (answer-3.md section 4.10).
  (3) Every record of ../out/spectrum*.jsonl equals the round-2 record and the
      round-1 record (../../out) field by field, except the timing fields
      t_build and t_total.  Eigenvalues and Rayleigh quotients are compared as
@@ -57,6 +61,17 @@
 def norm(text, name):
     if name.startswith("run_spectrum"):
         return TIMING.sub("t=<removed>", text)
+    if name == "check_b.out":
+        out, in_b2 = [], False
+        for line in text.split("\n"):
+            if line.startswith("=== B2"):
+                in_b2 = True
+            elif line.startswith("B2 failures"):
+                in_b2 = False
+            elif in_b2 and not line.lstrip().startswith("case"):
+                line = re.sub(r"\s+[0-9.]+$", "  t=<removed>", line)
+            out.append(line)
+        return "\n".join(out)
     return text
 o2 = sorted(f for f in os.listdir(f"{R2}/out") if not f.endswith(".jsonl"))
 o3 = sorted(f for f in os.listdir(f"{R3}/out") if not f.endswith(".jsonl"))
```

`code/compare_r3.py`:

```python
"""
compare_r3.py -- round 3: reproducibility of the code and of every logged output.

Round 3 is a presentation-only cleanup (audit 2, finding F2.1).  No script was
edited.  This check establishes that, so that the round-3 logs pasted in
answer-3.md section 4 can be read as a re-run of the same computation.

Claims under test:
 (1) Every file in ../../r2/code is byte-identical (SHA-256) to the file of the
     same name in ../code.  New round-3 files are listed separately.
 (2) Every output file in ../../r2/out has a round-3 counterpart in ../out
     with identical content.  The only normalisation is the removal of
     wall-clock timings: the 't=  12.3s' fields of the two production logs,
     and the last column, t[s], of the B2 table in check_b.out, which is the
     wall-clock time of the direct quadrature (time.time() in check_b.py).
     Any other differing line is printed verbatim and counts as a failure.
     Run 1 of this script removed only the production-log timings and failed
     on the B2 t[s] column; run 2 adds that column (answer-3.md section 4.10).
 (3) Every record of ../out/spectrum*.jsonl equals the round-2 record and the
     round-1 record (../../out) field by field, except the timing fields
     t_build and t_total.  Eigenvalues and Rayleigh quotients are compared as
     floats with ==, i.e. bitwise.

Would catch: an edit to any script between rounds 2 and 3; nondeterminism of
  any script; a missing, truncated or corrupted log or data file; a change in
  the regenerated code diffs against round 1.
Would not catch: anything about correctness (an error present identically in
  both rounds passes); a difference confined to the removed timing fields.
Run (from this directory):  python3 compare_r3.py
"""
import hashlib
import json
import os
import re

R1, R2, R3 = "../..", "../../r2", ".."

def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()

nfail = 0

# (1) code identity
print("=== (1) code: round 3 against round 2 (SHA-256) ===")
c2 = sorted(f for f in os.listdir(f"{R2}/code") if f.endswith(".py"))
c3 = sorted(f for f in os.listdir(f"{R3}/code") if f.endswith(".py"))
same = 0
for f in c2:
    if f not in c3:
        nfail += 1; print(f"  MISSING in round 3: {f}")
    elif sha(f"{R2}/code/{f}") != sha(f"{R3}/code/{f}"):
        nfail += 1; print(f"  DIFFERS: {f}")
    else:
        same += 1
print(f"  round-2 scripts: {len(c2)}; byte-identical in round 3: {same}")
print(f"  new in round 3: {sorted(set(c3) - set(c2))}")

# (2) outputs
print("=== (2) outputs: round 3 against round 2 ===")
TIMING = re.compile(r"t=\s*[0-9.]+s")
def norm(text, name):
    if name.startswith("run_spectrum"):
        return TIMING.sub("t=<removed>", text)
    if name == "check_b.out":
        out, in_b2 = [], False
        for line in text.split("\n"):
            if line.startswith("=== B2"):
                in_b2 = True
            elif line.startswith("B2 failures"):
                in_b2 = False
            elif in_b2 and not line.lstrip().startswith("case"):
                line = re.sub(r"\s+[0-9.]+$", "  t=<removed>", line)
            out.append(line)
        return "\n".join(out)
    return text
o2 = sorted(f for f in os.listdir(f"{R2}/out") if not f.endswith(".jsonl"))
o3 = sorted(f for f in os.listdir(f"{R3}/out") if not f.endswith(".jsonl"))
for f in o2:
    if f not in o3:
        nfail += 1; print(f"  {f:28s} MISSING in round 3"); continue
    a = norm(open(f"{R2}/out/{f}").read(), f)
    b = norm(open(f"{R3}/out/{f}").read(), f)
    raw_same = open(f"{R2}/out/{f}", "rb").read() == open(f"{R3}/out/{f}", "rb").read()
    if a == b:
        note = "identical" if raw_same else "identical after removing timings"
        print(f"  {f:28s} {note} ({len(b.splitlines())} lines)")
    else:
        nfail += 1
        la, lb = a.splitlines(), b.splitlines()
        print(f"  {f:28s} DIFFERS ({len(la)} vs {len(lb)} lines)")
        for i, (x, y) in enumerate(zip(la, lb)):
            if x != y:
                print(f"     line {i+1}: r2 {x!r}\n              r3 {y!r}")
print(f"  files only in round 3: {sorted(set(o3) - set(o2))}")

# (3) spectrum records
print("=== (3) spectrum records: round 3 against round 2 and round 1 ===")
SKIP = {"t_build", "t_total"}
def load(path):
    return [json.loads(line) for line in open(path)]
for name in ("spectrum.jsonl", "spectrum_small.jsonl"):
    r3 = load(f"{R3}/out/{name}")
    for label, base in (("round 2", R2), ("round 1", R1)):
        ref = load(f"{base}/out/{name}")
        nval = 0; bad = 0
        if len(ref) != len(r3):
            bad += 1; print(f"  {name} vs {label}: record counts {len(r3)} vs {len(ref)}")
        for a, b in zip(r3, ref):
            ka, kb = set(a) - SKIP, set(b) - SKIP
            if ka != kb or any(a[k] != b[k] for k in ka):
                bad += 1
            nval += sum(len(v) for v in a["eig"].values())
        nfail += bad
        print(f"  {name} vs {label}: {len(r3)} records, {nval} eigenvalues, "
              f"records differing in any non-timing field: {bad}")

print(f"=== failures: {nfail} ===")
```

`out/compare_r3.out`:

```text
=== (1) code: round 3 against round 2 (SHA-256) ===
  round-2 scripts: 15; byte-identical in round 3: 15
  new in round 3: ['compare_r3.py']
=== (2) outputs: round 3 against round 2 ===
  analyze_9tau.out             identical (205 lines)
  analyze_extrap.out           identical (139 lines)
  analyze_small.out            identical (100 lines)
  ast_compare.out              identical (6 lines)
  check_a.out                  identical (30 lines)
  check_b.out                  identical after removing timings (202 lines)
  check_c_controls.out         identical (30 lines)
  check_c_kernel.out           identical (58 lines)
  compare_runs.out             identical (3 lines)
  diag_b6iii.out               identical (6 lines)
  diff_analyze_r2.txt          identical (20 lines)
  diff_analyze_small_r2.txt    identical (11 lines)
  diff_check_b_r2.txt          identical (269 lines)
  diff_check_c_kernel_r2.txt   identical (80 lines)
  diff_make_tables_r2.txt      identical (106 lines)
  diff_slice_kernel_r2.txt     identical (16 lines)
  hydrogen_exact.out           identical (6 lines)
  make_tables.out              identical (100 lines)
  run_spectrum.log             identical after removing timings (63 lines)
  run_spectrum_small.log       identical after removing timings (32 lines)
  files only in round 3: ['checks_status.txt', 'compare_r3.out', 'compare_r3_run1.out', 'compare_r3_run1.py.txt', 'diff_compare_r3_run1_run2.txt', 'run_spectrum.exit', 'run_spectrum_small.exit']
=== (3) spectrum records: round 3 against round 2 and round 1 ===
  spectrum.jsonl vs round 2: 63 records, 756 eigenvalues, records differing in any non-timing field: 0
  spectrum.jsonl vs round 1: 63 records, 756 eigenvalues, records differing in any non-timing field: 0
  spectrum_small.jsonl vs round 2: 32 records, 160 eigenvalues, records differing in any non-timing field: 0
  spectrum_small.jsonl vs round 1: 32 records, 160 eigenvalues, records differing in any non-timing field: 0
=== failures: 0 ===
```

`lint_doc.py` [N] is the presentation check on the assembled document, extended in round 3 for audit finding F2.1. It keeps the round-2 checks (equation references, underscores outside math, bars inside table math) and adds four. L1 flags fenced blocks whose content occurs twice. L2 flags backslashes in prose outside math and code, except an escaped bar in a table row. L3 flags symbols retired in round 2 outside their history contexts, which are the symbol-table rows that mention round 2 and the response sections §10 and §11. L4 flags repeated prose paragraphs. Any defect gives exit status 1. In round 2 the lint printed the hits of retired symbols, and I read them by eye; L3 now separates the intended history mentions from real uses mechanically.
- Would have caught: each of the three F2.1 items. The positive control on `answer-2.md` finds exactly those three and nothing else (4 counts, because the escaped quote occurs twice).
- Would not catch: a single-letter symbol ($R$, $s$, $u$, $m$, $P$, $C$, $\gamma$, $\theta$, $\kappa$) reused in a retired meaning, because those letters keep other meanings and only a reader can tell which is meant; two copies of a block that differ in one character; a backslash error inside math.

`lint_doc.py`:

```python
"""
lint_doc.py -- presentation checks on an assembled answer (round 3).

Usage:  python3 lint_doc.py <answer.md>     exit status 1 if any defect is found.

Round-2 checks (kept): equation tags and unresolved references; underscores
outside math and code; '|' inside math in table rows.
Round-3 checks (audit 2, F2.1), all outside fenced code unless stated:
 L1  fenced code blocks whose content occurs more than once (F2.1(1)).
 L2  backslashes in prose outside $...$, $$...$$ and inline code; a '\\|' inside a
     table row is allowed, since a markdown table needs it for a literal bar (F2.1(3)).
 L3  symbols retired in round 2 (audit F1.5/F1.6) outside their history contexts.
     Allowed contexts: symbol-table rows that mention r2, and the response
     sections 10 and 11, which name the old symbols on purpose (F2.1(2)).
 L4  prose paragraphs of more than 80 characters that occur more than once.
Would catch: a file placeholder expanded twice; a stray escape such as \\" ;
  a retired multi-character symbol used in its old role; a pasted paragraph repeated.
Would not catch: a single-letter symbol (R, s, u, m, P, C, gamma, theta, kappa)
  reused in a retired meaning, since those letters keep other meanings and
  only a reader can tell which is meant; two copies of a block that differ in
  even one character; a backslash error inside math.
"""
import re
import sys
from collections import Counter

FENCE = '`' * 3   # built at run time so this file can itself be shown in a fenced block

path = sys.argv[1]
txt = open(path).read()
ndef = 0

# ---- round-2 checks ----
prose = re.sub(FENCE + r'.*?' + FENCE, '', txt, flags=re.S)
tags = set(re.findall(r'\\tag\{([A-C0-9.][0-9a-z.]*)\}', prose))
refs = set(re.findall(r'\(([ABC]\d+[a-c]?|0\.1)\)', prose))
unres = sorted(refs - tags)
print(f"tags: {len(tags)}  unresolved references: {unres}")
ndef += len(unres)
noinline = re.sub(r'`[^`]*`', '', prose)
nomath = re.sub(r'\$\$.*?\$\$', '', noinline, flags=re.S)
nomath = re.sub(r'\$[^$\n]*\$', '', nomath)
us = len(re.findall(r'_', nomath))
print(f"underscores outside math/code: {us}")
ndef += us
bad = [m.group(0) for line in prose.split('\n') if line.startswith('|')
       for m in re.finditer(r'\$[^$]*\$', line) if '|' in m.group(0)]
print(f"table-row math containing '|': {len(bad)}")
ndef += len(bad)

# ---- L1 duplicate fenced blocks ----
blocks = re.findall(FENCE + r'[a-z]*\n(.*?)' + FENCE, txt, flags=re.S)
dups = [(b.split('\n', 2)[:2], n) for b, n in Counter(blocks).items() if n > 1]
print(f"L1 fenced blocks: {len(blocks)}; contents occurring more than once: {len(dups)}")
for head, n in dups:
    print(f"   x{n}: {head}")
ndef += len(dups)

# ---- line-wise scan with section tracking (L2, L3) ----
# Fenced code and display math are blanked (newlines kept, so line numbers stay right).
blank = lambda m: '\n'*m.group(0).count('\n')
nofence = re.sub(FENCE + r'.*?' + FENCE, blank, txt, flags=re.S)
nodisp = re.sub(r'\$\$.*?\$\$', blank, nofence, flags=re.S)
retired = {r'P_u': 'P_u', r'\\rm\b': r'\rm', r'E_\{\\mathrm q\}': 'E_q', r'V_\{\\max\}': 'V_max',
           r'\\kappa_1': 'kappa_1', r'\\lambda_0': 'lambda_0', r'U_R': 'U_R', r'\$m\$-point': 'm-point',
           r"R\(r'\)": "R(r')", r'\\mathbb 1': 'mathbb 1', r'\\square': 'square', r'\(W_lR\)': 'W_lR',
           r'g_s\(': 'g_s', r'\\theta\^': 'theta^'}
l2 = []; l3 = []; l3_allowed = 0
section = None
for i, (L, Ld) in enumerate(zip(nofence.split('\n'), nodisp.split('\n')), 1):
    m = re.match(r'## (\d+)\.', L)
    if m:
        section = int(m.group(1))
    # L2: prose only (no fenced code, display math, inline math or inline code)
    Lm = re.sub(r'`[^`]*`', '', Ld)
    Lm = re.sub(r'\$[^$]*\$', '', Lm)
    for mm in re.finditer(r'\\', Lm):
        if L.startswith('|') and Lm[mm.start() + 1:mm.start() + 2] == '|':
            continue
        l2.append((i, Lm[max(0, mm.start() - 40):mm.start() + 25]))
    # L3: everything outside fenced code and inline code, math included
    Lc = re.sub(r'`[^`]*`', '', L)
    for pat, name in retired.items():
        for mm in re.finditer(pat, Lc):
            if section in (10, 11) or (L.startswith('| $') and 'r2' in L):
                l3_allowed += 1
            else:
                l3.append((i, name, Lc[max(0, mm.start() - 50):mm.start() + 30]))
print(f"L2 backslashes in prose outside math/code (table '\\|' excepted): {len(l2)}")
for i, ctx in l2[:20]:
    print(f"   line {i}: {ctx!r}")
print(f"L3 retired symbols outside history contexts: {len(l3)} (in history contexts: {l3_allowed})")
for i, name, ctx in l3[:20]:
    print(f"   line {i}: {name}: {ctx!r}")
ndef += len(l2) + len(l3)

# ---- L4 repeated prose paragraphs ----
paras = [p.strip() for p in re.split(r'\n\s*\n', prose) if len(p.strip()) > 80]
rep = [(p[:70], n) for p, n in Counter(paras).items() if n > 1]
print(f"L4 prose paragraphs (>80 chars): {len(paras)}; occurring more than once: {len(rep)}")
for head, n in rep:
    print(f"   x{n}: {head!r}")
ndef += len(rep)

print(f"defects: {ndef}")
sys.exit(1 if ndef else 0)
```

Output on `answer-2.md` (positive control):

`out/lint_answer2.out`:

```text
tags: 45  unresolved references: []
underscores outside math/code: 0
table-row math containing '|': 0
L1 fenced blocks: 36; contents occurring more than once: 1
   x2: ['"""', 'check_a.py -- checks for part (a) of P003.S04.']
L2 backslashes in prose outside math/code (table '\|' excepted): 2
   line 423: '\'s constant (specialfunctionswiki, page \\"Digamma at 1/2\\"; the D'
   line 423: 'cialfunctionswiki, page \\"Digamma at 1/2\\"; the DLMF equation num'
L3 retired symbols outside history contexts: 1 (in history contexts: 14)
   line 819: lambda_0: '\\beta$ are inverse squared lengths and $\\mathcal N\\lambda_0^3$ is dimensionless.'
L4 prose paragraphs (>80 chars): 238; occurring more than once: 0
defects: 4
```

Output on `answer-3.md`:

`out/lint_answer3.out`:

```text
tags: 45  unresolved references: []
underscores outside math/code: 0
table-row math containing '|': 0
L1 fenced blocks: 42; contents occurring more than once: 0
L2 backslashes in prose outside math/code (table '\|' excepted): 0
L3 retired symbols outside history contexts: 0 (in history contexts: 15)
L4 prose paragraphs (>80 chars): 250; occurring more than once: 0
defects: 0
```

---

## 5. Result

(a) For $0 < u < \tau$, $D, \tau > 0$, and all $\mathbf x, \mathbf x' \in \mathbb R^3$, the normalised inner integrand $\rho_0(\mathbf x,\mathbf y;u)\rho_0(\mathbf y,\mathbf x';\tau-u)/\rho_0(\mathbf x,\mathbf x';\tau)$ is the Gaussian density of $\mathbf y$ with

$$
\text{mean } \mathbf m(u) = \frac{(\tau-u)\,\mathbf x + u\,\mathbf x'}{\tau},\qquad \text{covariance } \frac{2D\,u(\tau-u)}{\tau}\,\mathbf 1_3,
$$

(A6)–(A7). For each $u$, the inner integral divided by $\rho_0(\mathbf x,\mathbf x';\tau)$ is therefore $\mathbb E[V(\mathbf Y_u)]$ with $\mathbf Y_u$ distributed this way. Confidence: high. What would lower it: none of the three independent checks leaves room.

(b) For $V = -q^2/r$ ($q^2 > 0$; for $q^2 < 0$ read $|I_V|$):

- One-dimensional form (B7): $I_V(\mathbf x,\mathbf x') = -\tfrac12q^2\sqrt{\tau/D}\int_0^\pi d\varphi\,h\big(|\cos^2\tfrac\varphi2\,\mathbf x + \sin^2\tfrac\varphi2\,\mathbf x'|/(\sqrt{D\tau}\sin\varphi)\big)$, with $h(z) = \operatorname{erf}(z)/z$ and $h(0) = 2/\sqrt\pi$. The integrand is bounded by $2/\sqrt\pi$ and continuous on $(0,\pi)$.
- Finite everywhere, including $\mathbf x = \mathbf x' = 0$. $I_V$ is continuous, symmetric and rotation invariant.
- Value at the origin (B10): $I_V(0,0) = -q^2\sqrt{\pi\tau/D}$ (hydrogen: $-\sqrt{2\pi\tau}$).
- Uniform bound (B11): $-q^2\sqrt{\pi\tau/D} \le I_V < 0$. It is sharp, with equality only at the origin. Hence $\rho_0 \le w \le e^{q^2\sqrt{\pi\tau/D}}\rho_0$.
- As $|\mathbf x|, |\mathbf x'| \to 0$, (B14)–(B15): $I_V = -q^2\sqrt{\pi\tau/D} + (q^2/2D)(|\mathbf x| + |\mathbf x'|) + O(q^2\sqrt{\tau/D}\,\epsilon^2)$ with $\epsilon = \max(|\mathbf x|,|\mathbf x'|)/\sqrt{D\tau}$. The remainder has the explicit bound (B15), and the diagonal is known in closed form (B13). The linear term is a cusp whose coefficient equals Kato's $q^2/2D$.
- As $|\mathbf x|, |\mathbf x'| \to \infty$: $I_V = I_{\mathrm{cl}} + O(e^{-d^2/D\tau})$, with $I_{\mathrm{cl}} = -(q^2\tau/|\boldsymbol\Delta|)\ln\frac{|\mathbf x|+|\mathbf x'|+|\boldsymbol\Delta|}{|\mathbf x|+|\mathbf x'|-|\boldsymbol\Delta|}$ (B16)–(B17), where $d$ is the distance from the nucleus to the segment. At fixed $\boldsymbol\Delta$ this is $\simeq -2q^2\tau/(|\mathbf x|+|\mathbf x'|)$ (B18). In general $|I_V| = O(\ln M/M)$ with $M = \min(|\mathbf x|,|\mathbf x'|)$ (B20), and the logarithm is attained for $\mathbf x' = -\mathbf x$ (B19).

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
- Low for the s-state coefficient $c_s \approx 0.24$–$0.28$.

---

## 6. Convergence check

Does the derivation reproduce the declared result?
- (a): yes. The mean and covariance are those declared in §1.
- (b): the erf form declared in §1 is reproduced. The value at the origin, the bound and the asymptotics were not part of my declared prior. They were obtained during planning and re-derived here, so there is no independent prior to compare them with.
- (c): partly.
  - The declared expectation (asymptotic order $3/2$ for s, $2$ for $l\ge1$, coefficient $(D\tau^2/12)\langle|\nabla V|^2\rangle$ for $l\ge1$, $E_{1s}(\tau) > -\tfrac12$) is consistent with the data, but only after extrapolation.
  - In the requested range, $\tau \in [1/32, 1/2]$, the measured effective orders (1.0–1.3 for s, 1.74–1.90 for p) are clearly not the declared ones. I had not anticipated how slowly the asymptotic regime is reached.
  - I report both. I believe the data for what they show directly: the effective exponents. The asymptotic numbers I hold at medium confidence, for the reason in §5.
  - The heuristic behind my expectation is the following, and it is [?] (not derived to the standard of §3). The exact kernel is $\rho = \rho_0\mathbb E e^{-S}$ with $S = \int_0^\tau V(\mathbf B_u)du$. The cumulant expansion gives $\rho = w\,e^{\frac12{\mathrm{Var}}S - \dots}$. For smooth $V$, ${\mathrm{Var}}\,S \simeq |\nabla V|^2\int_0^\tau\!\int_0^\tau 2D\min(u,u')(\tau-\max(u,u'))/\tau\,du\,du' = D\tau^3|\nabla V|^2/6$. So $w \simeq \rho\,e^{-D\tau^3|\nabla V|^2/12}$, i.e. $T_\tau \simeq e^{-\tau(H + D\tau^2|\nabla V|^2/12)}$, and first-order perturbation theory gives $\Delta E \simeq (D\tau^2/12)\langle|\nabla V|^2\rangle$.
  - For Coulomb, $\langle r^{-4}\rangle$ diverges for s states. Cutting the integral at $r \sim \sqrt{D\tau}$ gives $\tau^2/\sqrt\tau = \tau^{3/2}$, with weight $|\psi(0)|^2$. This is what the data show asymptotically ($1/n^3$ scaling, $p\to3/2$), but the heuristic itself is not a derivation.

Steps that someone who did not know the target might not have chosen as I did:
1. The substitution $t = \sin^2(\varphi/2)$ in (B6). Motivation: $b \propto [t(1-t)]^{1/2}$, and this is the standard substitution that removes inverse-square-root end-point singularities. Any substitution with $dt \propto [t(1-t)]^{1/2}d\varphi$ would do. Not forced, but natural.
2. Craig's identity in the diagonal closed form (B12)–(B13). I recognised $\int e^{-y^2/\sin^2\varphi}d\varphi$ as Craig's integral, and someone who did not would not find the closed form this way. The closed form is not needed for the leading behaviour, though: (B13a) needs only $\mathcal F' = \sqrt\pi\operatorname{erfc}$ and $\mathcal F(0) = 0$, which follow from (B5) by direct differentiation.
3. The decomposition (B13b), comparing $J(\mathbf x,\mathbf x')$ with $\tfrac12J(\mathbf x,\mathbf x) + \tfrac12J(\mathbf x',\mathbf x')$. I chose it because the planning boundary-layer computation had told me that each end of the bridge contributes $-|\mathbf x|/2D\tau$ independently and that the diagonal is exactly solvable. It is engineered for the known form of the answer. Its validity does not depend on that: the bound (B13c) is proven, and B5 checks (B14)–(B15) numerically down to $\epsilon = 10^{-5}$.
4. The variable $v$ in (C6). Motivation: $\rho_0 \propto e^{-|\mathbf x-\mathbf x'|^2/4D\tau}$ concentrates the $\mu$-integral near $\mu = 1$ with width $2D\tau/rr'$, and $v$ makes that weight $e^{-v}$. Not forced; C2 checks it against the plain $\mu$ form.
5. The far-field threshold (36, i.e. $\operatorname{erfc}6$) and the panel length $1.4\sqrt\tau$: tuning, verified by C4 and by the grid variants.
6. Aitken extrapolation of the local exponents. I chose it after seeing that the increments decay geometrically. A person expecting, for example, $\tau^{3/2}\ln\tau$ asymptotics would have fitted a different form and could have reported a different number. The three three-term model fits in `analyze_small.py` all fail by $10^5$–$10^8$ times the numerical uncertainty, so none of them is preferred by the data. This is the least forced step of the answer.
7. The harmonic potential as the control, and the generating-function derivation of its spectrum: standard choices, made because the Gaussian kernel is exactly solvable.
8. (Round 2) The pair $g_\pm = |\mathbf y| \pm y_\parallel$ in the derivation of (B16). It is chosen because its logarithmic derivative is $\pm\delta/|\mathbf y|$, which is what makes $\int dt/|\mathbf y|$ elementary. Using both signs is forced by the collinear configuration of audit F1.2(1), where one of the two vanishes identically. The final formula is the one carried over from round 1; the route is new. B6(iii) checks the formula against direct quadrature in that configuration, independently of the route.

Would the derivation still run if the standard result were slightly different?
- (a), (b): the numerical checks compare with the problem's definition, not with my formulas. B2 compares (B7) with the three-dimensional definition at $10^{-13}$, and A2 and A3 compare the moments with raw kernels and raw paths. A changed power or factor would be caught: doubling the variance gives an 11.5 % discrepancy in B2, and a factor-2 covariance error gives $z = 277$ in A3. A different linear coefficient in (B14) would fail B5's direct slope measurement ($2.56756757$ against $q^2/2D = 2.56756757$).
- (c): the order is measured, not assumed, so a different true order would appear in Table 6. Where the conclusion could break unnoticed is the extrapolation. If the s-state asymptotics were $\tau^{3/2}\ln(1/\tau)$, the local exponents would approach $3/2$ with increment ratios tending to 1. Observed: a steady $0.884$–$0.887$ over six steps, which argues against a leading logarithm but cannot exclude subleading logarithms. If the $l\ge1$ coefficient were $(D\tau^2/24)$ or $(D\tau^2/6)\langle|\nabla V|^2\rangle$, the 3d ratio would come out $2$ or $0.5$ rather than $1.0006$, and I would have noticed.

---

## 7. Risk register

| Item | Tag | What it is | What happens if it is wrong |
|---|---|---|---|
| R1 | [R] | Feynman–Kac representation of $e^{-\tau H}$ for the Coulomb potential (§3.3.4); no locator retrieved. | Only the check (C10) loses its basis. No result changes. |
| R2 | [R] | Partial-wave content $l = N, N-2, \dots$ of the isotropic-oscillator shell, used for the expected values (C14) of the control. | The control would have failed (it passes at $10^{-14}$, and the mislabelled variant fails by 12 %). Low risk. |
| R3 | [S], {ver: tool} | $\psi(\tfrac12) = -\gamma_{\mathrm E} - 2\ln2$, in the constant of (B19); source: specialfunctionswiki, "Digamma at 1/2" (retrieved in round 2). The DLMF equation number could not be retrieved and is not cited (round 1 used an ad-hoc status string, audit F1.4(3)). | Only the $O(1)$ constant in (B19) would change. B6(ii) confirms the constant numerically: the bracket difference falls to $2.5\times10^{-7}$ at $\kappa = 1000$. |
| R4 | [A3] | Truncation to $[0,R]$, load-bearing for every number in (c). | Eigenvalues would depend on $R$. Measured: $\le 1.3\times10^{-13}$ between $R = 70$ and $80$; $5\times10^{-13}$ between $R = 40$ and $80$ for 1s, 2s, 2p. |
| R5 | [A4] | The top eigenvalues of each $\mathcal K_l$ are the bound states, labelled by node count (the prompt's definition of $n$). | Mislabelled states. Guarded by assertions on node counts in every run. |
| R6 | [A1] | Attractive sign, used to apply Tonelli without a finiteness assumption. | For $q^2 < 0$ every statement holds with $\vert I_V\vert $ and reversed sign. Not load-bearing. |
| R7 | model | Aitken extrapolation assumes geometric convergence of the local-exponent increments; it carries the asymptotic orders $3/2$ and $2$. | The asymptotic orders could differ, e.g. through log corrections at smaller $\tau$. The effective-exponent table stands regardless. |
| R8 | model | The s-state coefficient $c_s \approx 0.24$–$0.28$ comes from a drifting Aitken sequence. | The coefficient is simply not determined. Nothing else rests on it. |
| R9 | [A] | Numerical cut-offs not varied in the convergence study: band cut $(r-r')^2/4D\tau \le 40$, $v \le 46$, and the series for $h$ at $z < 10^{-4}$. | Analytic bounds: neglected entries $< e^{-40}$ relative and truncated $v$-weight $< e^{-46}$, both far below $\Upsilon$; the series error is $< 10^{-25}$. A coding error in applying the cuts would not be caught by the variants, but would be caught by the harmonic control (same cuts) and by the exploratory run (different grid). |
| R10 | [?] | That the spectrum of $T_\tau$ above 1 is discrete and corresponds one-to-one to the hydrogen bound states, and that the essential spectrum lies in $[0,1]$. Not proven here. | Conceptual. The box computation does not depend on it, but the phrase "eigenvalue corresponding to a bound state" does. |
| R11 | [?] | The second-cumulant heuristic for the coefficient (§6). | It is used only to interpret the data, not to produce any reported number. |
| R12 | obs. | $E_{nl}(\tau) > E_n$ and $E_{ns} > E_{np} > E_{nd}$ for excited states are observed, not proven. Only 1s is covered by (C10). | Statement downgraded to an observation. |
| R13 | [R] | $\int_{-1}^1e^{z\mu}P_l(\mu)d\mu = 2i_l(z)$, used only as a reference value in C1. Tagged [R] directly in round 2 (audit F1.4(1)). The related identity for $j_n$ (DLMF 10.54.2) was retrieved; the step to $i_n$ was not. | C1's Bessel reference would be wrong. Its agreement with the direct $\mu$-sum at $10^{-12}$ wherever there is no cancellation makes this unlikely. Nothing in the result depends on it. |
| R14 | [R] | Completeness of the Hermite functions in $L^2(\mathbb R)$, and the majorant that justifies applying $\mathcal G$ term by term to the generating series (§3.3.5; audit F1.4(2)). | (C13) might be only part of the spectrum of $\mathcal G$. The control's pass/fail verdict does not depend on this: extra eigenvalues above the predicted ones would make it fail, not pass. |
| R15 | [R] | Weierstrass approximation theorem, used in the $L^2$ justification of (C3) (round 2, audit F1.2(3)). | The termwise integration in (C3) would need another argument. C3 checks the resulting normalisation numerically ($\le 6\times10^{-13}$ with 31 partial waves). |
| R16 | code | `check_a.py` (frozen §4.2) takes Python's built-in `max` of three z-scores in A3. That would hide a NaN in the second or third position; the same pattern as audit F1.3(2) in `check_b.py`, which the audit did not flag here. | Each of the fifteen printed values is a numpy maximum over components, which propagates NaN, and all are finite in the round-2 and round-3 outputs (§4.2), so the runs are unaffected. The frozen script was not edited; see §10. |
| R17 | numerics | `scipy.integrate.quad` warnings in the checks of (b) (audit F1.3(3)). Round 1 showed only the first warning per source line. | Round 2 records every warning and re-evaluates every warned call of the code under test with mpmath at 30 and 40 digits, retaking the B5/B7 verdicts with those values (§4.3). |
| R18 | numerics | `I_classical` (the coded (B16), used only in checks) loses about $10^{-12}$ relative accuracy in $S - \delta$ when the segment ends very close to the nucleus on the same ray. B6(iii) failed 1 of 4 at $\mathbf x' = 10^{-6}\mathbf x$, but the diagnostic shows the reference quadrature, not the closed form, to be the less accurate side. | No reported number uses `I_classical`. Production uses the log1p form inside `radial_kernels` only where $\min(r,r')^2 \ge 36D\tau + D\tau\,v_{\mathrm{cut}}$, which C4 verifies to $4\times10^{-16}$. |
| R19 | process | The document is assembled from fragments with file placeholders, and in round 2 the lint's hits were read by eye. That let three presentation defects through (audit F2.1): a placeholder expanded twice in §4.2; a retired symbol in §4.1, which the round-2 lint did flag but which I took for one of the intended history mentions; and a stray escape before (B19). | Presentation only: no equation, statement or number was affected. Round 3's `lint_doc.py` fails automatically on these defect types and separates history mentions from real uses; its positive control on `answer-2.md` finds exactly the three F2.1 items (§4.10). It cannot judge a single-letter symbol reused in an old meaning. |

No result rests on an [R] alone.

---

## 8. Sources

Statuses are one of {ver: tool | human | no}, as `CONVENTIONS.md` §2 requires (round 1 used an ad-hoc string for one entry, audit F1.4(3)). "Retrieved in round 1" means retrieved earlier in this same conversation, on 2026-11-13. The audit independently re-confirmed those DLMF entries.

### Used

- DLMF eqs. 7.2.1 and 7.2.2 (definitions of $\operatorname{erf}$, $\operatorname{erfc}$). {ver: tool} Retrieval note (round 1): dlmf.nist.gov is not on this session's fetch allowlist. A web search returned the DLMF search page, which quotes "7.2.1 erf z = 2/√π ∫₀^z e^{−t²} dt" and "7.2.2 erfc z = … = 1 − erf z". The MaRDI portal page "DLMF:7.2.E2" gives the same formula.
- DLMF eq. 14.17.6 (orthogonality of Ferrers functions; with $m = 0$, $\int_{-1}^1P_lP_n\,dx = \delta_{ln}/(n+\tfrac12)$). {ver: tool} Retrieval note (round 1): MaRDI portal item Q5584, "DLMF:14.17.E6".
- DLMF eq. 14.30.8 (orthonormality of $Y_{lm}$). {ver: tool} Retrieval note (round 1): MaRDI portal item Q5667, "DLMF:14.30.E8".
- DLMF eq. 14.30.9 (addition theorem). {ver: tool} Retrieval note (round 1): fetched portal.mardi4nfdi.de/wiki/Formula:5668, labelled DLMF 14.30.E9.
- DLMF eq. 18.12.15 (Hermite generating function), used in §3.3.5. {ver: tool} Retrieval note (round 2): MaRDI portal page "DLMF:18.12.E15" (Formula:6354) gives $e^{2xz-z^2} = \sum_{n=0}^\infty\frac{H_n(x)}{n!}z^n$.
- specialfunctionswiki, page "Digamma at 1/2", `https://specialfunctionswiki.org/index.php/Digamma_at_1/2`, used in (B19). {ver: tool} Retrieval note (round 2): the page states $\psi(\tfrac12) = -\gamma - 2\log(2)$ with $\gamma$ the Euler–Mascheroni constant. It replaces round 1's "DLMF §5.4(ii)", whose equation number I could not retrieve. The value is also confirmed numerically by B6(ii).
- Feynman–Kac formula for Coulomb-type potentials (§3.3.4). [R] {ver: no}. No locator. Used only for the check (C10).
- Shell structure of the isotropic harmonic oscillator ($N = 2n_r + l$). [R] {ver: no}. No locator. Used only for the expected values of the control, and tested by it.
- Completeness of the Hermite functions in $L^2(\mathbb R)$, and the coefficient-sign majorant for the generating series (§3.3.5). [R] {ver: no}. Not load-bearing for the control's verdict (R14).
- Weierstrass approximation theorem (§3.3.2, justification of (C3)). [R] {ver: no}. Checked through the numerical reconstruction C3 (R15).
- $\int_{-1}^1e^{z\mu}P_l(\mu)\,d\mu = 2i_l(z)$ (reference value in C1 only). [R] {ver: no} (R13).

### Consulted

- "Fonctions spéciales et polynômes orthogonaux: cours et exercices corrigés", arXiv:2011.06410, §5.1.5, eq. (5.11) (Legendre orthogonality); the author was not shown in the retrieved snippet and I do not supply one. {ver: tool} (round 1). Corroboration of DLMF 14.17.6 only.
- DLMF eq. 10.54.2, $\mathsf j_n(z) = \frac{(-i)^n}{2}\int_0^\pi e^{iz\cos\theta}P_n(\cos\theta)\sin\theta\,d\theta$. {ver: tool} Retrieval note (round 2): MaRDI portal Formula:4457. Consulted while trying to upgrade the C1 identity from [R]; I did not retrieve the relation that carries it over to $i_n$, so C1's identity stays [R].
- Audit report 1 (Gemini, version unknown, 2026-11-25). The source of the corrections listed in §10; not a physics source. Its own recomputations are not relied on.
- Audit report 2 (Gemini, version unknown, 2026-11-26). The source of the cleanup listed in §11; not a physics source. Its symbolic re-checks and its web check of DLMF 18.12.15 are not relied on.
- Not retrieved and not consulted, per §5 of the prompt: Kole and De Raedt, Phys. Rev. E 64, 016704 (2001), arXiv:physics/0102015, and the GitHub repository `AndresMotta77/Introduccion_Fisica_Teorica`.

---

## 9. Open questions

1. An analytic derivation of the $\tau^{3/2}$ s-state term, and of its coefficient $c_s$ (data: roughly $0.24$–$0.28$, i.e. $\Delta E_{ns} \approx c_s\tau^{3/2}/n^3$). This needs a boundary-layer analysis of $w$ against the exact short-time Coulomb kernel within $r \lesssim \sqrt{D\tau}$ of the nucleus. Method: matched asymptotics with the known small-$r$ structure of the exact density matrix; check against the numbers in Tables 2 and 4.
2. A proof of the asymptotic orders, $3/2$ for s and $2$ for $l\ge1$, at the level of an operator estimate on $T_\tau - e^{-\tau H}$ restricted to angular momentum $l$. Method: Kato-class perturbation estimates; possibly the second-cumulant bound with a cut-off near the nucleus.
3. Data for $n = 3$ at $\tau < 1/32$. This needs $R \gtrsim 60$ and about $10^4$ radial grid points, i.e. a banded shift-invert eigensolver instead of dense `eigh`. It would turn the drifting 3s and 3p Aitken limits ($1.509$, $2.017$) into settled numbers.
4. An independent discretisation of $\mathcal K_l$, e.g. Galerkin in a Laguerre basis. All Nyström variants share the band cut, the $v$-cut and the same kernel routine, so this would remove the residual possibility (R9) of a systematic error common to all of them.
5. Spectral theory of $T_\tau$ (R10): that the essential spectrum is $[0,1]$ (or contained in it), and that the eigenvalues above 1 are in one-to-one correspondence with the hydrogen levels for small $\tau$.
6. Whether the observed ordering $E_{ns}(\tau) > E_{np}(\tau) > E_{nd}(\tau) > E_n$ can be proven, for example by a Perron–Frobenius argument in each partial wave (the $l\ge1$ kernels are not positive, so (C10) does not extend directly).
7. (B14) is proven for both arguments small. Whether the non-analytic part of $I_V$ near $\mathbf x = 0$ is exactly $(q^2/2D)|\mathbf x|$ for arbitrary fixed $\mathbf x'$ (the Kato cusp in one argument) would need a version of the bound (B13c) with $\mathbf x'$ large. Round 2 adds numerical evidence (B7, §4.3). At fixed $\mathbf x' = (2, 0.5, -0.3)\sqrt{D\tau}$, the symmetrised slope $[I_V(\mathbf x,\mathbf x') + I_V(-\mathbf x,\mathbf x') - 2I_V(0,\mathbf x')]/2|\mathbf x|$ approaches $q^2/2D$ as $|\mathbf x| \to 0$ in three directions; see the B7 output for the numbers. The symmetrisation removes the analytic linear term $\mathbf x\cdot\nabla_{\mathbf x}I_V$. A proof is still missing. Method: split (B5) at $t = \tfrac12$ as in (B13b), and on $[\tfrac12,1]$ use that $a(t)$ stays bounded away from $0$ when $\mathbf x'$ is fixed and nonzero.

## 10. Response to audit 1

Audit 1 returned `ACCEPT-WITH-FIXES` with five MINOR findings and one NIT. I checked each claim against the round-1 files before acting. All six are accepted; F1.6 is accepted in part, with the reason given. No finding is rejected. Nothing in the frozen list was changed in content. The localized edits made inside frozen sections are listed after the table.

| id | severity | decision | what changed | where |
|---|---|---|---|---|
| F1.1 | MINOR | accepted | Confirmed: §3.4 cited "(C11)" (the Rayleigh bound) for the numerical uncertainty, which is (C9). Now cites (C9), and the uncertainty symbol is $\Upsilon$ (see F1.5). | §3.4, first paragraph |
| F1.2 | MINOR | accepted (all three parts) | (1) Confirmed by hand: for $\mathbf x' = c\,\mathbf x$, $0<c<1$, both the numerator and denominator of the round-1 intermediate ratio vanish; the antiderivative's argument is identically zero. (B16) is now derived through the pair $g_\pm = \vert\mathbf y\vert \pm y_\parallel$. Each satisfies $g_\pm' = \pm\delta g_\pm/\vert\mathbf y\vert$, so it is either identically zero or positive on the whole segment, and at least one of the two is positive in every configuration that excludes the origin. The final formula is unchanged. New check B6(iii) compares it with direct quadrature in that configuration (and three others) and prints the vanishing round-1 numerator and denominator. (2) (B20) case (iii) now writes out: $\delta > \sqrt3M$; the containment $[t_*-\varepsilon_{\mathrm c}, t_*+\varepsilon_{\mathrm c}] \subset [0,1]$; the convexity argument for the window integral of $1/b$; the explicit integration of $1/(\delta\vert t-t_*\vert)$ over the outer intervals; the bound $t_*(1-t_*) \le \tfrac14$; the factor $2/\sqrt\pi$ from Lemma 1(i); and the monotonicity threshold $e^{1-1/\sqrt\pi}\sqrt{D\tau} = 1.546\sqrt{D\tau}$. Cases (i), (ii) and $\boldsymbol\Delta = 0$ are also written out. The intermediate bound is slightly sharper (by $-2\ln2/\delta$); (B20) as stated is unchanged. (3) (C3) now carries two justifications: Fubini for splitting $d^3x'$, with the absolute-integrability estimate from (B11); and $L^2(S^2)$ convergence of the Legendre series, which licenses termwise integration against $Y_{lm}$, with completeness via the Weierstrass theorem tagged [R] (R15). | §3.2.5, (B16), (B20); §3.3.2, after (C3); §4.3 B6(iii) |
| F1.3 | MINOR | accepted | (1) Every [N] check in §4.3, §4.4, §4.7 and §4.8 now states what it would not catch. This includes that C2 and C3 call the code under test's own `I_coulomb_gl` on the reference side, and that C4 cannot see errors in the code shared by both branches. (2) Confirmed that `max(0.0, nan)` returns `0.0` and `nan > 0` is `False`. Every pass/fail comparison in `check_b.py`, `check_c_kernel.py` and the inequality checks of `analyze.py` is now guarded with `np.isfinite`, NaN counting as failure. B6(ii) and C3, which had no pass criterion, now have one. The same unguarded pattern exists in `check_a.py` A3 (frozen §4.2), which the audit did not list. I did not edit the frozen script. In its re-run output each of the fifteen printed values is a numpy maximum (which propagates NaN), and all are finite, so the run is unaffected (R16). (3) Confirmed: round 1's B5 printed one `IntegrationWarning`. Python's default filter shows only the first warning per source line, so round 1 could not tell how many calls warned. `check_b.py` now records every warning by section. Every warned call of the code under test is re-evaluated with an independent mpmath quadrature at 30 and 40 digits, and the B5 and B7 verdicts are re-taken with the mpmath values; §4.3 reports the counts and the differences. | §4.3–§4.8; `check_b.py`, `check_c_kernel.py`, `analyze.py` |
| F1.4 | MINOR | accepted | (1) The C1 Bessel identity is now tagged [R] directly (R13). I tried to upgrade it: DLMF 10.54.2 for $\mathsf j_n$ was retrieved, but not the step to $i_n$, so it stays [R]. (2) In §3.3.5 the Hermite generating function is now [S] with locator DLMF 18.12.15 {ver: tool} (retrieved this round via MaRDI). Completeness of the Hermite functions and the majorant for termwise application are tagged [R] (R14). The text explains why the control's verdict does not depend on completeness. (3) Every source status is now one of {ver: tool \| human \| no}. For $\psi(\tfrac12)$ I cite a page I could actually read, specialfunctionswiki "Digamma at 1/2" {ver: tool}, and drop the DLMF section locator whose equation number I could not retrieve. | §3.3.5; §4.4; §7 R3, R13, R14; §8 |
| F1.5 | MINOR | accepted | All five overloads removed: $R$ is now the box radius only (rotation $Q$, radial factor $\chi$, exact hydrogen functions $R_{nl}$ with subscripts); $s$ is now $\tau-u$ only (generating variable $\zeta$); $\gamma$ is now the angle only (Euler $\gamma_{\mathrm E}$, oscillator $\nu$); $u$ is now the time only (uncertainty $\Upsilon$); $P_l$ is now Legendre only (bridge marginal $\Pi_u$, panel length $\ell_{\mathrm{pan}}$). I found further clashes the audit did not list and removed them too: nodes per panel $m$ against the magnetic index (now $n_{\mathrm{pan}}$); $\kappa$ in (B19) against $\kappa_1$ (now $\mathcal G$); $\theta$ against the oscillator ratio (now $\Theta$); $\lambda_0$ against $\lambda_{nl}$ (now $\lambda_{\mathrm G}$); $V_{\max}$ against $V$ (now $v_{\mathrm{cut}}$); $E_{\mathrm q}$ against $E_n$ (now $I_{\mathrm q}$); $C$ (s-coefficient) against the Schur constant (now $c_s$). The symbol table now lists every symbol, including those the audit named as missing. | §2.2 and throughout |
| F1.6 | NIT | partial | Accepted: captions and headers of Tables 1–7 are now in math mode, generated by `make_tables.py` (numbers unchanged); the repository slug is in a code span; `\rm` is replaced by `\mathrm`, `\mathbb 1` by `\mathbf 1`, and the end-of-proof square by words; the `make_tables.py` docstring cites §3.4; the unused weight array in `analyze_small.py` is removed. The claim that the small-$r'$ factor of $K_l$ is "a polynomial" is withdrawn, and the text now says what is known (a bounded factor with a term linear in $r'$ for $l=0$) and what is only supported empirically (spectral convergence under $n_{\mathrm{pan}}$). Partly contested: restricting macros to `amsmath`/`physics`/`siunitx` is not in `prompt0.md` or `CONVENTIONS.md`. $\mathbb R$, $\gtrsim$ and $\lesssim$ are standard `amssymb` and are kept, with the package requirement now stated in §2.1, as the finding's test allows ("or package requirements noted if unavoidable"). | §2.1; §3.3.3; §3.4 tables; §8; `make_tables.py`, `analyze_small.py` |

Localized edits inside frozen sections. These are all symbol or macro renames (F1.5, F1.6) or source-status changes (F1.4) that the audit itself named as permitted; no equation, statement or number changed:
- §3.1 and §3.2.1–§3.2.4: $P_u \to \Pi_u$; $R \to Q$ in the rotation-invariance sentence; $R \to \chi$ in the Kato-cusp remark; `\rm` and `\mathbb 1` replaced.
- §3.2.5 (B17)–(B19): $E_{\mathrm q} \to I_{\mathrm q}$; $\gamma \to \gamma_{\mathrm E}$; the $\psi(\tfrac12)$ citation changed per F1.4(3).
- §3.3.1–§3.3.2: $R \to Q$, $U_R \to \mathcal U_Q$, $R(r) \to \chi(r)$, $V_{\max} \to v_{\mathrm{cut}}$. The sentence about the `radial_kernels` docstring now says that the docstring is corrected (executable code unchanged, verified by comparing syntax trees with docstrings stripped).
- §4.2: the sentence "The run-1 code diff and run-1 output are reproduced below" now points to `answer-1.md`, because round-1 output is no longer carried forward. The new output is pasted.
- §4.5: the cusp ratio is written $R_{n0}'(0)/R_{n0}(0)$.
- §3.4 Tables 1–7: captions and headers only; every number is reproduced bit for bit by the round-2 re-run (§4.7).

New failure in round 2. The new collinear check B6(iii) failed 1 of 4 cases: at $\mathbf x' = 10^{-6}\mathbf x$ the closed form and the reference quadrature differ by $4.8\times10^{-12}$ against a tolerance of $10^{-12}$. I report the failure as run and did not change the check. A diagnostic with exact (50-digit) values from two independent routes shows the reference quadrature to be the inaccurate side ($5.3\times10^{-12}$). The coded closed form is off by $4.8\times10^{-13}$, from cancellation in $S - \delta$ (§4.3, R18). The formula (B16) is not in question.

Changes not requested by the audit:
- The production runs were re-run, and a comparison script (§4.7) shows the round-2 eigenvalues are identical to round 1.
- B7, a numerical test of the one-argument cusp, was added to support Open question 7.
- The `radial_kernels` docstring bound was corrected.

## 11. Response to audit 2

Audit 2 returned `ACCEPT` with one NIT, F2.1, made of three presentation items. I checked each item against `answer-2.md` before acting. All three are real, and F2.1 is accepted; no part of it is contested. I also scanned the whole of `answer-2.md` for further instances of the three defect types, with the extended lint of §4.10. It finds the three listed items and nothing else.

| id | severity | decision | what changed | where |
|---|---|---|---|---|
| F2.1 | NIT | accepted (all three items) | (1) Confirmed: the placeholder for `code/check_a.py` occurred twice in the §4.2 source, so the listing was printed before and after the note on R16. The second occurrence is removed. The order is now listing, note, output. (2) Confirmed: §4.1 item 1 still wrote $\mathcal N\lambda_0^3$; it now reads $\mathcal N\lambda_{\mathrm G}^3$. I checked that the sentence is true and not only renamed. $\mathcal N = (4\pi D\tau)^{-3/2}e^{-kD\tau^2/2}$ has units $L^{-3}$, and $\lambda_{\mathrm G} = \sqrt{\pi/(\alpha+\nu/2)}$ has units $L$ because $\alpha$ and $\nu$ are inverse squared lengths (§3.3.5). So $\mathcal N\lambda_{\mathrm G}^3$, the top eigenvalue in (C14), is dimensionless. The round-2 lint had printed this occurrence among three hits of the old symbol. I took all three for the intended history mentions (symbol table and §10) without checking each, which is how it survived (R19). (3) Confirmed: the citation before (B19) had a backslash before each of its two quotation marks. Both backslashes are removed. | §4.2; §4.1 item 1; §3.2.5, paragraph before (B19); §4.10; §7 R19 |

Localized edits inside frozen sections. No equation, statement, number or table changed:
- §3.2.5: the two backslashes (F2.1(3)).
- §4.2: the duplicate placeholder (F2.1(1)). §4.1 is not in the frozen list; its edit is F2.1(2).
- §4.2–§4.9: the required output asks for a re-run with the new output pasted, so the labels that name the round of each output now say round 3. The opening paragraph of §4 and the paragraphs of §4.7 and §4.8 now say what was re-run and what it was compared with. §4.9 is now the round-3 run log, and the round-2 log stays in `answer-2.md` §4.9. The descriptions of what changed in round 2 are kept, since they remain true of the code.
- §1: item 6 added (round-3 addendum). prompt0 §6 asks for a prior-knowledge declaration, and I have read a new audit since round 2. No existing item changed.
- §7: R16 now cites the round-3 output as well; R19 added. §8: audit report 2 added under Consulted. No physics source was added or removed.

Found in the final scan and not edited, because the section is frozen. §6, item (c), second bullet, says the measured effective orders "are clearly not the declared ones". prompt0 §6 asks the answer to avoid "clearly". Here the word qualifies a numerical comparison (1.0–1.3 and 1.74–1.90 against the declared 1.5 and 2), not an inference step, and nothing rests on it. The suggested replacement is "are not the declared ones". I raise it here rather than edit a frozen section.

Not frozen, also changed: the opening line and §0 (round number, date, audit-2 verdict, directories).

New in round 3, not requested by the audit:
- §4.10: `compare_r3.py`, which shows that every script is byte-identical to round 2 and every log identical apart from wall-clock timings. Its first run failed on a wall-clock column (B2, t[s]) that I had not normalised. Both runs and the change are reported there.
- §4.10: the extended `lint_doc.py`, with a positive control on `answer-2.md`.
- No script used in rounds 1–2 was edited. `compare_runs.py` was re-run as frozen; §4.7 explains that its printed label "round-2" refers to its input directory, which in this run holds the round-3 data.

