"""LaTeX source of every equation image in the S01-S03 deck, in slide order.

Keys are the image ids; render.py turns each entry into png/<id>.png. The comment above each
entry gives the slide and the equation of the subproblem's final.md it comes from.
"""

EQ = {
    # slide 3, s01 -- S01 final.md (a): primitive trace, atomic units, a = Delta tau
    's1_Z': r"""Z_N=\operatorname{Tr}\big(e^{-\Delta\tau K}e^{-\Delta\tau V}\big)^N=\int\prod_{j=1}^{N}d^3r_j\;\rho_0(\mathbf r_j,\mathbf r_{j+1};\Delta\tau)\;e^{+\Delta\tau/r_{j+1}}""",
    # slide 3, s01 -- S01 final.md B.1, (B1)-(B6)
    's1_lb': r"""4\pi\!\int_\eta^{\varepsilon}r^2e^{\Delta\tau/r}\,dr\ \ge\ \frac{2\pi\,\Delta\tau^3}{3}\,\ln\frac{\varepsilon}{\eta}\ \xrightarrow{\ \eta\to0\ }\ \infty""",
    # slide 3, s01 -- S01 result
    's1_res': r"""Z_N=+\infty\quad\text{for every }N\ge1\text{ and }\Delta\tau>0""",
    # slide 4, fix -- S02 eq. (19)
    's2_fk': r"""K_\tau(x,x')=\rho_0(x,x';\tau)\;\mathbb E^{\,x,x';\tau}\Big[\exp\Big(-\!\int_0^\tau V(\omega(s))\,ds\Big)\Big]""",
    # slide 4, fix -- S02 eq. (10)
    's2_jensen': r"""\mathbb E\,e^{-X}\ \ge\ e^{-\mathbb E X}\qquad(\text{any probability measure})""",
    # slide 4, fix -- S02 eq. (18) = (*); paper eq. (14)
    's2_star': r"""K_\tau(x,x')\ \ge\ \rho_0(x,x';\tau)\,\exp\Big(-\!\int_0^\tau\!du\,\langle V\rangle_u(x,x')\Big)""",
    # slide 5, bridge -- S02 eqs. (4)-(6)
    's2_bridge': r"""\langle V\rangle_u=\int d^dy\;\frac{e^{-|y-m(u)|^2/2\sigma_u^2}}{(2\pi\sigma_u^2)^{d/2}}\,V(y),\qquad m(u)=x+\frac{u}{\tau}(x'-x),\quad\sigma_u^2=\frac{2D\,u(\tau-u)}{\tau}""",
    # slide 5, bridge -- S02 eq. (21) = paper eq. (16)
    's2_zhat': r"""\hat Z_m(\beta)=\int\prod_{j=0}^{m-1}d^dx_j\;\rho_0(x_j,x_{j+1};\tau)\;e^{-\int_0^\tau\langle V\rangle_u(x_j,x_{j+1})\,du},\qquad\tau=\frac{\beta}{m}""",
    # slide 5, bridge -- S02 eq. (23)
    's2_ineq': r"""\hat Z_m(\beta)\ \le\ \operatorname{Tr}e^{-\beta H}""",
    # slide 5, bridge -- S02 eq. (24)
    's2_trap': r"""\int_0^\tau\!\langle V\rangle_u\,du\ \to\ \frac{\tau}{2}\big[V(x)+V(x')\big]\ \ \Longrightarrow\ \ \langle x|e^{-\tau V/2}e^{-\tau K}e^{-\tau V/2}|x'\rangle""",
    # slide 6, tight -- S02 eq. (26)
    's2_defect': r"""\ln K_\tau-\ln R_\tau=\frac{D\tau^3}{12}\,\big|\nabla V(\bar x)\big|^2+O(D^2\tau^4),\qquad\bar x=\frac{x+x'}{2}""",
    # slide 6, tight -- S02 eq. (35)
    's2_global': r"""\frac{Z-\hat Z_m}{Z}=\frac{D\beta^3}{12\,m^2}\,\big\langle|\nabla V|^2\big\rangle_\beta+O(m^{-3})""",
    # slide 7, coulomb -- S02 eqs. (44)-(45)
    's2_erf': r"""\Big\langle\frac{1}{|y|}\Big\rangle_{\mathcal N(\mu,\sigma^2)}=\frac{\operatorname{erf}\big(|\mu|/\sqrt2\,\sigma\big)}{|\mu|}\ \le\ \sqrt{\frac{2}{\pi}}\;\frac{1}{\sigma}""",
    # slide 7, coulomb -- S02 eq. (46)
    's2_Ib': r"""\int_0^\tau\!du\,\Big\langle\frac{q^2}{r}\Big\rangle_u\ \le\ q^2\sqrt{\frac{\pi\tau}{D}}\qquad\text{(equality at }x=x'=0)""",
    # slide 7, coulomb -- S02 eq. (47)
    's2_K00': r"""K_\tau(0,0)\ \ge\ (4\pi D\tau)^{-3/2}\,e^{\,q^2\sqrt{\pi\tau/D}}""",
    # slide 9, oscillator -- S03 eq. (9)
    's3_w': r"""w(x,x';\tau)=\frac{1}{\sqrt{2\pi\tau}}\exp\Big[-\frac{(x-x')^2}{2\tau}-\frac{\tau}{6}\big(x^2+xx'+x'^2\big)-\frac{\tau^2}{12}\Big]""",
    # slide 9, oscillator -- S03 eqs. (14)-(15)
    's3_modes': r"""\det(\tau\hat A)=\prod_{k=0}^{m-1}2\Big[1-\cos\theta_k+\frac{\beta^2}{6m^2}\big(2+\cos\theta_k\big)\Big],\qquad\theta_k=\frac{2\pi k}{m}""",
    # slide 9, oscillator -- S03 eq. (18)
    's3_zhat': r"""\hat Z_m(\beta)=\frac{e^{-\beta^2/12m}}{\big(\kappa+\frac{\tau}{2}\big)^m-\big(\kappa-\frac{\tau}{2}\big)^m},\qquad\kappa=\sqrt{1+\frac{\tau^2}{12}},\quad\tau=\frac{\beta}{m}""",
    # slide 9, oscillator -- S03 eq. (19)
    's3_zm': r"""Z_m(\beta)=\frac{1}{2\sinh\!\big(m\,\operatorname{arcsinh}(\beta/2m)\big)}""",
    # slide 11, levels -- S03 eq. (23)
    's3_lam': r"""\lambda_n(\tau)=e^{-\tau^2/12}\,\frac{(\kappa-\tau/2)^n}{(\kappa+\tau/2)^{n+1}},\qquad n=0,1,2,\dots""",
    # slide 11, levels -- S03 eq. (27)
    's3_En': r"""E_n(\tau)-\big(n+\tfrac12\big)=+\frac{2n+1}{48}\,\tau^2-\frac{\tau^3}{144}+O(\tau^4)""",
    # slide 11, levels -- S03 eq. (28)
    's3_EnP': r"""E^P_n(\tau)-\big(n+\tfrac12\big)=-\frac{2n+1}{48}\,\tau^2+O(\tau^4)""",
}
