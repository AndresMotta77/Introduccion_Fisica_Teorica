Coverage note, copied verbatim from answer-1 §4.4 (the text before the first code listing of that subsection).

### 4.4 Checks of the partial-wave reduction (c)

`check_c_kernel.py`. [N]

- C1 (free kernel, $V = 0$). Compares the code's (C6) with the image form ($l = 0$), with the exact form $2\pi rr'(4\pi D\tau)^{-3/2}e^{-(r^2+r'^2)/4D\tau}\,2i_l(rr'/2D\tau)$, and with a direct 4000-point $\mu$-quadrature of (C4).
  It would have caught errors in the prefactor $(4\pi D\tau)^{-1/2}$, in the $v$-substitution, or in the Legendre argument $1 - 2D\tau v/rr'$.
  It would not catch anything that involves $I_V$.
  Run 1 failed: $l = 2$ at $r, r' = 0.01, 0.02$, relative $3\times10^{-5}$. The diagnosis (`diag_c.py`, below) showed cancellation in the reference: the direct $\mu$-sum is 100 times worse than (C6) against the Bessel form, in an entry that is $10^{-8}$ of $K_0$. I changed the check (Bessel reference, plus an absolute criterion of $10^{-12}K_0$).
  [S] The identity $\int_{-1}^1e^{z\mu}P_l(\mu)d\mu = 2i_l(z)$ behind the Bessel form is not cited. It is cross-checked here against the direct $\mu$-sum, which agrees to $10^{-12}$ wherever there is no cancellation. Treat it as [R]; it serves only as a reference value.
- C2 (Coulomb kernel). Compares (C6) with the direct definition (C4): explicit 3D vectors $\mathbf x = r\hat{\mathbf z}$, $\mathbf x' = r'(\sin\gamma, 0, \cos\gamma)$, and $I_V$ from the vector form (B7) at each of 1500 $\mu$-nodes. This avoids both the $v$-substitution and (C7).
  It would have caught an error in (C7), in the $v$-substitution with nonzero $I_V$, or in the $\varphi$-quadrature of the code.
  Runs 1–2: with $n_\varphi = 64$ the code is off by $4\times10^{-7}$ at $r = 0.02$, $r' = 0.05$, because the $\varphi$-quadrature is under-resolved near the nucleus. This is a real limitation of the code under test, which is why production uses $n_\varphi = 192$ and varies it (F128). At $n_\varphi = 256$, the 2 of 24 reported failures are $l = 2$ entries at $r, r' \le 0.05$. They are $10^{-7}$ of $K_0$ and the two sides differ by $7\times10^{-14}K_0$: the same cancellation as in C1.
- C3. Reconstruction of $w$ from (C2) with 31 partial waves, to $\le 6\times10^{-13}$. This tests the factor $(2l+1)/4\pi$ and $w_l = K_l/rr'$.
- C4. The far-field closed-form branch against the $\varphi$-quadrature branch, on 120 far pairs at two $\tau$: $\le 4\times10^{-16}$.

Run 3 is the final, complete run of the listed script with the final `slice_kernel.py`. Runs 1 and 2 used the version before the far-field branch existed; that branch changes nothing in C1–C3 except one C2 pair ($r = 2.5$, $r' = 2.9$, $\tau = 1/8$), which now takes the far path and agrees to $2.9\times10^{-14}$, against $3.1\times10^{-14}$ before.
