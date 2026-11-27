Coverage note, copied verbatim from answer-1 §4.6 (the text before the first code listing of that subsection).

### 4.6 Control for (c): the same code with a potential of known spectrum

`check_c_controls.py` [N] runs `build_matrices` unchanged with $V = \tfrac12|\mathbf y|^2$ ($D = \tfrac12$), at $\tau = 1/2, 1/8, 1/32$. Each $\tau$ is run with three grid/box settings. The top three eigenvalues of $\mathcal K_0, \mathcal K_1, \mathcal K_2$ are compared with (C14). Tolerance $10^{-10}$; observed $\le 6\times10^{-14}$ in all 27 cases. A deliberately mislabelled comparison ($l = 1$ numerics against the $l = 0$ exact value) differs by $12\%$.
- It would have caught: an error in the normalisation of $K_l$; an error in the $v$-substitution or in (C7) (for a nonzero smooth $I_V$); an error in the $\varphi$-quadrature of $I_V$; an error in the Nyström weights; a wrong eigenvalue ordering; a wrong $l$ assignment.
- It would not catch: errors in the Coulomb average $\langle V\rangle$ (covered by B1–B2); resolution of the Coulomb cusp near $r = 0$ (covered by C2 and the F128/G10/G12 variants); the far-field branch, which is not used for this potential (covered by C4); box effects of long-range tails, since the oscillator is confined (covered by B60/B70).
- As a by-product, the oscillator's own approximation error is of order $\tau^2$. $E_0(\tau) - 3/2 = 9.4\times10^{-4}$ at $\tau = 1/8$ and $6.0\times10^{-5}$ at $\tau = 1/32$, close to the smooth-potential estimate $(1/24)\langle r^2\rangle\tau^2$, i.e. $9.8\times10^{-4}$ and $6.1\times10^{-5}$. This is not a pass/fail item.
