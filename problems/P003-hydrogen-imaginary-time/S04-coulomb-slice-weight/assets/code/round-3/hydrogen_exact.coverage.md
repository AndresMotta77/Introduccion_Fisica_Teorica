Coverage note, copied verbatim from answer-3 (= final.md) §4.5 (the text before the first code listing of that subsection).

### 4.5 Exact hydrogen functions

`hydrogen_exact.py` [N] verifies symbolically that the six radial functions satisfy the radial equation with $E_n = -1/2n^2$ and are normalised. A 1 % wrong energy fails the same test. It also gives $|\psi_{ns}(0)|^2 = 1/\pi n^3$, $R_{n0}'(0)/R_{n0}(0) = -1 = -q^2/2D$ (printed as `R'(0)/R(0)`; the cusp relation of §3.2.4), and $\langle r^{-4}\rangle_{21,31,32}$.
- [A] `positive=True` for $r$: $r$ is a radial coordinate.
- It would not catch a wrong sign convention in $H$, but the given $E_n$ fixes $H = -\tfrac12\nabla^2 - 1/r$.
