# Coverage — check4_guided_dmc.py

Would have caught:
- A cusp-guided DMC whose dtau -> 0 energy misses -1/2: quadratic fit gives -0.50000 +- 0.00011; linear fit -0.49984 +- 0.00008 (1.9 sigma; the linear model is the weaker fit, chi2/dof 1.74 vs 0.79).
- A DMC sampler whose walker distribution is not Psi_T Phi_0: mixed <r> = 1.6409 +- 0.0018 against 1.6418 from quadrature (z = -0.5).
- Reporting the mixed <r> as the ground-state <r> (78 sigma away from 3/2 for the cusp guide).

Would not have caught:
- Population-control bias: N0 = 2000 only, no population sweep.
- Error bars for the Gaussian-guide runs are blocking errors on heavy-tailed data and are not trustworthy; the dtau = 0.01 run reports -0.49778 +- 0.00091, 2.4 sigma from exact, and the dtau = 0.02 run had a population spike to 8833.
- The extrapolated estimator 2<r>_mix - <r>_VMC = 1.46 still misses 3/2 by 0.04 because alpha = 0.8 is a poor guide; a pure estimator (forward walking, or PIMC projection) is needed and is not implemented here.
- Single seed per point. Drift and branching modifications near the nucleus (Umrigar et al. 1993) are not implemented.

First version of the script initialised walkers from r^2 e^{-r}; the Gaussian-guide runs then exploded within a few steps from walkers at large r, where its local energy is also unbounded below. Initialisation was changed to sampling Psi_T^2 (a VMC start, no knowledge of Phi_0) before the recorded run; the recorded output is from the changed script. The smoke-test outputs of the first version were not kept.
