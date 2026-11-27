# Problem register

| ID | Title | Closed | Verdict | Rounds | Gates | Result |
|----|-------|--------|---------|--------|-------|--------|
| [P001](problems/P001-rolling-discs/) | Two discs rolling without slipping | 2026-09-02 | A only | 2 | 13 failed — predates the method | Only option A is true; C omits the precession about z |
| [P002](problems/P002-iverted-pendulum/) | Inverted pendulum with a vertically oscillating pivot | 2026-09-14 | ACCEPT-WITH-FIXES | 1 | 1 failed — latex_clean | Stable for $A^2\omega^2>2gl$; slow oscillation at $\Omega=\sqrt{A^2\omega^2/2l^2-g/l}$ |
| [P003.S01](problems/P003-hydrogen-imaginary-time/S01-primitive-divergence/) | Failure of the primitive path integral at r = 0 for the Coulomb potential | 2026-10-19 | ACCEPT | 1 | 3 failed — no_unflagged_recall, code_audited, latex_clean | $Z_N=+\infty$ for every $N$, $\Delta\tau$ (bead at the nucleus; chain at infinity); exact kernel finite; the imaginary-time Trotter formula needs $V$ bounded below |
| [P003.S02](problems/P003-hydrogen-imaginary-time/S02-jensen-lower-bound/) | A lower bound on the imaginary-time propagator from Jensen's inequality | 2026-11-13 | ACCEPT | 1 | 6 failed — no_unflagged_recall, general_refs_resolved, code_coverage_notes, code_not_circular, code_audited, latex_clean | $\langle x|e^{-\tau H}|x'\rangle\ge\rho_0\exp(-\int_0^\tau\langle V\rangle_u du)$; local defect $D\tau^3|\nabla V|^2/12$, so $\hat Z_m\le Z$ with relative error $O(1/m^2)$; Coulomb by truncation and monotone convergence |
| [P003.S03](problems/P003-hydrogen-imaginary-time/S03-oscillator-closed-form/) | The harmonic oscillator under a bridge-averaged slice weight: closed form and levels | 2026-11-13 | ACCEPT-WITH-FIXES | 1 | 2 failed — audit_trail_complete, latex_clean | $w=\rho_0e^{-\tau(x^2+xx'+x'^2)/6-\tau^2/12}$; $E_n-(n+\tfrac12)=(2n+1)\tau^2/48-\tau^3/144+\dots$ (primitive: $-(2n+1)\tau^2/48$); slice operator not positive for $\tau>\sqrt6$ |
| [P003.S04](problems/P003-hydrogen-imaginary-time/S04-coulomb-slice-weight/) | The Coulomb slice weight: finiteness and the hydrogen levels | 2026-11-26 | ACCEPT | 2 | 2 failed — audit_trail_complete, latex_clean | Coulomb $I_V$ finite, $I_V(0,0)=-q^2\sqrt{\pi\tau/D}$ (sharp uniform bound), cusp $q^2/2D$; hydrogen levels above exact, measured orders 1.0–1.3 (s), 1.74–1.99 ($l\ge1$) on $[1/32,1/2]$, extrapolated $3/2$ and $2$ |

Appended by `/log`. One row per closed problem. `index.yaml` carries the same
information in machine-readable form, plus the branch queue and the parent
problem of each entry, so the register can be read as a graph.
