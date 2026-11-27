# P003.S04 — The Coulomb slice weight: finiteness and the hydrogen levels

Answer, round 1 (`answer-1.md`).

## 0. Run metadata

- Problem id: `P003.S04`
- Title: `The Coulomb slice weight: finiteness and the hydrogen levels`
- Date: 2026-11-13
- Solver: `claude-opus-5-5`, effort: not exposed to the model (to be filled in by the user), tools `code, web`, context `clean` (no project)
- Attachments: `CONVENTIONS.md` (v1.5)
- Templates: prompt0 `v1.3`, conventions `v1.5`
- Code and logs: every script and every log quoted in §4 is also delivered as a separate file (directory `code/`, `out/`).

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

---

## 2. Setup

### 2.1 Conventions

$\hbar = 1$. $\tau$ is an inverse energy, $D$ an energy times a length squared, $q^2$ an energy times a length; $\sqrt{D\tau}$ is a length and $q^2\sqrt{\tau/D}$ is dimensionless. In (a) and (b), $D$ and $q$ are general. In (c), $D = 1/2$, $q = 1$, lengths in bohr, energies in hartree. $\operatorname{erf}$ and $\operatorname{erfc}$ are defined as in DLMF eqs. 7.2.1–7.2.2: $\operatorname{erf} z = (2/\sqrt\pi)\int_0^z e^{-t^2}dt$, $\operatorname{erfc} = 1 - \operatorname{erf}$. $P_l$ is the Legendre polynomial and $Y_{lm}$ the orthonormal spherical harmonic (DLMF §14.30).

### 2.2 Symbol table

| Symbol | Meaning |
|---|---|
| $\mathbf x, \mathbf x', \mathbf y$ | points of $\mathbb R^3$; $r = \vert \mathbf x\vert $, $r' = \vert \mathbf x'\vert $ |
| $\rho_0(\mathbf x,\mathbf x';t)$ | free kernel $(4\pi D t)^{-3/2}e^{-\vert \mathbf x-\mathbf x'\vert ^2/4Dt}$ |
| $u \in (0,\tau)$, $s = \tau - u$ | intermediate time and its complement |
| $P_u(\mathbf y)$ | $\rho_0(\mathbf x,\mathbf y;u)\rho_0(\mathbf y,\mathbf x';s)/\rho_0(\mathbf x,\mathbf x';\tau)$ |
| $\mathbf m(u)$, $\sigma^2(u)$ | mean and per-component variance of $P_u$ |
| $b(u)$ | $\sqrt2\,\sigma(u) = 2\sqrt{D u(\tau-u)/\tau}$ |
| $t = u/\tau$, $\varphi$ | dimensionless time, and $t = \sin^2(\varphi/2)$ |
| $a$ | $\vert \mathbf m\vert $, distance of the bridge mean from the nucleus |
| $h(z)$ | $\operatorname{erf}(z)/z$, $h(0) = 2/\sqrt\pi$ |
| $J(\mathbf x,\mathbf x')$ | $-I_V/(q^2\tau)$ |
| $\rho_x, \rho_{x'}, \rho_\Delta$ | $\vert \mathbf x\vert /\sqrt{D\tau}$, $\vert \mathbf x'\vert /\sqrt{D\tau}$, $\vert \mathbf x'-\mathbf x\vert /\sqrt{D\tau}$ |
| $\boldsymbol\Delta$ | $\mathbf x' - \mathbf x$ |
| $d$ | distance from the origin to the segment $[\mathbf x,\mathbf x']$ |
| $\mu$ | $\cos\gamma = \hat{\mathbf x}\cdot\hat{\mathbf x}'$ |
| $w_l(r,r')$, $K_l(r,r')$ | Legendre coefficients of $w$; radial kernel $K_l = r r' w_l$ |
| $v$ | $r r'(1-\mu)/2D\tau \in [0, rr'/D\tau]$ |
| $T_\tau$, $\lambda_{nl}(\tau)$, $E_{nl}(\tau)$ | integral operator with kernel $w$; its eigenvalue for the state $(n,l)$; $-\tau^{-1}\ln\lambda_{nl}$ |
| $E_n$ | $-1/(2n^2)$ hartree (given, trusted) |

### 2.3 The problem restated

For $\tau > 0$, $D > 0$ and a potential $V$, set

$$
I_V(\mathbf x,\mathbf x') = \int_0^\tau du\,\int d^3y\, P_u(\mathbf y)\,V(\mathbf y), \qquad w(\mathbf x,\mathbf x') = \rho_0(\mathbf x,\mathbf x';\tau)\,e^{-I_V(\mathbf x,\mathbf x')}. \tag{0.1}
$$

This is the prompt's definition: the factor $1/\rho_0(\mathbf x,\mathbf x';\tau)$ does not depend on $\mathbf y$ or $u$ and has been moved inside. (a) asks for the law $P_u$. (b) asks, for $V = -q^2/r$, for a one-dimensional representation, a proof of finiteness everywhere, the value at the origin, the asymptotics, and a uniform bound. (c) asks for the spectrum of the operator with kernel $w$ for hydrogen.

[A1] $V(\mathbf y) = -q^2/|\mathbf y|$ with $q^2 > 0$ (attractive) in (b) and (c). This buys $-V \ge 0$, which is what makes Tonelli's theorem applicable without any a-priori finiteness. With a repulsive sign, every bound below holds for $|I_V|$ with the sign of $I_V$ reversed; the finiteness argument is unchanged because it bounds $|V|$.

[A2] $\tau > 0$, $D > 0$, and $u \in (0,\tau)$ strictly inside the $u$-integral. The end points $u = 0, \tau$ have measure zero. At them $P_u$ degenerates to a point mass, which is handled as a limit in §3.2.

---
