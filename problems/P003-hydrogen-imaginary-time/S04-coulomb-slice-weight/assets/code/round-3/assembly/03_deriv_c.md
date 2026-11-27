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
