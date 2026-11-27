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

Write the integral as $\int_0^\kappa\frac{d\eta}{\eta}\operatorname{erf}\eta + \int_0^\kappa\frac{d\eta}{\eta}\big[\operatorname{erf}(\eta/\sqrt{1-\eta^2/\kappa^2}) - \operatorname{erf}\eta\big]$ with $\eta = \kappa\varsigma$. The second term tends to $0$ as $\kappa\to\infty$ by dominated convergence. For each fixed $\eta$ the bracket tends to $0$. It is non-negative and bounded by $\operatorname{erfc}\eta$. For $\eta \le \kappa/2$, the mean value theorem with $\operatorname{erf}' \le (2/\sqrt\pi)e^{-\eta^2}$ on $[\eta,\infty)$, together with $1/\sqrt{1-\xi} - 1 \le \xi$ for $0 \le \xi \le 1/4$, bounds it by $(2/\sqrt\pi)e^{-\eta^2}\eta^3/\kappa^2$. So for $\kappa \ge 2$ the integrand $[\dots]/\eta$ is dominated by the $\kappa$-independent integrable function $(2/\sqrt\pi)e^{-\eta^2}\eta^2/4 + \operatorname{erfc}(\eta)\,\mathbf 1_{\eta\ge1}$. The first term, integrated by parts, is $\operatorname{erf}(\kappa)\ln\kappa - (2/\sqrt\pi)\int_0^\kappa e^{-\eta^2}\ln\eta\,d\eta \to \ln\kappa - (2/\sqrt\pi)\int_0^\infty e^{-\eta^2}\ln\eta\,d\eta$. With $\eta^2 = \omega$, $\int_0^\infty e^{-\eta^2}\ln\eta\,d\eta = \tfrac14\Gamma'(\tfrac12) = \tfrac14\sqrt\pi\,\psi(\tfrac12)$, and [S] $\psi(\tfrac12) = -\gamma_{\mathrm E} - 2\ln2$, with $\gamma_{\mathrm E}$ Euler's constant (specialfunctionswiki, page \"Digamma at 1/2\"; the DLMF equation number could not be retrieved, see §8). The constant is also checked numerically in B6(ii). Hence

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
