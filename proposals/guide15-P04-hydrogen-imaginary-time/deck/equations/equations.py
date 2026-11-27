"""
equations.py -- LaTeX source of every display equation in the Slides deck (third version).

Each entry: id -> LaTeX (display math, rendered with amsmath; `aligned` allowed).
render_equations.py turns each into a transparent PNG in the deck's ink colour (#14213D),
at twice the display size, and writes sizes.json with the display width and height in px.
Display scale: a 12 pt equation is shown with an em of 36 px (body text is 26-28 px IBM Plex Sans).
"""

EQ = {
    # ---------------------------------------------------------------- textbook: radial equation
    "H": r"H=\frac{\mathbf p^{2}}{2\mu}-\frac{e^{2}}{r}",
    "sep": r"\psi(\mathbf r)=R(r)\,Y_{\ell m}(\theta,\varphi),\qquad u(r)=r\,R(r)",
    "radial": r"-\frac{\hbar^{2}}{2\mu}\,u''+\Big[\frac{\hbar^{2}\ell(\ell+1)}{2\mu r^{2}}-\frac{e^{2}}{r}\Big]u=E\,u,\qquad u(0)=0",
    "radial-au": r"u''=\Big[\frac{\ell(\ell+1)}{r^{2}}-\frac{2}{r}-2E\Big]u",
    "radial-rho": r"\frac{d^{2}u}{d\rho^{2}}=\Big[1-\frac{\rho_0}{\rho}+\frac{\ell(\ell+1)}{\rho^{2}}\Big]u,\qquad \rho=\kappa r,\quad \kappa=\sqrt{-2E},\quad \rho_0=\frac{2}{\kappa}",
    # ---------------------------------------------------------------- textbook: asymptotics and v equation
    "ends": r"\rho\to0:\ \ u\sim\rho^{\ell+1}\ \ (\text{not }\rho^{-\ell}),\qquad\quad \rho\to\infty:\ \ u''\approx u,\ \ u\sim e^{-\rho}\ \ (\text{not }e^{+\rho})",
    "f-def": r"u=f\,v,\qquad f=\rho^{\ell+1}e^{-\rho},\qquad \frac{f'}{f}=\frac{\ell+1}{\rho}-1,\qquad \frac{f''}{f}=1-\frac{2(\ell+1)}{\rho}+\frac{\ell(\ell+1)}{\rho^{2}}",
    "u-pp": r"u''=f\,v''+2f'\,v'+f''\,v=f\Big[v''+2\Big(\frac{\ell+1}{\rho}-1\Big)v'+\frac{f''}{f}\,v\Big]",
    "v-mid": r"v''+2\Big(\frac{\ell+1}{\rho}-1\Big)v'-\frac{2(\ell+1)}{\rho}\,v=-\frac{\rho_0}{\rho}\,v",
    "v-eq": r"\rho\,v''+2(\ell+1-\rho)\,v'+\big[\rho_0-2(\ell+1)\big]\,v=0",
    # ---------------------------------------------------------------- textbook: series
    "series": r"v=\sum_{j\ge0}c_j\,\rho^{j}",
    "series-terms": r"\rho v''=\sum_j(j+1)j\,c_{j+1}\rho^{j},\qquad 2(\ell+1)\,v'=\sum_j2(\ell+1)(j+1)\,c_{j+1}\rho^{j},\qquad -2\rho v'=-\sum_j2j\,c_j\rho^{j}",
    "recursion": r"(j+1)(j+2\ell+2)\,c_{j+1}=\big[2(j+\ell+1)-\rho_0\big]\,c_j",
    "ratio": r"\frac{c_{j+1}}{c_j}\xrightarrow{\ j\to\infty\ }\frac{2}{j},\qquad\text{as for }\ e^{2\rho}=\sum_j\frac{2^{j}}{j!}\rho^{j}:\ \ \frac{2^{j+1}/(j+1)!}{2^{j}/j!}=\frac{2}{j+1}",
    "quantise": r"\rho_0=2(n_r+\ell+1)\equiv2n\ \Longrightarrow\ \kappa=\frac{2}{\rho_0}=\frac1n\ \Longrightarrow\ E_n=-\frac{\kappa^{2}}{2}=-\frac{1}{2n^{2}}\ \text{hartree}",
    # ---------------------------------------------------------------- textbook: results
    "En": r"E_n=-\frac{\mu e^{4}}{2\hbar^{2}n^{2}}=-\frac{1}{2n^{2}}\ \text{hartree}\approx-\frac{13.6\ \text{eV}}{n^{2}},\qquad a_0=\frac{\hbar^{2}}{\mu e^{2}}=0.529\ \text{\AA}",
    "qn": r"n=1,2,\dots,\quad \ell=0,\dots,n-1,\quad m=-\ell,\dots,\ell,\qquad \sum_{\ell=0}^{n-1}(2\ell+1)=n^{2}",
    "Rnl": r"R_{10}=2e^{-r},\qquad R_{20}=\tfrac{1}{\sqrt2}\big(1-\tfrac r2\big)e^{-r/2},\qquad R_{21}=\tfrac{1}{2\sqrt6}\,r\,e^{-r/2}",
    "expect": r"\langle r\rangle_{n\ell}=\tfrac12\big[3n^{2}-\ell(\ell+1)\big]a_0,\qquad \Big\langle\frac1r\Big\rangle_{n\ell}=\frac{1}{n^{2}a_0},\qquad \langle V\rangle=2E_n,\quad\langle T\rangle=-E_n",
    "runge-lenz": r"\mathbf A=\frac{1}{2\mu}\big(\mathbf p\times\mathbf L-\mathbf L\times\mathbf p\big)-\frac{e^{2}\,\mathbf r}{r}",
    # ---------------------------------------------------------------- r = 0: integrable
    "V-exp": r"\langle V\rangle=-e^{2}\int|\psi|^{2}\,\frac{d^{3}r}{r}=-e^{2}\int_0^{\infty}|R|^{2}\,\frac1r\,r^{2}\,dr=-e^{2}\int_0^{\infty}|R|^{2}\,r\,dr",
    "V-1s": r"\langle V\rangle_{1s}=-\int_0^{\infty}4e^{-2r}\,r\,dr=-4\cdot\frac14=-1\ \text{hartree}",
    # ---------------------------------------------------------------- r = 0: cusp
    "cusp-eq": r"u''=\Big(-\frac{2}{r}-2E\Big)u",
    "cusp-exp": r"u=r+c_2r^{2}+\dots:\qquad u''=2c_2+\dots,\qquad \Big(-\frac{2}{r}-2E\Big)u=-2-(2c_2+2E)\,r+\dots",
    "cusp-res": r"2c_2=-2\ \Longrightarrow\ c_2=-1,\qquad R=\frac{u}{r}=1-r+\dots,\qquad \frac{R'(0)}{R(0)}=-\frac{1}{a_0}",
    "cusp-local": r"\frac{H\psi}{\psi}=-\frac12\,\frac{u''}{u}-\frac1r=-\frac12\cdot\frac{2c_2}{r}-\frac1r+O(1)=\frac1r-\frac1r+O(1)",
    # ---------------------------------------------------------------- r = 0: uncertainty estimate
    "E-r": r"E(r)\approx\frac{\hbar^{2}}{2\mu r^{2}}-\frac{e^{2}}{r}",
    "dE-dr": r"\frac{dE}{dr}=-\frac{\hbar^{2}}{\mu r^{3}}+\frac{e^{2}}{r^{2}}=0\ \Longrightarrow\ r=\frac{\hbar^{2}}{\mu e^{2}}=a_0",
    "E-a0": r"E(a_0)=\frac{e^{2}}{2a_0}-\frac{e^{2}}{a_0}=-\frac{e^{2}}{2a_0}=-13.6\ \text{eV}",
    # ---------------------------------------------------------------- r = 0: Hardy
    "hardy": r"\int|\nabla\psi|^{2}\,d^{3}r\ \ge\ \frac14\int\frac{|\psi|^{2}}{r^{2}}\,d^{3}r\quad\Longrightarrow\quad\langle T\rangle=\frac12\int|\nabla\psi|^{2}\,d^{3}r\ \ge\ \frac18\Big\langle\frac{1}{r^{2}}\Big\rangle",
    "square": r"\frac{1}{8r^{2}}-\frac1r+2=\Big(\frac{1}{2\sqrt2\,r}-\sqrt2\Big)^{2}\ge0\quad\Longrightarrow\quad\frac1r\le\frac{1}{8r^{2}}+2",
    "H-bound": r"\langle H\rangle=\langle T\rangle-\Big\langle\frac1r\Big\rangle\ \ge\ \frac18\Big\langle\frac{1}{r^{2}}\Big\rangle-\frac18\Big\langle\frac{1}{r^{2}}\Big\rangle-2=-2\ \text{hartree}",
    # ---------------------------------------------------------------- propagator
    "K-def": r"K(x_b,t_b;x_a,t_a)=\langle x_b|\,e^{-iH(t_b-t_a)/\hbar}\,|x_a\rangle",
    "K-evolve": r"\psi(x_b,t_b)=\int dx_a\,K(x_b,t_b;x_a,t_a)\,\psi(x_a,t_a)",
    "K-compose": r"K(x_b,t_b;x_a,t_a)=\int dx_c\,K(x_b,t_b;x_c,t_c)\,K(x_c,t_c;x_a,t_a)",
    "K-spectral": r"K(x_b,t_b;x_a,t_a)=\sum_n\phi_n(x_b)\,\phi_n^{*}(x_a)\,e^{-iE_n(t_b-t_a)/\hbar}",
    "K-free": r"K_0(x_b,t;x_a,0)=\sqrt{\frac{m}{2\pi i\hbar t}}\;\exp\Big[\frac{im(x_b-x_a)^{2}}{2\hbar t}\Big]",
    # ---------------------------------------------------------------- from propagator to path integral
    "slice-time": r"K(x_b,t;x_a,0)=\int dx_1\cdots dx_{N-1}\prod_{k=0}^{N-1}K(x_{k+1},\varepsilon;x_k,0),\qquad\varepsilon=\frac tN,\quad x_0=x_a,\ x_N=x_b",
    "trotter1": r"e^{-i\varepsilon(T+V)/\hbar}=e^{-i\varepsilon T/\hbar}\,e^{-i\varepsilon V/\hbar}+O(\varepsilon^{2})",
    "short-time": r"K(x_{k+1},\varepsilon;x_k,0)\approx e^{-i\varepsilon V(x_k)/\hbar}\,K_0(x_{k+1},\varepsilon;x_k,0)=\sqrt{\frac{m}{2\pi i\hbar\varepsilon}}\;\exp\Big\{\frac{i\varepsilon}{\hbar}\Big[\frac m2\Big(\frac{x_{k+1}-x_k}{\varepsilon}\Big)^{2}-V(x_k)\Big]\Big\}",
    "error-count": r"N\times O(\varepsilon^{2})=\frac{t}{\varepsilon}\,O(\varepsilon^{2})=O(\varepsilon)\ \xrightarrow{\ N\to\infty\ }\ 0",
    # ---------------------------------------------------------------- Feynman
    "feyn-limit": r"K(x_b,t;x_a,0)=\lim_{N\to\infty}\Big(\frac{m}{2\pi i\hbar\varepsilon}\Big)^{N/2}\int\prod_{k=1}^{N-1}dx_k\;\exp\Big\{\frac i\hbar\sum_{k=0}^{N-1}\varepsilon\Big[\frac m2\Big(\frac{x_{k+1}-x_k}{\varepsilon}\Big)^{2}-V(x_k)\Big]\Big\}",
    "riemann": r"\sum_{k=0}^{N-1}\varepsilon\Big[\frac m2\Big(\frac{x_{k+1}-x_k}{\varepsilon}\Big)^{2}-V(x_k)\Big]\ \xrightarrow{\ N\to\infty\ }\ S[x]=\int_0^{t}dt'\,\Big[\frac12m\dot x^{2}-V(x)\Big]",
    "path-integral": r"K(x_b,t;x_a,0)=\int\mathcal Dx(t')\;e^{iS[x]/\hbar}",
    # ---------------------------------------------------------------- imaginary time
    "wick-sub": r"t=-i\tau:\qquad dt=-i\,d\tau,\qquad \frac{dx}{dt}=i\,\frac{dx}{d\tau},\qquad \dot x^{2}=-\Big(\frac{dx}{d\tau}\Big)^{2}",
    "wick": r"\frac i\hbar\int dt\Big[\frac m2\dot x^{2}-V\Big]=\frac i\hbar\int(-i\,d\tau)\Big[-\frac m2\Big(\frac{dx}{d\tau}\Big)^{2}-V\Big]=-\frac1\hbar\int d\tau\Big[\frac m2\Big(\frac{dx}{d\tau}\Big)^{2}+V\Big]\equiv-\frac{S_E}{\hbar}",
    "rho-def": r"\rho(x_b,x_a;\beta)=\langle x_b|\,e^{-\beta H}\,|x_a\rangle=\int\mathcal Dx\;e^{-S_E[x]/\hbar},\qquad \tau=\hbar\beta",
    "rho-free": r"\rho_0(\mathbf r_b,\mathbf r_a;\beta)=\Big(\frac{m}{2\pi\hbar^{2}\beta}\Big)^{3/2}\exp\Big[-\frac{m|\mathbf r_b-\mathbf r_a|^{2}}{2\hbar^{2}\beta}\Big]",
    # ---------------------------------------------------------------- projection
    "rho-spectral": r"\begin{aligned}\rho(x,x';\beta)&=\sum_n\phi_n(x)\,\phi_n^{*}(x')\,e^{-\beta E_n}\\&=e^{-\beta E_0}\Big[\phi_0(x)\,\phi_0^{*}(x')+\sum_{n\ge1}\phi_n(x)\,\phi_n^{*}(x')\,e^{-\beta(E_n-E_0)}\Big]\ \xrightarrow{\ \beta\to\infty\ }\ e^{-\beta E_0}\,\phi_0(x)\,\phi_0^{*}(x')\end{aligned}",
    "Z": r"\begin{aligned}Z&=\int dx\,\rho(x,x;\beta)=\sum_{\text{states}}e^{-\beta E}\\&\ge\sum_{n=1}^{\infty}n^{2}\,e^{\beta/(2n^{2})}\ \ge\ \sum_{n=1}^{\infty}n^{2}=\infty\end{aligned}",
    "open-1": r"\begin{aligned}\langle\Psi_T|e^{-\beta H}|\Psi_T\rangle&=\sum_n|c_n|^{2}e^{-\beta E_n}\\&=|c_0|^{2}e^{-\beta E_0}\Big[1+\sum_{n\ge1}\Big|\frac{c_n}{c_0}\Big|^{2}e^{-\beta(E_n-E_0)}\Big]\end{aligned}",
    "open-2": r"-\frac1\beta\ln\langle\Psi_T|e^{-\beta H}|\Psi_T\rangle=E_0-\frac{\ln|c_0|^{2}}{\beta}+O\Big(\frac{e^{-\beta(E_1-E_0)}}{\beta}\Big)\ \xrightarrow{\ \beta\to\infty\ }\ E_0",
    # ---------------------------------------------------------------- discretised path integral (atomic units)
    "step-time": r"\rho(\mathbf r_0,\mathbf r_N;\tau)=\int d^{3}r_1\cdots d^{3}r_{N-1}\prod_{k=0}^{N-1}\rho(\mathbf r_k,\mathbf r_{k+1};\Delta\tau),\qquad\Delta\tau=\frac{\tau}{N}",
    "step-split": r"e^{-\Delta\tau(T+V)}=e^{-\Delta\tau V/2}\,e^{-\Delta\tau T}\,e^{-\Delta\tau V/2}+O(\Delta\tau^{3})",
    "rho-P": r"\rho_P(\mathbf r,\mathbf r';\Delta\tau)=\underbrace{\frac{e^{-|\mathbf r-\mathbf r'|^{2}/2\Delta\tau}}{(2\pi\Delta\tau)^{3/2}}}_{\text{spring, }\rho_0}\;\underbrace{e^{-\Delta\tau[V(\mathbf r)+V(\mathbf r')]/2}}_{\text{potential}}",
    "S-N": r"S_N=\sum_{k=0}^{N-1}\frac{|\mathbf r_{k+1}-\mathbf r_k|^{2}}{2\Delta\tau}+\Delta\tau\Big[\tfrac12V(\mathbf r_0)+\sum_{k=1}^{N-1}V(\mathbf r_k)+\tfrac12V(\mathbf r_N)\Big]",
    "S-E": r"S_N\ \xrightarrow{\ \Delta\tau\to0\ }\ S_E=\int_0^{\tau}d\tau'\Big[\frac12|\dot{\mathbf r}|^{2}+V(\mathbf r)\Big]",
    # ---------------------------------------------------------------- QMC
    "P-chain": r"P[\mathbf r_0,\dots,\mathbf r_N]=\frac{\Psi_T(\mathbf r_0)\,e^{-S_N}\,\Psi_T(\mathbf r_N)}{A_N},\qquad A_N=\int\Psi_T\,e^{-S_N}\,\Psi_T",
    "mc-average": r"\langle O\rangle=\int O\,P\ \approx\ \frac1M\sum_{i=1}^{M}O(\text{chain}_i),\qquad\text{error}\approx\frac{\sigma_O}{\sqrt{M_{\text{eff}}}}",
    "local-energy": r"E=\big\langle E_L(\mathbf r_0)\big\rangle,\qquad E_L=\frac{H\Psi_T}{\Psi_T}",
    # ---------------------------------------------------------------- PIMC
    "pimc-move": r"\mathbf r_k'=\mathbf r_k+\delta\,\boldsymbol\eta,\qquad\boldsymbol\eta\ \text{uniform in }[-1,1]^{3}",
    "pimc-dS": r"\begin{aligned}\Delta S={}&\frac{1}{2\Delta\tau}\Big(|\mathbf r_{k+1}-\mathbf r_k'|^{2}+|\mathbf r_k'-\mathbf r_{k-1}|^{2}\Big)\\&-\frac{1}{2\Delta\tau}\Big(|\mathbf r_{k+1}-\mathbf r_k|^{2}+|\mathbf r_k-\mathbf r_{k-1}|^{2}\Big)+\Delta\tau\big[V(\mathbf r_k')-V(\mathbf r_k)\big]\end{aligned}",
    "pimc-accept": r"p_{\text{accept}}=\min\big(1,\,e^{-\Delta S}\big)",
    "collapse": r"\Delta S\approx-\frac{\Delta\tau}{r}\ \xrightarrow{\ r\to0\ }\ -\infty",
    # ---------------------------------------------------------------- DMC
    "dmc-move": r"\mathbf r'=\mathbf r+\Delta\tau\,\mathbf F(\mathbf r)+\sqrt{\Delta\tau}\,\boldsymbol\chi,\qquad\mathbf F=\nabla\ln\Psi_T",
    "dmc-branch": r"w=\exp\Big\{-\Delta\tau\Big[\tfrac12\big(E_L(\mathbf r)+E_L(\mathbf r')\big)-E_T\Big]\Big\}",
    "dmc-mixed": r"\langle r\rangle_{\text{mix}}=\frac{\langle\Psi_T|\,r\,|\phi_0\rangle}{\langle\Psi_T|\phi_0\rangle}\neq\langle r\rangle",
    # ---------------------------------------------------------------- primitive divergence
    "spring-bound": r"|\mathbf r_k-\mathbf r_{k\pm1}|\le2\ \Longrightarrow\ \rho_0\ge(2\pi\Delta\tau)^{-3/2}\,e^{-2/\Delta\tau}",
    "divergence": r"\int_0^{\varepsilon}r^{2}e^{\Delta\tau/r}\,dr\ \ge\ \int_0^{\varepsilon}r^{2}\,\frac{\Delta\tau^{3}}{6r^{3}}\,dr=\frac{\Delta\tau^{3}}{6}\int_0^{\varepsilon}\frac{dr}{r}=\infty",
    "commutator": r"[V,[T,V]]=|\nabla V|^{2}=\frac{1}{r^{4}},\qquad\Big\langle\frac{1}{r^{4}}\Big\rangle_{1s}=\infty",
    # ---------------------------------------------------------------- exact propagator finite
    "feynman-kac": r"\langle\Psi_T|e^{-\tau H}|\Psi_T\rangle=\int d^{3}r\;\Psi_T(\mathbf r)\;\mathbb E_{\mathbf r}\Big[\exp\Big(\int_0^{\tau}\frac{ds}{|B_s|}\Big)\,\Psi_T(B_\tau)\Big]",
    "gauss-avg": r"\mathbb E\Big[\frac{1}{|\mathbf y|}\Big]=\frac{\operatorname{erf}\big(|\mathbf x|/\sqrt{2s}\big)}{|\mathbf x|}\le\sqrt{\frac{2}{\pi s}},\qquad\int_0^{t}\sqrt{\frac{2}{\pi s}}\,ds=2\sqrt{\frac{2t}{\pi}}\ \xrightarrow{\ t\to0\ }\ 0",
    "khasminskii": r"\alpha=\sup_{\mathbf r}\mathbb E_{\mathbf r}\int_0^{t}U(B_s)\,ds<1\ \Longrightarrow\ \sup_{\mathbf r}\mathbb E_{\mathbf r}\exp\int_0^{t}U(B_s)\,ds\le\frac{1}{1-\alpha}",
    "discretised-sum": r"\int_0^{\tau}\frac{ds}{|B_s|}\ \longrightarrow\ \Delta\tau\sum_{k}\frac{1}{|B_{k\Delta\tau}|}",
    # ---------------------------------------------------------------- Kole and De Raedt: method
    "exact-slice": r"\rho(\mathbf r,\mathbf r';\Delta\tau)=\rho_0(\mathbf r,\mathbf r';\Delta\tau)\;\mathbb E\Big[e^{-\int_0^{\Delta\tau}V(X_u)\,du}\Big]",
    "jensen": r"\mathbb E\big[e^{-S}\big]\ \ge\ e^{-\mathbb E[S]}",
    "kdr-bound": r"\rho(\mathbf r,\mathbf r';\Delta\tau)\ \ge\ \rho_0(\mathbf r,\mathbf r';\Delta\tau)\,\exp\Big(-\int_0^{\Delta\tau}du\;\mathbb E\big[V(X_u)\big]\Big)",
    # ---------------------------------------------------------------- Kole and De Raedt: oscillator
    "bridge-moments": r"m_u=x+\frac{u}{\tau}(x'-x),\qquad\sigma_u^{2}=\frac{u(\tau-u)}{\tau},\qquad\mathbb E[X_u^{2}]=m_u^{2}+\sigma_u^{2}",
    "bridge-integrals": r"\int_0^{\tau}m_u^{2}\,du=\frac{\tau}{3}\big(x^{2}+xx'+x'^{2}\big),\qquad\int_0^{\tau}\sigma_u^{2}\,du=\frac{\tau^{2}}{6}",
    "osc-exponent": r"-\int_0^{\tau}du\;\mathbb E\big[\tfrac12X_u^{2}\big]=-\frac{\tau}{6}\Big(x^{2}+xx'+x'^{2}+\frac{\tau}{2}\Big)",
    # ---------------------------------------------------------------- Kole and De Raedt: Coulomb slice
    "coulomb-slice": r"\int_0^{\Delta\tau}du\;\mathbb E\big[V(X_u)\big]=-\int_0^{\Delta\tau}du\;\frac{\operatorname{erf}\big(|\mathbf m_u|/\sqrt{2\sigma_u^{2}}\big)}{|\mathbf m_u|}",
    "substitution": r"u=\Delta\tau\sin^{2}\varphi:\qquad du=2\Delta\tau\sin\varphi\cos\varphi\,d\varphi,\qquad u(\Delta\tau-u)=\Delta\tau^{2}\sin^{2}\varphi\cos^{2}\varphi",
    "sub-integral": r"\int_0^{\Delta\tau}\sqrt{\frac{2\Delta\tau}{\pi u(\Delta\tau-u)}}\;du=\int_0^{\pi/2}2\sqrt{\frac{2\Delta\tau}{\pi}}\;d\varphi=\sqrt{2\pi\Delta\tau}",
    "veff0": r"V_{\text{eff}}(0)=-\frac{1}{\Delta\tau}\sqrt{2\pi\Delta\tau}=-\sqrt{\frac{2\pi}{\Delta\tau}}",
    # ---------------------------------------------------------------- five-minute deck (deck-short)
    "short-H": r"H=-\frac{\hbar^{2}}{2\mu}\nabla^{2}-\frac{e^{2}}{r},\qquad H\psi=E\psi",
    "short-En": r"E_n=-\frac{1}{2n^{2}}\ \text{hartree}\approx-\frac{13.6\ \text{eV}}{n^{2}},\qquad \psi_{1s}(r)=\frac{e^{-r/a_0}}{\sqrt{\pi a_0^{3}}},\qquad a_0=0.529\ \text{\AA}",
    "short-imag": r"\psi(\tau)=e^{-\tau H}\psi(0)=\sum_n c_n\,e^{-\tau E_n}\,\phi_n\ \xrightarrow{\ \tau\to\infty\ }\ c_0\,e^{-\tau E_0}\,\phi_0",
    "short-energy": r"E_0=-\lim_{\tau\to\infty}\frac{1}{\tau}\,\ln\langle\Psi_T|\,e^{-\tau H}\,|\Psi_T\rangle",
    "short-pathint": r"\langle\mathbf r_b|\,e^{-\tau H}\,|\mathbf r_a\rangle=\int\mathcal D\mathbf r\;e^{-S_E[\mathbf r]},\qquad S_E=\int_0^{\tau}d\tau'\,\Big[\frac12|\dot{\mathbf r}|^{2}+V(\mathbf r)\Big]",
    "short-weight": r"\text{weight of a chain}\ \propto\ \prod_{k}\ \underbrace{e^{-|\mathbf r_{k+1}-\mathbf r_k|^{2}/2\Delta\tau}}_{\text{spring}}\ \ \underbrace{e^{-\Delta\tau\,V(\mathbf r_k)}}_{\text{bead}}",
    "short-bead": r"V=-\frac{1}{r}\ \Longrightarrow\ e^{-\Delta\tau V(\mathbf r_k)}=e^{+\Delta\tau/r_k}\ \xrightarrow{\ r_k\to0\ }\ \infty",
    "short-kinetic": r"\int_0^{\tau}d\tau'\,\frac12|\dot{\mathbf r}|^{2}\ \approx\ \sum_{k=0}^{N-1}\Delta\tau\,\frac12\Big|\frac{\mathbf r_{k+1}-\mathbf r_k}{\Delta\tau}\Big|^{2}=\sum_{k=0}^{N-1}\frac{|\mathbf r_{k+1}-\mathbf r_k|^{2}}{2\Delta\tau}",
    "short-potential": r"\int_0^{\tau}d\tau'\,V(\mathbf r)\ \approx\ \sum_{k=0}^{N-1}\Delta\tau\,V(\mathbf r_k)",
    "short-weight2": r"e^{-S_E}\ \longrightarrow\ \prod_{k=0}^{N-1}\ \underbrace{e^{-|\mathbf r_{k+1}-\mathbf r_k|^{2}/2\Delta\tau}}_{\text{spring}}\ \ \underbrace{e^{-\Delta\tau\,V(\mathbf r_k)}}_{\text{bead}}",
    "short-spring-finite": r"|\mathbf r_k-\mathbf r_{k\pm1}|\le2\ \Longrightarrow\ \frac{|\mathbf r_k-\mathbf r_{k\pm1}|^{2}}{2\Delta\tau}\le\frac{2}{\Delta\tau}\quad\text{for bead }k\text{ anywhere in the ball}",
    "short-cmp-textbook": r"E(r)\approx\frac{\hbar^{2}}{2\mu r^{2}}-\frac{e^{2}}{r}\ \xrightarrow{\ r\to0\ }\ +\infty",
    "short-cmp-chain": r"S_k=\frac{|\mathbf r_{k+1}-\mathbf r_k|^{2}+|\mathbf r_k-\mathbf r_{k-1}|^{2}}{2\Delta\tau}-\frac{\Delta\tau}{r_k}\ \xrightarrow{\ r_k\to0\ }\ -\infty",
    "short-kdr-replace": r"\Delta\tau\,V(\mathbf r_k)\ \longrightarrow\ \underbrace{\int_0^{\Delta\tau}du\ \big\langle V(X_u)\big\rangle}_{\text{averaged over the free paths from }\mathbf r_k\text{ to }\mathbf r_{k+1}}",
}
