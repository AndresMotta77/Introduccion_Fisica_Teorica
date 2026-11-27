# P003 results audit, round 1 — input bundle

Every input file of `audit-prompt-results-1.md` except article.pdf (attached separately), each between
`===== FILE: <path> =====` and `===== END FILE =====` lines. Paths are relative to
`problems/P003-hydrogen-imaginary-time/` in the course repository, except CONVENTIONS.md (repository
`templates/`). To run the code, write each `code/` file to a folder `code/` next to a folder `results/`,
and run from inside `code/`. The raw Monte Carlo runs (`results/raw/*.npz`, 18 files, 8.5 MB) are not in
this bundle; `results/run_all.log` and `results/analyze.out` print what was computed from them, and
`code/run_all.py` regenerates them (about 1.5 h on 2 cores).

## Contents

1. `protocol.md`
2. `article/article.tex`
3. `results/tables/numbers.tex`
4. `results/tables/runs.tex`
5. `results/tables/budget.tex`
6. `code/README.md`
7. `code/slice_weight.py`
8. `code/pigs.py`
9. `code/transfer.py`
10. `code/radial_solver.py`
11. `code/run_all.py`
12. `code/predict_all.py`
13. `code/predict_curves.py`
14. `code/analyze.py`
15. `code/check_slice_weight.py`
16. `code/check_transfer.py`
17. `code/check_bias_dt05.py`
18. `code/check_warmup.py`
19. `code/check_e2_dt05.py`
20. `code/_quick.py`
21. `code/_tune.py`
22. `code/_proj.py`
23. `code/check_slice_weight.run1.out`
24. `code/check_slice_weight.out`
25. `code/check_transfer.out`
26. `code/radial_solver.out`
27. `code/predict_all.run1.out`
28. `code/predict_all.out`
29. `code/predict_curves.out`
30. `code/check_bias_dt05.out`
31. `code/check_warmup.out`
32. `code/check_e2_dt05.out`
33. `code/_quick.out`
34. `code/_tune.out`
35. `code/_proj.out`
36. `results/run_all.log`
37. `results/analyze.out`
38. `results/predictions.json`
39. `results/radial_reference.json`
40. `templates/CONVENTIONS.md`

===== FILE: protocol.md =====
# P003 protocol: the hydrogen ground state from a projected Kole–De Raedt path integral

Written 2026-11-26, about 17:40 (Bogotá), by Claude (`claude-opus-5-5`, effort `unknown`) as principal
investigator, before the production runs. The user moved the deadline to 2026-11-27 and decided
(same day) that the code, the runs and the article draft are done by Claude in the project
session, with one Gemini audit of code and results standing in for the guide's phase-3 bias
review. This file replaces step 1.7 of `PLAN.md`, which asked for the protocol to be written by
the team.

What was known before this file was written. S01–S04 (closed). Pilot runs of the sampler at
dtau = 1/4, 1/16 (tuning of the segment length, `code/_tune.py`), and the deterministic
predictions of `code/transfer.py` for dtau = 1/2, 1/8, 1/32 at T = 4–32 (`code/_proj.py`). The fit
models below were chosen after seeing those deterministic predictions; that is recorded here so
it is not mistaken for a blind choice.

## 1. Objects and units

Atomic units, infinitely heavy nucleus: H = −½∇² − 1/r, exact E_1s = −½ hartree, ⟨r⟩ = 3/2,
⟨1/r⟩ = 1, ⟨r²⟩ = 3, radial probability P(r) = 4r²e^{−2r}. D = ½.

Sampled object: the ground-state projection with trial-function ends,

A_M = ∫ d³x_0 … d³x_M Ψ_T(x_0) ∏_{k<M} w(x_k, x_{k+1}; Δτ) Ψ_T(x_M),  T = MΔτ,

with the Kole–De Raedt slice weight w = ρ_0 e^{−I}, I = ∫_0^Δτ du ⟨V⟩_u (S02, S04), and
Ψ_T = e^{−αr}. Not the trace: Tr e^{−βH} is infinite for hydrogen (S01), and so is the paper's
closed-path approximant (errata E14).

## 2. Finiteness and normalisability (the statement S05 was to prove)

S04 proved 0 < w(x, x′) ≤ ρ_0(x, x′; Δτ) e^{√(2πΔτ)} for all x, x′ (uniform bound on
−I ≤ q²√(πΔτ/D)). Hence

0 < A_M ≤ e^{M√(2πΔτ)} ∫∫ Ψ_T(x_0) ρ_0(x_0, x_M; T) Ψ_T(x_M) ≤ e^{M√(2πΔτ)} (2πT)^{−3/2} ‖Ψ_T‖_1² < ∞,

using the composition law of ρ_0 and ‖Ψ_T‖_1 = 8π/α³. The integrand is positive and integrable, so
Ψ_T ∏ w Ψ_T / A_M is a probability density on R^{3(M+1)}. The bound is crude (exponential in M),
but only finiteness is needed. With the primitive weight the same integral is infinite for every
M ≥ 1 (S01). Written by Claude; not run through the loop; to be checked by the auditor.

## 3. Estimators

- Energy, mixed: E_mix = ⟨E_L(x_0) + E_L(x_M)⟩/2, E_L = −α²/2 + (α − 1)/r. Converges to E_1s as
  T → ∞ and Δτ → 0. At finite Δτ its limit depends on Ψ_T and is not variational.
- ⟨r⟩, ⟨1/r⟩, ⟨r²⟩ and the histogram of r at the middle bead x_{M/2}: pure estimators
  (distribution ∝ (T^{M/2}Ψ_T)² → φ_0^{Δτ}(x)²). Histogram bins of 0.25 bohr on [0, 10] plus an
  overflow bin, as counts of |x_{M/2}|, so it estimates the radial probability ∫_bin 4πr²φ² dr
  directly (the measure 4πr² dr is in the counts, not added afterwards).
- The end-bead ⟨r⟩ is recorded as the mixed estimator and is not reported as ⟨r⟩.
- Virial energy from the pure ⟨1/r⟩: E_vir = −⟨1/r⟩_mid/2 (a cross-check only).
- Errors: chains are independent; the error of a mean is the standard deviation of the chain
  means divided by √n_chains. The blocking curve of the pooled block series is printed for each
  run to show it has reached its plateau.

## 4. Reference values

- Exact: above. Independent radial solver (`code/radial_solver.py`: finite differences with
  Richardson extrapolation) must give E_1s to 1e−8 and ⟨r⟩ to 1e−6.
- Deterministic predictions at each (Δτ, T, α) from `code/transfer.py` (S04's audited radial
  kernel, Nyström on a radial grid): E_mix(T), the middle-bead moments and bin probabilities,
  and E_eig = −ln λ_0/Δτ. These are the exact expectation values of the sampler, so the Monte
  Carlo can be tested at finite Δτ, not only in the limit.

## 5. Runs (pre-registered)

Segment time 1.0 for energy runs, 4.0 for radial runs (pilot); 16 Gauss–Legendre nodes per panel
in the slice action (`check_slice_weight.py`). Seeds fixed in `code/run_all.py`.

| set | Δτ | T | α | chains × measured sweeps | purpose |
|---|---|---|---|---|---|
| C-a | 1/2, 1/8 | 8 | oscillator, a = 0.7 | 32 × 4000 | positive control vs S03 closed form |
| C-b | 1/8 | 8 | α = 1 | 16 × 500 | exact trial function |
| C-c | 1/4 | 8 | primitive, η = 0.3, 0.1 | 32 × 2000 | negative control vs deterministic primitive |
| E1 | 1/2, 1/4, 1/8, 1/16, 1/32 | 16 | 0.8 | 64 × 15000 | main energy sweep |
| E2 | 1/2, 1/4, 1/8, 1/16 | 16 | 1.2 | 64 × 15000 | trial-function dependence |
| P | 1/8 | 8, 32 | 0.8 | 64 × 15000 | projection length |
| R | 1/4, 1/8, 1/16 | 32 | 0.8 | 64 × 10000 | radial density, pure moments |

## 6. Acceptance criteria (fixed before the runs)

1. Sampler vs prediction: for every run and every recorded average, |z| = |MC − prediction|/σ ≤ 3,
   and over all energy averages χ² has p > 0.01.
2. Middle-bead histogram vs predicted bin probabilities: χ² p > 0.01 per run (bins with expected
   count ≥ 10).
3. C-a: E_mix and ⟨r²⟩_mid within 3σ of the closed form at both Δτ.
4. C-b: every sample of E_L equal to −½ to 1e−12.
5. C-c: Monte Carlo within 3σ of the deterministic primitive value at η = 0.3, 0.1; the
   deterministic primitive energy decreases without bound as η → 0 (computed down to η = 10⁻³).
6. Extrapolation of E_mix(Δτ), for E1 and E2 separately: fits E_0 + aΔτ^p with p = 1 fixed,
   p = 1, 2 jointly (E_0 + aΔτ + bΔτ²), and p free. A fit is accepted if its χ² has p > 0.05 and
   E_0 moves by less than its error when the largest Δτ is dropped. The E1 and E2 values of E_0
   must agree within 2 combined standard errors.
7. Result: E_1s = E_0 from E1 with the error budget of §7; target 1e−3 hartree (D5), stretch 3e−4.

## 7. Error budget

Statistical (fit error of E_0); extrapolation model (spread of accepted fits and the drop-largest
change); projection (deterministic E_mix(T = 16) − E_mix(∞) at each Δτ, propagated); quadrature
of the slice action (bound from `check_slice_weight.py`); trial-function dependence (E1 − E2);
radial grid of the predictions (`check_transfer.py`). Each entry says how it was estimated.

## 8. Fallback

Guided diffusion Monte Carlo, if the sampler fails criterion 1 or 3 and the failure cannot be
traced within the time available. Not expected to be needed on this schedule; if it is, the
article reports the failure.

## 9. Comparison with the central reading

Kole and De Raedt, Table II: β = 20, m = 400 (τ = 0.05): −0.496 ± 0.004; β = 20, m = 800
(τ = 0.025): −0.503 ± 0.005; β = 40, m = 800 (τ = 0.05): −0.498 ± 0.006 (arXiv v1, via ar5iv,
fetched 2026-11-26). Their claim that the discretisation error is hidden in the noise is tested
against E_eig(τ) at τ = 0.05 and 0.025 and against the τ-derivative estimator −d ln λ_0/dτ, the
β → ∞ limit of −∂ ln Ẑ_m/∂β at fixed m.

Correction of wording (2026-11-27, Claude audit C1.3; no change to what was computed): the
derivative at fixed m gives −(1/m) ∂_τ ln Tr T_τ^m, which tends to −d ln λ_0/dτ as m → ∞ at fixed τ,
not as β → ∞ at fixed m. Because Ẑ_m is infinite for hydrogen, the estimator is evaluated for the
s-wave slice operator.

## Addendum (2026-11-26, about 18:30, after the C runs and run E1 at Δτ = 1/2 had finished, before any other E1, E2, P or R result was seen)

§6 item 7 did not say which accepted fit gives the central value. Rule: the central E_0 is the
accepted fit with the fewest parameters (p = 1 fixed if accepted, otherwise the joint p = 1, 2
fit, otherwise p free). Its fit error is the statistical entry. The extrapolation entry is the
largest |E_0(other accepted fit) − E_0(central)|, combined in quadrature with the change of the
central E_0 when the largest Δτ is dropped. The projection entry is the largest deterministic
|E_mix(T = 16) − E_mix(∞)| over the E1 points. Entries are combined in quadrature.

## Addendum 2 (2026-11-26, about 19:00, after all runs): what changed after the results were seen

Recorded here so that nothing post hoc is mistaken for pre-registered. The article reports each.

1. Histogram test (§6 item 2). The pre-registered threshold (expected count ≥ 10 in total) failed
   for E1 at Δτ = 1/2 and 1/16, entirely through tail bins in which most chains have zero counts,
   where the chain-to-chain error is not usable (`code/analyze.py`, section 2, prints both). The
   added test keeps bins with ≥ 20 expected counts per chain and merges the rest into one bin.
2. Criterion 1 failed as written for one average: ⟨r⟩_mid in E2 at Δτ = 1/2, z = −3.25 (the other
   two moments of the same bead at +2.8 and −2.8). `code/check_warmup.py` (not a warm-up effect)
   and `code/check_e2_dt05.py` (same setting, new seed, 4× statistics: z = −0.76) were added.
3. `code/check_bias_dt05.py` was added after E1 at Δτ = 1/2 and 1/4 came out at z = +1.3 and +1.9
   (repeat at Δτ = 1/2, T = 8, 4× statistics: z = +0.53).
4. One secondary fit, not pre-registered, is reported beside the central value: E1 and E2 jointly
   with a common E_0. It does not enter the budget.
5. The radial figure uses Δτ = 1/8 rather than the smallest Δτ = 1/16, because at 1/16 the
   finite-Δτ displacement from 4r²e^{−2r} is below the run's resolution (p = 0.49); both are
   reported.
None of the repeats enters a fit or the budget.
===== END FILE =====

===== FILE: article/article.tex =====
\documentclass[10pt,twocolumn]{article}
\usepackage[a4paper,top=1.7cm,bottom=1.9cm,left=1.6cm,right=1.6cm,columnsep=0.55cm]{geometry}
\usepackage[T1]{fontenc}
\usepackage{mathptmx}
\usepackage{amsmath,amssymb}
\usepackage{graphicx}
\usepackage{booktabs}
\usepackage{array}
\usepackage[font=small,labelfont=bf,skip=3pt]{caption}
\usepackage{microtype}
\usepackage[numbers,sort&compress]{natbib}
\usepackage[hidelinks]{hyperref}
\setlength{\bibsep}{1pt}
\setlength{\abovedisplayskip}{4pt}\setlength{\belowdisplayskip}{4pt}
\setlength{\abovedisplayshortskip}{2pt}\setlength{\belowdisplayshortskip}{2pt}

\input{../results/tables/numbers.tex}
\providecommand{\EresPM}{??}\providecommand{\Estat}{??}\providecommand{\Eextrap}{??}
\providecommand{\Eproj}{??}\providecommand{\Etrial}{??}\providecommand{\Etot}{??}
\providecommand{\Edev}{??}\providecommand{\Ecentral}{??}\providecommand{\EoneEtwo}{??}
\providecommand{\histChi}{??}\providecommand{\histP}{??}\providecommand{\histChiX}{??}
\providecommand{\histPX}{??}\providecommand{\pureR}{??}\providecommand{\pureInv}{??}
\providecommand{\pureRsq}{??}\providecommand{\rMidLast}{??}\providecommand{\rEndLast}{??}
\providecommand{\rMidLastPred}{??}\providecommand{\fitLinA}{??}\providecommand{\fitQuadA}{??}
\providecommand{\fitPowA}{??}\providecommand{\fitPowAexp}{??}\providecommand{\fitLinB}{??}
\providecommand{\fitLinAchi}{??}\providecommand{\fitQuadAchi}{??}\providecommand{\fitPowAchi}{??}
\providecommand{\fitLinAp}{??}\providecommand{\fitLinBchi}{??}\providecommand{\fitLinBp}{??}
\providecommand{\fitLinAdrop}{??}\providecommand{\fitCheckA}{??}\providecommand{\fitCheckB}{??}
\providecommand{\histChiPre}{??}\providecommand{\histPPre}{??}\providecommand{\pureRchi}{??}
\providecommand{\fitQuadAp}{??}\providecommand{\fitPowAp}{??}\providecommand{\fitLinAacc}{??}
\providecommand{\fitQuadAacc}{??}\providecommand{\blockRange}{??}\providecommand{\histPreFail}{??}\providecommand{\nHistPreFail}{??}\providecommand{\histPsixteen}{??}\providecommand{\histPXsixteen}{??}\providecommand{\zMaxWhat}{??}\providecommand{\jointChi}{??}\providecommand{\jointE}{??}\providecommand{\EmixRlast}{??}\providecommand{\EmixRlastDev}{??}\providecommand{\targetMet}{??}\providecommand{\fitQuadB}{??}\providecommand{\fitCheckPowA}{??}\providecommand{\fitCheckQuadA}{??}\providecommand{\fitCheckLinA}{??}\providecommand{\fitPowAacc}{??}\providecommand{\fitQuadAdrop}{??}

\makeatletter\newcommand{\inputtab}[1]{\@@input #1 }\makeatother
\newcommand{\dt}{\Delta\tau}
\newcommand{\bx}{\mathbf{x}}
\newcommand{\erf}{\operatorname{erf}}

\title{\vspace{-1.2cm}\Large The hydrogen ground state from a projected path integral\\ with the Kole--De Raedt slice action}
\author{[Team names]\\[2pt]\small Universidad Nacional de Colombia, Bogot\'a. Guide 15, Project 04. Draft of 27 November 2026.}
\date{\vspace{-0.9cm}}

\begin{document}
\twocolumn[\maketitle\vspace{-0.4cm}\begin{center}\begin{minipage}{0.86\textwidth}\small\textbf{Abstract.} The primitive time-sliced path integral for $V=-1/r$ is infinite at every finite time step, because the factor $e^{\dt/r}$ is not integrable near the nucleus in three dimensions. The hypothesis of the imaginary-time product formula that fails is that the potential be bounded below. We replace the slice weight by the lower bound of Kole and De Raedt, in which the potential is averaged over the Brownian bridge between neighbouring beads, show that this weight is finite, and show that in ground-state projection with trial-function ends it defines a normalisable probability density, whereas the closed-path version in the paper does not. We sample it with a path-integral ground-state Monte Carlo code and test every average against the exact expectation values of the same finite-$\dt$ object, computed independently on a radial grid. Extrapolating the mixed energy over $\dt=1/2,\dots,1/32$ gives $E_{1s}=\EresPM$ hartree, against the exact $-1/2$. At $\dt=1/8$ the middle-bead radial histogram, which carries the measure $4\pi r^2dr$ in its counts, agrees with its finite-$\dt$ prediction and is incompatible with $4r^2e^{-2r}$, while the mixed energy of the same run, $\EmixRlast$, is within $\EmixRlastDev$ standard errors of $-1/2$: a correct-looking energy does not certify the sampled distribution.\end{minipage}\end{center}\vspace{0.5cm}]

\section{Introduction}

In imaginary time the operator $e^{-\tau H}$ suppresses every excited state relative to the ground state, so $E_0$ can be read off a path integral once $\tau$ is long enough \cite{FeynmanHibbs,Shankar}. To compute that integral one splits $\tau$ into $M$ slices of length $\dt$ and approximates each slice by $e^{-\dt K}e^{-\dt V}$. In position space this is the free kernel $\rho_0(\bx,\bx';\dt)=(2\pi\dt)^{-3/2}e^{-|\bx-\bx'|^2/2\dt}$ times $e^{-\dt V}$ at the beads (atomic units, $H=-\tfrac12\nabla^2+V$, diffusion constant $D=\tfrac12$). For the oscillator this primitive discretisation converges with error $O(\dt^2)$. For hydrogen it does not converge at all.

The course guide poses the question in these terms: can $E_{1s}$ of $V=-1/r$ be extracted from a path-integral representation without confusing an executable calculation with a valid probability measure? This paper answers it in five steps: why the primitive weight fails and what is mathematically different about $-1/r$ (Sec.~\ref{sec:fail}); a slice weight that is finite, and a projected object built from it that is a probability density (Sec.~\ref{sec:kdr}); a sampler whose averages are tested at finite $\dt$ against deterministic predictions of the same object (Sec.~\ref{sec:method}); the time-step, projection and trial-function biases, $E_{1s}$ with an error budget, and the radial density compared with an independent solver (Sec.~\ref{sec:results}); and what the work confirms and corrects in the central reading, Kole and De Raedt \cite{KDR} (Sec.~\ref{sec:reading}). The exact values are $E_{1s}=-\tfrac12$, $\langle r\rangle=\tfrac32$, $\langle r^{-1}\rangle=1$, $\langle r^2\rangle=3$ and $P(r)=4r^2e^{-2r}$.

\section{Why the primitive weight fails}\label{sec:fail}

The primitive trace is
\begin{equation}
Z_N=\int\prod_{k=1}^{N}d^3r_k\,\rho_0(\mathbf r_k,\mathbf r_{k+1};\dt)\,e^{\dt/r_{k+1}},\qquad \mathbf r_{N+1}=\mathbf r_1 .
\end{equation}
Fix every bead but one, $\mathbf r_j$, and restrict it to a ball of radius $\epsilon$ around the nucleus. The two kinetic factors that contain $\mathbf r_j$ are continuous and positive there, so they are bounded below by a constant $c>0$, and the integral over $\mathbf r_j$ is at least $4\pi c\int_0^\epsilon r^2e^{\dt/r}dr$. With $s=\dt/r$, $dr=-\dt\,ds/s^2$, this is
\begin{equation}
4\pi c\,\dt^3\int_{\dt/\epsilon}^{\infty}s^{-4}e^{s}\,ds=\infty .
\end{equation}
So $Z_N=\infty$ for every $N\ge1$ and every $\dt>0$. The kinetic factors cannot compensate: near the nucleus they enter only through the constant $c$. With an inner cutoff $\eta$ the one-bead integral grows as $4\pi\eta^4e^{\dt/\eta}/\dt$ (subproblem S01, which also proves that $(e^{-\dt K}e^{-\dt V})^N$ for $N\ge2$ is defined only on the zero vector). The same divergence appears in ground-state projection whenever $\Psi_T$ is bounded below near the nucleus.

The exact kernel $\langle\bx|e^{-\dt H}|\bx'\rangle$ is finite, at the origin too, because $-1/r$ belongs to the Kato class \cite{Simon82}. The failure therefore belongs to the discretisation. The exact trace $\operatorname{Tr}e^{-\beta H}$ is also infinite, but for an unrelated reason (the Rydberg series and the continuum). The object to sample is the projection, not the trace.

The mathematical origin is a hypothesis of the product formula. In real time, $e^{-itH}=\text{s-lim}\,(e^{-itK/N}e^{-itV/N})^N$ requires only that $K$, $V$ and their sum be self-adjoint on suitable domains, and it holds for hydrogen. In imaginary time the formula also requires both $K$ and $V$ to be bounded below \cite{ReedSimon}, and Kato's extension to form sums requires them to be positive \cite{Kato78}. The operator $V=-1/r$ is neither, so $e^{-\dt V}$ is unbounded and the limit cannot even be formulated. The sum $H$ is bounded below; the summand is not. In the continuum the potential enters through $\int_0^{\dt}V(\mathbf b(u))\,du$ along Brownian paths, which has finite exponential moments for Kato-class $V$. The primitive weight replaces it by $V$ at isolated instants, and $e^{\dt/r}$ at a single instant is not locally integrable.

\section{The Kole--De Raedt slice weight}\label{sec:kdr}

By the Feynman--Kac formula the exact kernel is $\rho_0$ times the average of $e^{-\int_0^{\dt}V(\mathbf Y_u)du}$ over Brownian bridges $\mathbf Y$ from $\bx$ to $\bx'$. Jensen's inequality, $\mathbb E\,e^{X}\ge e^{\mathbb E X}$, gives the lower bound \cite{KDR}
\begin{equation}
w(\bx,\bx')=\rho_0(\bx,\bx';\dt)\,e^{-I(\bx,\bx')},\quad I=\int_0^{\dt}\!du\,\mathbb E\,V(\mathbf Y_u)\label{eq:w}
\end{equation}
(S02). The bridge marginal at time $u$ is Gaussian with mean $\mathbf m(u)=\bx+(u/\dt)(\bx'-\bx)$ and variance $\sigma^2=2Du(\dt-u)/\dt$ per component. For $V=-1/r$ the Gaussian average is the potential of a Gaussian charge cloud, $\mathbb E\,|\mathbf Y_u|^{-1}=\erf(|\mathbf m|/b)/|\mathbf m|$ with $b=\sqrt2\,\sigma$, so
\begin{equation}
I(\bx,\bx')=-\int_0^{\dt}du\,\frac{\erf\big(|\mathbf m(u)|/b(u)\big)}{|\mathbf m(u)|}.\label{eq:I}
\end{equation}
Since $\erf(z)/z\le2/\sqrt\pi$, the integrand of (\ref{eq:I}) is at most $2/(\sqrt\pi\,b)$, and with $\int_0^{\dt}du\,[u(\dt-u)]^{-1/2}=\pi$,
\begin{equation}
-I\le\frac{2}{\sqrt\pi}\int_0^{\dt}\frac{du}{\sqrt{4Du(\dt-u)/\dt}}=\frac{2}{\sqrt\pi}\sqrt{\frac{\dt}{4D}}\,\pi=\sqrt{\frac{\pi\dt}{D}},
\end{equation}
which is $\sqrt{2\pi\dt}$ for $D=\tfrac12$, with equality at $\bx=\bx'=0$. Hence $0<w\le\rho_0\,e^{\sqrt{2\pi\dt}}$ everywhere (S04). Figure~\ref{fig:slice} shows what this means for one slice with both beads at distance $r$: the potential it sees, $I/\dt$, follows $-1/r$ beyond a distance of order $\sqrt{\dt}$ and levels off at $-\sqrt{2\pi/\dt}$ at the nucleus, where the primitive weight sees $-1/r\to-\infty$. Replacing the $u$-integral in (\ref{eq:w}) by the trapezium rule gives back the symmetric primitive weight. For smooth $V$ the bound converges from below with a local defect $D\dt^3|\nabla V|^2/12$, the Takahashi--Imada term \cite{TakahashiImada} (S02). For the oscillator the slice operator is diagonal in closed form and $E_n(\dt)-(n+\tfrac12)=(2n+1)\dt^2/48+O(\dt^3)$, of the opposite sign to the primitive error (S03). For hydrogen, the eigenvalues $\lambda_{nl}$ of the operator with kernel $w$ give levels $E_{nl}(\dt)=-\ln\lambda_{nl}/\dt$ that all lie above the exact ones, with effective orders $1.0$--$1.3$ for $s$ states and $1.74$--$1.99$ for $l\ge1$ over $\dt\in[1/32,1/2]$, and asymptotic orders $3/2$ and $2$ (S04).

\begin{figure}[t]
\centering\includegraphics[width=\columnwidth]{../montecarlo/figures/fig4_slice_potential.pdf}
\caption{The potential seen by one slice with both beads at distance $r$ from the nucleus, $I(\bx,\bx;\dt)/\dt$ from (\ref{eq:I}), for three time steps, against $-1/r$. Markers: the bound $-\sqrt{2\pi/\dt}$, reached at $r=0$.}\label{fig:slice}
\end{figure}

\paragraph{A probability measure.} We sample the projection with trial-function ends,
\begin{equation}
A_M=\int\prod_{k=0}^{M}d^3x_k\;\Psi_T(\bx_0)\prod_{k=0}^{M-1}w(\bx_k,\bx_{k+1})\,\Psi_T(\bx_M),
\end{equation}
with $\Psi_T=e^{-\alpha r}$ and $T=M\dt$. The integrand is positive. Using the bound on $w$, then the composition law $\int d^3y\,\rho_0(\bx,\mathbf y;s)\rho_0(\mathbf y,\bx';t)=\rho_0(\bx,\bx';s+t)$ for the $M-1$ interior beads, then $\rho_0(\bx,\bx';T)\le(2\pi T)^{-3/2}$,
\begin{align}
A_M&\le e^{M\sqrt{2\pi\dt}}\!\int\! d^3x_0\,d^3x_M\,\Psi_T(\bx_0)\rho_0(\bx_0,\bx_M;T)\Psi_T(\bx_M)\nonumber\\
&\le e^{M\sqrt{2\pi\dt}}\,(2\pi T)^{-3/2}\,\|\Psi_T\|_1^2,\qquad \|\Psi_T\|_1=8\pi/\alpha^3 .
\end{align}
So $\Psi_T\prod w\,\Psi_T/A_M$ is a probability density on $\mathbb R^{3(M+1)}$. The paper's own hydrogen approximant, a trace over closed paths, has a finite integrand but is not normalisable: since $V<0$, $I<0$ and $w\ge\rho_0$, so the closed-path integral is at least $\int d^3x\,\rho_0(\bx,\bx;\beta)=\infty$.

\section{Method}\label{sec:method}

\paragraph{Sampler.} Path-integral ground-state Monte Carlo \cite{PIGS} on the density above, with 64 independent chains per production run (16 or 32 for the controls). Interior moves redraw the $l-1$ beads of a segment of $l$ slices from the free Brownian bridge between its fixed ends (L\'evy construction) and accept with probability $\min(1,e^{-\Delta I})$. End moves redraw beads $0,\dots,l-1$ as a free random walk from bead $l$ and accept with $\min(1,e^{-\Delta I}\Psi_T(\bx_0^{\rm new})/\Psi_T(\bx_0^{\rm old}))$, and likewise at the other end. Both satisfy detailed balance because the proposal is the free part of the density. The segment covers imaginary time 1 for energy runs and 4 for radial runs, chosen in pilot runs. The $u$-integral (\ref{eq:I}) is done with $t=u/\dt=\sin^2(\varphi/2)$, which removes the $t^{-1/2}$ end-point behaviour when a bead is on the nucleus, and 16-point Gauss--Legendre panels, graded geometrically towards an end point when that bead is within $0.4\sqrt{D\dt}$ of the nucleus. Against adaptive quadrature the error in $I$ is below $2\times10^{-6}$ for every pair tested, and below $10^{-7}$ except for beads just above the grading threshold; an action error of $10^{-7}$ per slice shifts the energy by about $10^{-7}/\dt$, at most $3.2\times10^{-6}$ hartree at $\dt=1/32$, and the larger errors affect only beads in a thin shell that is rarely visited (a first version with one 32-point panel failed this check near the nucleus, with error $5\times10^{-4}$).

\paragraph{Estimators.} The energy is the mixed estimator $E_{\rm mix}=\langle E_L(\bx_0)+E_L(\bx_M)\rangle/2$ with $E_L=-\alpha^2/2+(\alpha-1)/r$. It tends to $E_{1s}$ as $T\to\infty$ and $\dt\to0$; at finite $\dt$ its limit depends on $\Psi_T$ and is not an upper bound. At the middle bead $\bx_{M/2}$ the density is $\propto(\mathcal T^{M/2}\Psi_T)^2$, which tends to the square of the ground state of the slice operator $\mathcal T$, so averages there are pure estimators. The radial histogram counts $|\bx_{M/2}|$ in bins of $0.25$ bohr; the measure $4\pi r^2dr$ is therefore in the counts and need not be added. The end-bead $\langle r\rangle$, a mixed estimator, is recorded but not reported as $\langle r\rangle$. Errors are the standard deviation of the chain means divided by the square root of the number of chains; the plateau of the blocking curve \cite{Flyvbjerg} of the energy agrees with that error to within \blockRange\ in every production run.

\paragraph{Deterministic predictions.} For spherical $\Psi_T$ every average above is fixed by the $s$-wave part of $\mathcal T$. On $u=r\chi(r)$ it has the radial kernel $K_0(r,r')$ derived and audited in S04, which we discretise by the Nystr\"om method on Gauss--Legendre panels. With $u_0=r\Psi_T$ and $u_{k+1}=K_0u_k$, the end-bead density is $\propto u_0u_M$, so $E_{\rm mix}(M)=\int u_0E_Lu_M\,dr/\!\int u_0u_M\,dr$, and the middle-bead radial probability is $\propto u_{M/2}^2$. These are the exact expectation values of the sampler at finite $\dt$ and $M$. They share with the sampler only (\ref{eq:I}), not the representation, the quadrature or the code. The predictor reproduces S04's eigenvalues to $4\times10^{-11}$ and, with the oscillator kernel, the closed forms derived from S03 to $3\times10^{-13}$.

\paragraph{Reference and protocol.} An independent radial solver (finite differences, two levels of Richardson extrapolation) gives $E_{1s}$ to $5\times10^{-12}$, $\langle r\rangle$ to $1.4\times10^{-11}$, and the bin probabilities of $4r^2e^{-2r}$ to $2\times10^{-12}$. The run grid, the acceptance criteria and the fit models were written down before the production runs; the deviations from that protocol are reported where they occur.

\section{Results}\label{sec:results}

\begin{table}[t]
\centering\small
\caption{Monte Carlo energies against the deterministic prediction of the same run; $z$ is the difference in standard errors. Of the two rows at $\alpha=0.8$, $\dt=1/8$, $T=32$, the first is the projection run and the second the radial run (longer segments). Oscillator energies are in oscillator units, with the closed form from S03's kernel.}\label{tab:runs}
\setlength{\tabcolsep}{4pt}
\begin{tabular}{lcclcr}
\toprule
run & $\dt$ & $T$ & $E_{\rm mix}$ (MC) & predicted & $z$\\
\midrule
\inputtab{../results/tables/runs.tex}
\bottomrule
\end{tabular}
\end{table}

\paragraph{Controls.} The same code with $V=r^2/2$ and $\Psi_T=e^{-0.7r^2/2}$ reproduces the closed form at $\dt=1/2$ and $1/8$ ($z=\zOscA$, $\zOscB$; Table~\ref{tab:runs}). With the exact trial function $e^{-r}$ every sample of $E_L$ equals $-\tfrac12$ exactly. This tests the estimator and says nothing about the propagator. With the primitive weight and a cutoff, $V=-1/\max(r,\eta)$, the sampler agrees with the primitive prediction at $\eta=0.3$ and $0.1$ ($z=\zPrimA$, $\zPrimB$), and the deterministic primitive energy at $\dt=1/4$ is $\primEtaC$, $\primEtaD$, $\primEtaE$, $\primEtaA$ and $\primEtaB$ hartree for $\eta=0.3$, $0.1$, $0.03$, $10^{-2}$ and $10^{-3}$, with $\eta E\to\primEtaProd$: no limit exists as $\eta\to0$, which is S01's divergence seen in an eigenvalue.

\paragraph{Sampler against predictions.} Over all $\nComp$ comparisons of energies and middle-bead moments with their predictions, $\nZtwo$ exceed $|z|=2$ and $\nZthree$ exceeds 3: $z=-\maxZ$ for \zMaxWhat\ in the $\alpha=1.2$, $\dt=1/2$ run, which fails criterion 1 as written. The other two moments of the same bead are off by the same amount, so this is one event, not three. It is not a warm-up effect (the second half of the run is further off than the first), and a repeat with a new seed and four times the statistics gives $z=-0.8$, where a real offset of that size would have shown at about $6\sigma$. The $\nE$ energy averages give $\chi^2=\chiE$ ($p=\pE$). The two $\alpha=0.8$ energies at the largest $\dt$ came out $1.3$ and $1.9$ standard errors high; a repeat at $\dt=1/2$ with four times the statistics gave $z=+0.5$. Both repeats were added after the results were seen.

\begin{figure}[t]
\centering\includegraphics[width=\columnwidth]{../montecarlo/figures/fig1_energy_vs_dtau.pdf}
\caption{Top: mixed energy against time step for two trial functions (points, $T=16$), the deterministic $T\to\infty$ prediction for each (dashed), the joint $p=1,2$ fits (thin), and the eigenvalue energy $-\ln\lambda_0/\dt$ of S04 (grey). Dotted: exact. Bottom: each point's deviation from the exact prediction for its own run, in standard errors; shaded, $|z|<2$.}\label{fig:energy}
\end{figure}

\paragraph{Time step and $E_{1s}$.} Figure~\ref{fig:energy} shows the main result. The mixed energy approaches $-\tfrac12$ almost linearly in $\dt$, from above for $\alpha=0.8$ and from below for $\alpha=1.2$, while the eigenvalue energy approaches it from above with a larger bias and the order $1.0$--$1.3$ of S04. The sign and size of the mixed-estimator bias depend on $\Psi_T$; its limit does not. For $\alpha=0.8$ over $\dt=1/2,\dots,1/32$ the three pre-registered fits give $E_0=\fitLinA$ with $p=1$ fixed ($\chi^2/{\rm dof}=\fitLinAchi$; \fitLinAacc, because dropping $\dt=1/2$ moves $E_0$ by $\fitLinAdrop$), $\fitQuadA$ with $p=1,2$ ($\fitQuadAchi$; \fitQuadAacc), and $\fitPowA$ with free exponent $p=\fitPowAexp$ ($\fitPowAchi$; \fitPowAacc). The same three fits applied to the noise-free predictions at the same points give $\fitCheckLinA$, $\fitCheckQuadA$ and $\fitCheckPowA$, so the spread of the Monte Carlo fits comes from the statistics, not from the models. For $\alpha=1.2$ the joint $p=1,2$ fit gives $\fitQuadB$, and the two trial functions agree within $\EoneEtwo$ combined standard errors. A fit of both sets with a common $E_0$, not pre-registered, gives $\jointE$ ($\chi^2/{\rm dof}=\jointChi$). Following the protocol, the central value is the accepted fit with the fewest parameters (\Ecentral), and Table~\ref{tab:budget} gives the budget:
\begin{equation}
E_{1s}=\EresPM\ \text{hartree},
\end{equation}
which differs from $-\tfrac12$ by $\Edev$ standard deviations. Two entries dominate: the extrapolation entry, set by the free-exponent fit, which five points constrain poorly, and the trial-function entry, the difference between the two trial functions, which is itself only $\EoneEtwo$ standard errors. The protocol's target of $10^{-3}$ hartree \targetMet. More statistics at the largest $\dt$, or more points, would shrink both; neither was pre-registered, and the repeats above were used only as checks, not in the fits. A check made after the results, not part of the protocol (audit C1.1), asks whether the budget is a 68\% interval: 2000 synthetic data sets, the noise-free predictions plus Gaussian noise of the reported size, were put through the same fits and rules. When the joint fit is selected, as here, the quoted total covers the true value in 90\% of cases, not 68\%, and the 68\% spread of $E_0$ is $\pm8\times10^{-4}$. The budget is conservative because the trial-function entry and the free-exponent fit both repeat the statistical error. On that calibrated interval $E_{1s}$ is $1.2$ standard deviations from $-\tfrac12$ and the $10^{-3}$ target is met; on the pre-registered one it is not.

\begin{table}[t]
\centering\small
\caption{Error budget for $E_{1s}$ ($\alpha=0.8$), in units of $10^{-4}$ hartree.}\label{tab:budget}
\begin{tabular}{lr}
\toprule
source (how estimated) & \\
\midrule
\inputtab{../results/tables/budget.tex}
\bottomrule
\end{tabular}
\end{table}

The projection entry is the largest deterministic difference between $T=16$ and $T\to\infty$, which decays as $e^{-3T/8}$, the $1s$--$2s$ gap; the runs at $T=8$ and $32$ agree with their own predictions (Table~\ref{tab:runs}). Population bias, which the guide asks about for diffusion Monte Carlo, does not arise: there is no branching.

\begin{figure}[t]
\centering\includegraphics[width=\columnwidth]{../montecarlo/figures/fig2_radial_density.pdf}
\caption{Radial probability at the middle bead, $\dt=1/8$, $T=32$: Monte Carlo histogram (points) against the deterministic prediction at the same $\dt$ (grey steps) and the exact $4r^2e^{-2r}$ (black). Bottom: residuals in standard errors.}\label{fig:radial}
\end{figure}

\paragraph{Radial density.} Figure~\ref{fig:radial} shows the histogram at $\dt=1/8$. Against its finite-$\dt$ prediction, $\chi^2/{\rm dof}=\histChi$ ($p=\histP$); against $4r^2e^{-2r}$, $\chi^2/{\rm dof}=\histChiX$ ($p=\histPX$). The sampler samples its distribution correctly, and that distribution is measurably not the exact one, although the mixed energy of the same run, $\EmixRlast$, is within $\EmixRlastDev$ standard errors of $-\tfrac12$: the projected state of the slice operator is pulled outward, with $\langle r\rangle_{\rm mid}=\rMidLast$ (predicted $\rMidLastPred$) at this $\dt$. At $\dt=1/16$ the displacement is below the resolution of the run: against $4r^2e^{-2r}$, $p=\histPXsixteen$ (against the prediction, $p=\histPsixteen$). Linear extrapolation of the pure moments over $\dt=1/4,1/8,1/16$ gives $\langle r\rangle=\pureR$, $\langle r^{-1}\rangle=\pureInv$ and $\langle r^2\rangle=\pureRsq$, against $3/2$, $1$ and $3$. The mixed end-bead value at the same $\dt$ is $\rEndLast$ (Fig.~\ref{fig:mixed}): the mixed estimator of $\langle r\rangle$ tends to $3/(1+\alpha)=1.667$ as $\dt\to0$, not to $\tfrac32$, which is what the guide's warning about mixed averages refers to. The histogram test written in the protocol (bins with at least 10 expected counts) failed for $\nHistPreFail$ runs, \histPreFail, entirely through tail bins in which most chains have zero counts and the chain-to-chain error is not usable; with the bins beyond 20 expected counts per chain merged into one, every run passes (smallest $p=\histMinP$). This change was made after seeing the failure.

\begin{figure}[t]
\centering\includegraphics[width=\columnwidth]{../montecarlo/figures/fig7_mixed_vs_pure.pdf}
\caption{$\langle r\rangle$ estimated at the end beads (mixed) and at the middle bead (pure) in the radial runs ($T=32$), with the exact prediction for each run (bars) and the pure $T\to\infty$ prediction (dashed). The mixed estimator tends to $3/(1+\alpha)$, the pure one to $\tfrac32$.}\label{fig:mixed}
\end{figure}

\begin{table*}[t]
\centering\small
\caption{Biases and controls (the guide's table): mechanism, test, criterion fixed before the runs, result.}\label{tab:bias}
\begin{tabular}{>{\raggedright\arraybackslash}p{3.0cm}>{\raggedright\arraybackslash}p{5.3cm}>{\raggedright\arraybackslash}p{3.4cm}>{\raggedright\arraybackslash}p{4.2cm}}
\toprule
mechanism & test & criterion & result\\
\midrule
primitive weight diverges & deterministic primitive energy vs $\eta$; MC at $\eta=0.3,0.1$ & unbounded as $\eta\to0$; MC within $3\sigma$ & $\primEtaB$ hartree at $\eta=10^{-3}$; $z=\zPrimA,\zPrimB$\\
sampler or estimator error & every MC average vs exact finite-$\dt$ prediction & $|z|\le3$; $p>0.01$ & one $|z|=\maxZ$ (repeat: $0.8$); $p=\pE$\\
propagator error (positive control) & oscillator vs closed form (S03) & within $3\sigma$ & $z=\zOscA,\zOscB$\\
local-energy error & exact $\Psi_T=e^{-r}$ & $E_L\equiv-1/2$ & exact\\
time step $\dt$ & sweep $1/2\dots1/32$; three fit models & $p>0.05$; drop-largest stable & see text; $\Eextrap\times10^{-4}$\\
projection length & $T=8,16,32$ vs prediction & within $3\sigma$ & $\Eproj\times10^{-4}$ at $T=16$\\
trial-function dependence of $E_{\rm mix}$ & $\alpha=0.8$ vs $1.2$ extrapolations & agree within $2\sigma$ & $\EoneEtwo\,\sigma$\\
mixed reported as pure & end-bead vs middle-bead $\langle r\rangle$ & middle bead only & $\rEndLast$ vs $\rMidLast$\\
wrong radial measure & histogram of $|\bx_{M/2}|$ vs $u^2$ bins & $p>0.01$ & $p=\histP$ (exact: $\histPX$)\\
slice-action quadrature & GL panels vs adaptive quadrature & $|\delta I|<10^{-6}$ & $<8\times10^{-8}$\\
\bottomrule
\end{tabular}
\end{table*}

\section{The central reading}\label{sec:reading}

Confirmed: the Jensen bound, the Gaussian-cloud form (\ref{eq:I}), the finiteness of the Coulomb slice weight, and the claim that a path-integral Monte Carlo built on it is stable for an attractive Coulomb potential. Corrected (arXiv v1, errata ledger in the repository): sign and index errors in eqs.~(12)--(13), a missing $\tfrac12$ in the oscillator potential, powers of $m$ in eqs.~(18)--(19) (as printed, (19) gives $4.84$ at $\beta=1$, $m=100$, where the exact value is $1.08$), four entries of Table~I, and, by dimensional analysis, an extra factor $\tau$ in the exponent of eqs.~(26)--(27). The paper takes a finite integrand as enough for sampling; its closed-path hydrogen approximant is not normalisable (Sec.~\ref{sec:kdr}), and the projection is what makes the calculation a valid measure.

Tested: Table~II reports $-0.496\pm0.004$, $-0.503\pm0.005$ and $-0.498\pm0.006$ at $\tau=0.05$, $0.025$, $0.05$, with the remark that the discretisation error is hidden in the statistical noise. The paper does not state its estimator. At $\tau=0.05$ the bias is $\tIIeigA$ for the eigenvalue energy and $\tIItdA$ for the derivative estimator $-d\ln\lambda_0/d\tau$; at $\tau=0.025$ it is $\tIIeigB$ and $\tIItdB$. The derivative estimator is what $-\partial\ln\hat Z_m/\partial\beta$, taken at fixed $m$, tends to as $m\to\infty$ at fixed $\tau$; it is evaluated here for the $s$-wave operator because $\hat Z_m$ itself is infinite. The remark holds at the paper's precision ($\pm0.004$--$0.006$) and not at ours ($\pm4\times10^{-4}$ per point). The order of convergence in $\tau$, which the paper does not give, is $3/2$ for the $s$-state eigenvalues asymptotically (S04) and $1.1$ for the mixed estimator between $\dt=1/2$ and $1/32$ in the noise-free predictions; the Monte Carlo free-exponent fit ($p=\fitPowAexp$) does not constrain it.

\section{Conclusions}

$E_{1s}$ can be extracted from a path integral for $-1/r$, provided the object sampled is a measure and the claim made is about the distribution as well as the energy. The primitive weight fails because $-1/r$ is unbounded below, a hypothesis of the imaginary-time product formula; the Kole--De Raedt weight is finite, and with trial-function ends its integral is finite, so it can be sampled. The result is $E_{1s}=\EresPM$ hartree. The sampled radial density agrees with the exact density of the finite-$\dt$ object and, at $\dt=1/8$, differs measurably from $4r^2e^{-2r}$, so the agreement of the energy with $-\tfrac12$ is a statement about an extrapolation, not about any single run. Open: the asymptotic coefficient of the $s$-state error, a pure energy estimator converging to $-\ln\lambda_0/\dt$, and the extensions the guide proposes (a pure $\langle r\rangle$ at smaller $\dt$, the Duru--Kleinert mapping \cite{DuruKleinert}).

\paragraph{AI assistance and deviations from the plan.} Subproblems S01--S04 were solved by Claude Opus 5.5 (S01 in a session attached to the project, S02--S04 in a clean context) and audited by Gemini (versions in each \texttt{meta.yaml}). Because the deadline was moved forward, the normalisability argument, the code, the runs and this draft were produced by Claude Opus 5.5 acting as principal investigator in the project session, without the audit loop, and are pending one Gemini audit of code and results. A separate Claude agent without access to that session audited code and results (\texttt{audit/claude-audit-1.md}); its corrections are included above. The team has to check and own every statement before submission. Code, raw results, protocol and logs: \texttt{problems/P003-hydrogen-imaginary-time/} in the course repository; \texttt{montecarlo/} there is a readable version of the sampler with 59 tests (slice action against adaptive quadrature and simulated bridges, detailed balance against exact Gaussian marginals, the sampler against the predictions above), which reproduces the production code bit for bit.

{\small
\begin{thebibliography}{99}
\bibitem{KDR} J.~S.~Kole and H.~De~Raedt, Phys.\ Rev.\ E \textbf{64}, 016704 (2001); arXiv:physics/0102015.
\bibitem{FeynmanHibbs} R.~P.~Feynman and A.~R.~Hibbs, \textit{Quantum Mechanics and Path Integrals} (McGraw-Hill, 1965).
\bibitem{Shankar} R.~Shankar, \textit{Principles of Quantum Mechanics}, 2nd ed.\ (Plenum, 1994), ch.~8.
\bibitem{Simon82} B.~Simon, Bull.\ Amer.\ Math.\ Soc.\ \textbf{7}, 447 (1982).
\bibitem{ReedSimon} M.~Reed and B.~Simon, \textit{Methods of Modern Mathematical Physics I} (Academic Press, 1980), Thm.~VIII.31.
\bibitem{Kato78} T.~Kato, in \textit{Topics in Functional Analysis}, Adv.\ Math.\ Suppl.\ Stud.\ \textbf{3}, 185 (1978).
\bibitem{TakahashiImada} M.~Takahashi and M.~Imada, J.\ Phys.\ Soc.\ Jpn.\ \textbf{53}, 3765 (1984).
\bibitem{PIGS} A.~Sarsa, K.~E.~Schmidt and W.~R.~Magro, J.\ Chem.\ Phys.\ \textbf{113}, 1366 (2000).
\bibitem{Flyvbjerg} H.~Flyvbjerg and H.~G.~Petersen, J.\ Chem.\ Phys.\ \textbf{91}, 461 (1989).
\bibitem{DuruKleinert} I.~H.~Duru and H.~Kleinert, Phys.\ Lett.\ B \textbf{84}, 185 (1979).
\end{thebibliography}}

\end{document}
===== END FILE =====

===== FILE: results/tables/numbers.tex =====
\newcommand{\nRuns}{19}
\newcommand{\chiE}{18.2}
\newcommand{\nE}{18}
\newcommand{\pE}{0.45}
\newcommand{\nComp}{84}
\newcommand{\maxZ}{3.2}
\newcommand{\nZtwo}{5}
\newcommand{\nZthree}{1}
\newcommand{\cpuHours}{1.0}
\newcommand{\zOscB}{+0.9}
\newcommand{\zOscA}{-1.4}
\newcommand{\zPrimB}{-0.4}
\newcommand{\EPrimB}{-0.5112(24)}
\newcommand{\EPrimPredB}{-0.5103}
\newcommand{\zPrimA}{-1.3}
\newcommand{\EPrimA}{-0.4948(13)}
\newcommand{\EPrimPredA}{-0.4931}
\newcommand{\primEtaA}{-48.3}
\newcommand{\primEtaB}{-920}
\newcommand{\primEtaProd}{-0.92}
\newcommand{\primEtaC}{-0.4709}
\newcommand{\primEtaD}{-0.5274}
\newcommand{\primEtaE}{-1.137}
\newcommand{\tIIeigA}{1.5\times10^{-3}}
\newcommand{\tIItdA}{3.5\times10^{-3}}
\newcommand{\tIIeigB}{6.2\times10^{-4}}
\newcommand{\tIItdB}{1.4\times10^{-3}}
\newcommand{\fitLinA}{-0.50032(31)}
\newcommand{\fitLinAchi}{3.5/3}
\newcommand{\fitLinAp}{0.33}
\newcommand{\fitLinAdrop}{-4.3\times10^{-4}}
\newcommand{\fitLinAacc}{rejected}
\newcommand{\fitQuadA}{-0.50099(48)}
\newcommand{\fitQuadAchi}{0.1/2}
\newcommand{\fitQuadAp}{0.94}
\newcommand{\fitQuadAdrop}{-1.6\times10^{-5}}
\newcommand{\fitQuadAacc}{accepted}
\newcommand{\fitPowA}{-0.50244(232)}
\newcommand{\fitPowAchi}{0.3/2}
\newcommand{\fitPowAp}{0.88}
\newcommand{\fitPowAdrop}{1.0\times10^{-3}}
\newcommand{\fitPowAacc}{accepted}
\newcommand{\fitPowAexp}{0.48(27)}
\newcommand{\fitCheckLinA}{-0.50002}
\newcommand{\fitCheckQuadA}{-0.50010}
\newcommand{\fitCheckPowA}{-0.50016}
\newcommand{\fitLinB}{-0.50027(50)}
\newcommand{\fitLinBchi}{1.1/2}
\newcommand{\fitLinBp}{0.57}
\newcommand{\fitLinBdrop}{5.6\times10^{-4}}
\newcommand{\fitLinBacc}{rejected}
\newcommand{\fitQuadB}{-0.49938(97)}
\newcommand{\fitQuadBchi}{0.0/1}
\newcommand{\fitQuadBp}{0.93}
\newcommand{\fitQuadBdrop}{1.5\times10^{-4}}
\newcommand{\fitQuadBacc}{accepted}
\newcommand{\fitPowB}{-0.49610(1082)}
\newcommand{\fitPowBchi}{0.0/1}
\newcommand{\fitPowBp}{0.88}
\newcommand{\fitPowBdrop}{-2.2\times10^{-3}}
\newcommand{\fitPowBacc}{accepted}
\newcommand{\fitPowBexp}{0.34(57)}
\newcommand{\fitCheckLinB}{-0.50004}
\newcommand{\fitCheckQuadB}{-0.49984}
\newcommand{\fitCheckPowB}{-0.49964}
\newcommand{\Eres}{-0.50099}
\newcommand{\Etot}{0.00222}
\newcommand{\EresPM}{-0.5010(22)}
\newcommand{\Estat}{4.8}
\newcommand{\Eextrap}{14.5}
\newcommand{\Eproj}{0.23}
\newcommand{\Etrial}{16.0}
\newcommand{\Edev}{-0.4}
\newcommand{\Ecentral}{the joint $p=1,2$ fit}
\newcommand{\EoneEtwo}{1.5}
\newcommand{\targetMet}{is not met}
\newcommand{\Etotsci}{2.2\times10^{-3}}
\newcommand{\histPsixteen}{0.95}
\newcommand{\histPXsixteen}{0.49}
\newcommand{\histChiXsixteen}{19.5/20}
\newcommand{\histChi}{17.6/20}
\newcommand{\histP}{0.62}
\newcommand{\histChiX}{87/20}
\newcommand{\histPX}{2.7\times10^{-10}}
\newcommand{\histChiPre}{30.8/30}
\newcommand{\histPPre}{0.42}
\newcommand{\pureR}{1.497(4)}
\newcommand{\pureRchi}{0.1/1}
\newcommand{\pureInv}{0.996(4)}
\newcommand{\pureInvchi}{0.1/1}
\newcommand{\pureRsq}{2.980(15)}
\newcommand{\pureRsqchi}{0.0/1}
\newcommand{\rMidLast}{1.515(3)}
\newcommand{\rEndLast}{1.672(4)}
\newcommand{\rMidLastPred}{1.514}
\newcommand{\EmixRlast}{-0.5006(10)}
\newcommand{\EmixRlastDev}{0.6}
\newcommand{\jointE}{-0.5007(4)}
\newcommand{\jointChi}{2.3/4}
\newcommand{\zMaxWhat}{$\langle r\rangle_{\rm mid}$}
\newcommand{\histPreFail}{E1 at $\dt=1/16$ and E1 at $\dt=1/2$}
\newcommand{\nHistPreFail}{2}
\newcommand{\blockRange}{24\%}
\newcommand{\histMinP}{0.39}
===== END FILE =====

===== FILE: results/tables/runs.tex =====
osc., $a=0.7$ & 1/2 & 8 & $1.49579(107)$ & $1.49727$ & $-1.4$ \\
osc., $a=0.7$ & 1/8 & 8 & $1.50088(119)$ & $1.49983$ & $+0.9$ \\
$\alpha=1$ & 1/8 & 8 & $-0.50000$ & $-0.50000$ & $+0.0$ \\
prim., $\eta=0.3$ & 1/4 & 8 & $-0.49484(131)$ & $-0.49314$ & $-1.3$ \\
prim., $\eta=0.1$ & 1/4 & 8 & $-0.51117(243)$ & $-0.51030$ & $-0.4$ \\
$\alpha=0.8$ & 1/2 & 16 & $-0.49507(48)$ & $-0.49568$ & $+1.3$ \\
$\alpha=0.8$ & 1/4 & 16 & $-0.49699(40)$ & $-0.49775$ & $+1.9$ \\
$\alpha=0.8$ & 1/8 & 16 & $-0.49877(40)$ & $-0.49891$ & $+0.3$ \\
$\alpha=0.8$ & 1/16 & 16 & $-0.49966(46)$ & $-0.49950$ & $-0.4$ \\
$\alpha=0.8$ & 1/32 & 16 & $-0.50047(48)$ & $-0.49978$ & $-1.4$ \\
$\alpha=1.2$ & 1/2 & 16 & $-0.50479(53)$ & $-0.50463$ & $-0.3$ \\
$\alpha=1.2$ & 1/4 & 16 & $-0.50305(54)$ & $-0.50246$ & $-1.1$ \\
$\alpha=1.2$ & 1/8 & 16 & $-0.50151(53)$ & $-0.50120$ & $-0.6$ \\
$\alpha=1.2$ & 1/16 & 16 & $-0.50046(64)$ & $-0.50054$ & $+0.1$ \\
$\alpha=0.8$ & 1/8 & 32 & $-0.49865(31)$ & $-0.49893$ & $+0.9$ \\
$\alpha=0.8$ & 1/8 & 8 & $-0.49820(42)$ & $-0.49845$ & $+0.6$ \\
$\alpha=0.8$ & 1/4 & 32 & $-0.49781(97)$ & $-0.49777$ & $-0.0$ \\
$\alpha=0.8$ & 1/8 & 32 & $-0.50063(103)$ & $-0.49893$ & $-1.6$ \\
$\alpha=0.8$ & 1/16 & 32 & $-0.50034(106)$ & $-0.49952$ & $-0.8$ \\
===== END FILE =====

===== FILE: results/tables/budget.tex =====
statistical (fit error, central fit) & $4.8$ \\
extrapolation (fit spread, drop-largest) & $14.5$ \\
projection length ($T=16$) & $0.2$ \\
trial function ($\alpha=0.8$ vs $1.2$) & $16.0$ \\
slice-action quadrature & $<0.01$ \\
\hline total (quadrature sum) & $22.2$ \\
===== END FILE =====

===== FILE: code/README.md =====
# P003 code: projected path-integral Monte Carlo for hydrogen with the Kole–De Raedt action

Written 2026-11-26 by Claude (`claude-opus-5-5`, effort `unknown`) as principal investigator, in
the project session, after the user moved the deadline to 2026-11-27 and decided that the code,
runs and article draft would be done this way, with one Gemini audit
(`../audit/audit-prompt-results-1.md`). None of this code went through the prompt0 → solver →
audit loop, and PLAN step 2.1 ("no program generated as a whole enters the code") was not
followed. The plan and the protocol are in `../PLAN.md` and `../protocol.md`.

## What each file does

| file | role | checked by |
|---|---|---|
| `slice_weight.py` | slice action I(x, x′) of the Kole–De Raedt weight (Coulomb, oscillator, primitive with cutoff) | `check_slice_weight.py` |
| `pigs.py` | the sampler: open paths with trial-function ends, staging and end moves, estimators, RNG | runs vs `transfer.py` predictions; `check_bias_dt05.py` |
| `transfer.py` | deterministic predictions: s-wave slice operator on a radial grid (kernel copied from S04), oscillator closed forms | `check_transfer.py` |
| `radial_solver.py` | independent radial reference (finite differences + Richardson) | itself, against exact values printed afterwards |
| `run_all.py` | the pre-registered runs of `../protocol.md` §5 → `../results/raw/*.npz` | |
| `predict_all.py` | predictions for every run, primitive control down to η = 10⁻³, Table II numbers → `../results/predictions.json` | |
| `predict_curves.py` | noise-free curves for the figures → `../results/curves.json` | |
| `analyze.py` | statistics, histogram tests, fits, error budget, tables, figures, `numbers.tex` | |
| `check_bias_dt05.py` | added after two E1 points came out 1.3σ and 1.9σ high | |
| `check_warmup.py` | added after one middle-bead average came out at z = −3.25: first vs second half of every run | |
| `check_e2_dt05.py` | repeat of that setting with a new seed and 4× statistics | |
| `_quick.py`, `_tune.py`, `_proj.py` | pilot runs before the protocol (tuning, projection bias) | |

Every script prints to a `.out` file of the same name. Failed first runs are kept as `*.run1.out`:
`check_slice_weight.run1.out` (one 32-point panel failed near the nucleus) and
`predict_all.run1.out` (primitive kink not on a panel edge; 9e-5 grid error at η = 0.3).

## How to reproduce

Python 3.13, numpy 2.5.3, scipy 1.18.1, numba 0.68.1, matplotlib. From this folder:

```
python check_slice_weight.py > check_slice_weight.out
python check_transfer.py     > check_transfer.out
python radial_solver.py      > radial_solver.out
python run_all.py            > ../results/run_all.log      # about 1.5 h on 2 cores
python predict_all.py        > predict_all.out
python predict_curves.py     > predict_curves.out
python analyze.py            > ../results/analyze.out
```

Then compile `../article/article.tex` (it inputs `../results/tables/*.tex` and the figures).
Seeds are fixed in `run_all.py`; each chain has its own generator, so results do not depend on
thread scheduling. `run_all.py` skips jobs whose `.npz` exists.

## Units and conventions

Atomic units, H = −½∇² − 1/r, D = ½ (a free step has variance Δτ per component). Trial function
Ψ_T = e^{−αr}. M slices, T = MΔτ, beads x_0 … x_M; the middle bead is x_{M/2}. Histogram bins of
0.25 bohr on [0, 10] plus one overflow bin, counting |x_{M/2}|, so the bin fractions estimate the
radial probability directly.
===== END FILE =====

===== FILE: code/slice_weight.py =====
"""
slice_weight.py -- the Kole-De Raedt slice action for one time slice.

The slice weight is w(x, x'; dtau) = rho0(x, x'; dtau) * exp(-I(x, x')), with
rho0 the free kernel (D = 1/2, atomic units) and

    I(x, x') = int_0^dtau du <V>_u ,

the potential averaged over the Brownian bridge from x to x' (P003.S02, S04).
With t = u/dtau = sin^2(phi/2) the bridge marginal at time u is Gaussian with
mean a_vec = (1-t) x + t x' and per-component variance sigma^2 = dtau t(1-t)
(2 D = 1), so b := sqrt(2) sigma = sqrt(dtau/2) sin(phi), and

    Coulomb  V = -1/r   : <V> = -erf(a/b)/a                      (S04, eq. B7)
                           I   = -(1/2) sqrt(2 dtau) int_0^pi dphi h(a/b),
                           h(z) = erf(z)/z,  h(0) = 2/sqrt(pi)
    Harmonic V = r^2/2  : <V> = (a^2 + 3 sigma^2)/2
                           I   = dtau int_0^pi dphi (sin(phi)/2) <V>

The phi integral is split at pi/2; each half uses n-point Gauss-Legendre, on a
single panel when the end bead is farther than 0.4 sqrt(D dtau) from the nucleus,
and otherwise on geometrically graded panels toward that end. The substitution
t = sin^2(phi/2) removes the 1/sqrt(t) end-point behaviour of the Coulomb
integrand when a bead sits on the nucleus. The quadrature error is measured in
check_slice_weight.py against adaptive quadrature (run 1 of that check, with a
single 32-point panel, failed near the nucleus; see check_slice_weight.run1.out).

Library versions: python 3.13, numpy 2.5.3, numba 0.68.1
"""
import math
import numpy as np
from numba import njit
from numpy.polynomial.legendre import leggauss

SQPI = math.sqrt(math.pi)
POT_COULOMB = 0
POT_HARMONIC = 1


def gl_rule(n):
    """n-point Gauss-Legendre nodes and weights on [-1, 1]."""
    x, w = leggauss(n)
    return x.copy(), w.copy()


@njit(cache=True)
def h(z):
    if z < 1e-4:
        z2 = z*z
        return (2.0/SQPI)*(1.0 - z2/3.0 + z2*z2/10.0)
    return math.erf(z)/z


@njit(cache=True)
def _coul_integrand(phi, x0, x1, x2, y0, y1, y2, L):
    s = math.sin(0.5*phi)
    t = s*s
    a0 = (1.0 - t)*x0 + t*y0
    a1 = (1.0 - t)*x1 + t*y1
    a2 = (1.0 - t)*x2 + t*y2
    a = math.sqrt(a0*a0 + a1*a1 + a2*a2)
    return h(a/(L*math.sin(phi)))


@njit(cache=True)
def _coul_half(x0, x1, x2, y0, y1, y2, L, rho, left, gx, gw):
    """Integral of h over [0, pi/2] (left) or [pi/2, pi] (right, mirrored).
    If rho = |end bead|/sqrt(D dtau) < 0.4, panels are graded geometrically
    toward the end point: [0, rho], [rho, 4 rho], ... , pi/2, where the integrand
    switches from ~phi/rho to 2/sqrt(pi) (S04, B7)."""
    half = 0.5*math.pi
    acc = 0.0
    lo = 0.0
    if rho < 0.4:
        hi = rho
    else:
        hi = half
    while True:
        c = 0.5*(hi - lo); m = 0.5*(hi + lo)
        for k in range(gx.shape[0]):
            p = m + c*gx[k]
            phi = p if left else math.pi - p
            acc += c*gw[k]*_coul_integrand(phi, x0, x1, x2, y0, y1, y2, L)
        if hi >= half:
            break
        lo = hi
        hi = min(4.0*hi, half)
    return acc


@njit(cache=True)
def slice_action(x0, x1, x2, y0, y1, y2, dtau, gx, gw, pot):
    """I(x, y) for one slice; x = (x0,x1,x2), y = (y0,y1,y2).
    gx, gw: Gauss-Legendre nodes and weights on [-1, 1] used on every panel."""
    if pot == POT_COULOMB:
        L = math.sqrt(0.5*dtau)          # sqrt(D dtau)
        rx = math.sqrt(x0*x0 + x1*x1 + x2*x2)/L
        ry = math.sqrt(y0*y0 + y1*y1 + y2*y2)/L
        acc = _coul_half(x0, x1, x2, y0, y1, y2, L, rx, True, gx, gw)
        acc += _coul_half(x0, x1, x2, y0, y1, y2, L, ry, False, gx, gw)
        return -0.5*math.sqrt(2.0*dtau)*acc
    else:
        acc = 0.0
        c = 0.5*math.pi
        for k in range(gx.shape[0]):
            phi = c*(gx[k] + 1.0)
            s = math.sin(0.5*phi)
            t = s*s
            a0 = (1.0 - t)*x0 + t*y0
            a1 = (1.0 - t)*x1 + t*y1
            a2 = (1.0 - t)*x2 + t*y2
            sig2 = dtau*t*(1.0 - t)
            v = 0.5*(a0*a0 + a1*a1 + a2*a2 + 3.0*sig2)
            acc += c*gw[k]*0.5*math.sin(phi)*v
        return dtau*acc


@njit(cache=True)
def slice_action_primitive(x0, x1, x2, y0, y1, y2, dtau, eta):
    """Primitive (symmetric Trotter) action dtau (V(x) + V(y))/2 with V = -1/max(r, eta)."""
    rx = max(math.sqrt(x0*x0 + x1*x1 + x2*x2), eta)
    ry = max(math.sqrt(y0*y0 + y1*y1 + y2*y2), eta)
    return -0.5*dtau*(1.0/rx + 1.0/ry)
===== END FILE =====

===== FILE: code/pigs.py =====
"""
pigs.py -- path-integral ground-state (projection) Monte Carlo with the
Kole-De Raedt slice weight, for hydrogen (and the oscillator as a control).

Sampled weight (open path, M slices, beads x_0 ... x_M in R^3):
    Pi(x_0..x_M) prop. to Psi_T(x_0) prod_{k=0}^{M-1} rho0(x_k,x_{k+1};dtau) e^{-I(x_k,x_{k+1})} Psi_T(x_M)
with I the bridge-averaged slice action of slice_weight.py. Total projection time
T = M dtau. Atomic units, D = 1/2, so a free step has variance dtau per component.

Moves (all exact for the free part, Metropolis on the rest):
  * interior staging: pick a segment of l slices with fixed end beads, redraw the
    l-1 interior beads from the free Brownian bridge (Levy construction), accept
    with min(1, exp(-(I_new - I_old))) summed over the l slices;
  * end moves: redraw beads 0..l-1 (or M-l+1..M) as a free random walk from the
    fixed bead l (or M-l), accept with min(1, exp(-dI) Psi_T(new end)/Psi_T(old end)).
Both satisfy detailed balance with respect to Pi because the proposal density is
the free part of Pi restricted to the moved beads.

Estimators (P003 protocol):
  E_mix   = <E_L(x_0) + E_L(x_M)>/2, E_L = (H Psi_T)/Psi_T          mixed
  r_end   = <|x_0| + |x_M|>/2                                       mixed (shown, not used as <r>)
  r_mid, invr_mid, r2_mid, histogram of |x_{M/2}|                   pure (middle bead)
Each chain has its own xoshiro256+ generator seeded by splitmix64(seed + chain),
so results do not depend on thread scheduling.

Library versions: python 3.13, numpy 2.5.3, numba 0.68.1
"""
import math
import numpy as np
from numba import njit, prange
from slice_weight import (slice_action, slice_action_primitive, gl_rule,
                          POT_COULOMB, POT_HARMONIC)

POT_PRIMITIVE = 2
TRIAL_EXP = 0        # Psi_T = exp(-alpha r)            (hydrogen)
TRIAL_GAUSS = 1      # Psi_T = exp(-alpha r^2 / 2)      (oscillator)


# ------------------------------------------------------------------ RNG
@njit(cache=True)
def _splitmix(x):
    x = (x + np.uint64(0x9E3779B97F4A7C15)) & np.uint64(0xFFFFFFFFFFFFFFFF)
    z = x
    z = ((z ^ (z >> np.uint64(30))) * np.uint64(0xBF58476D1CE4E5B9)) & np.uint64(0xFFFFFFFFFFFFFFFF)
    z = ((z ^ (z >> np.uint64(27))) * np.uint64(0x94D049BB133111EB)) & np.uint64(0xFFFFFFFFFFFFFFFF)
    return x, z ^ (z >> np.uint64(31))


@njit(cache=True)
def seed_state(seed):
    s = np.empty(4, np.uint64)
    x = np.uint64(seed)
    for i in range(4):
        x, z = _splitmix(x)
        s[i] = z
    return s


@njit(cache=True)
def _rotl(x, k):
    return (x << np.uint64(k)) | (x >> np.uint64(64 - k))


@njit(cache=True)
def rand_u(s):
    """Uniform in [0, 1) (xoshiro256+)."""
    res = s[0] + s[3]
    t = s[1] << np.uint64(17)
    s[2] ^= s[0]
    s[3] ^= s[1]
    s[1] ^= s[2]
    s[0] ^= s[3]
    s[2] ^= t
    s[3] = _rotl(s[3], 45)
    return float(res >> np.uint64(11)) * (1.0/9007199254740992.0)


@njit(cache=True)
def rand_n(s):
    """Standard normal (Box-Muller, one value per call)."""
    u1 = 1.0 - rand_u(s)          # (0, 1]
    u2 = rand_u(s)
    return math.sqrt(-2.0*math.log(u1))*math.cos(2.0*math.pi*u2)


# ------------------------------------------------------------------ physics
@njit(cache=True)
def action(x, i, j, dtau, gx, gw, pot, eta):
    if pot == POT_PRIMITIVE:
        return slice_action_primitive(x[i, 0], x[i, 1], x[i, 2], x[j, 0], x[j, 1], x[j, 2], dtau, eta)
    return slice_action(x[i, 0], x[i, 1], x[i, 2], x[j, 0], x[j, 1], x[j, 2], dtau, gx, gw, pot)


@njit(cache=True)
def log_trial(r, trial, alpha):
    if trial == TRIAL_EXP:
        return -alpha*r
    return -0.5*alpha*r*r


@njit(cache=True)
def local_energy(r, trial, alpha, pot):
    if trial == TRIAL_EXP:          # hydrogen, -1/2 lap - 1/r
        return -0.5*alpha*alpha + (alpha - 1.0)/r
    return 1.5*alpha + 0.5*(1.0 - alpha*alpha)*r*r     # oscillator, -1/2 lap + r^2/2


@njit(cache=True)
def _norm(x, k):
    return math.sqrt(x[k, 0]*x[k, 0] + x[k, 1]*x[k, 1] + x[k, 2]*x[k, 2])


# ------------------------------------------------------------------ one chain
@njit(cache=True)
def run_chain(seed, M, dtau, pot, eta, trial, alpha, lseg, nwarm, nblocks, bsize,
              gx, gw, hist_dr, nbins, x_init):
    s = seed_state(seed)
    x = x_init.copy()
    I = np.empty(M)
    for k in range(M):
        I[k] = action(x, k, k + 1, dtau, gx, gw, pot, eta)
    y = np.empty((lseg + 1, 3))
    Inew = np.empty(lseg)
    sq = math.sqrt(dtau)
    mid = M//2
    nint = max(1, (2*M)//lseg)
    # outputs: per block means of E_mix, r_end, r_mid, invr_mid, r2_mid
    out = np.zeros((nblocks, 5))
    hist = np.zeros(nbins + 1)
    acc = np.zeros(4)      # interior accepted, interior tried, end accepted, end tried
    nsweeps = nwarm + nblocks*bsize
    for sweep in range(nsweeps):
        # --- interior staging moves
        if M >= 2:
            l = min(lseg, M)
            for _ in range(nint):
                j = int(rand_u(s)*(M - l + 1))
                for c in range(3):
                    y[0, c] = x[j, c]
                    y[l, c] = x[j + l, c]
                for i in range(1, l):
                    rem = l - i + 1
                    var = dtau*(rem - 1)/rem
                    sd = math.sqrt(var)
                    for c in range(3):
                        y[i, c] = y[i - 1, c] + (y[l, c] - y[i - 1, c])/rem + sd*rand_n(s)
                dS = 0.0
                for i in range(l):
                    Inew[i] = action(y, i, i + 1, dtau, gx, gw, pot, eta)
                    dS += Inew[i] - I[j + i]
                acc[1] += 1
                if dS <= 0.0 or rand_u(s) < math.exp(-dS):
                    acc[0] += 1
                    for i in range(1, l):
                        for c in range(3):
                            x[j + i, c] = y[i, c]
                    for i in range(l):
                        I[j + i] = Inew[i]
        # --- end moves (left, then right), twice each
        l = min(lseg, M)
        for rep in range(4):
            left = (rep % 2 == 0)
            if left:
                for c in range(3):
                    y[l, c] = x[l, c]
                for i in range(l - 1, -1, -1):
                    for c in range(3):
                        y[i, c] = y[i + 1, c] + sq*rand_n(s)
                dS = 0.0
                for i in range(l):
                    Inew[i] = action(y, i, i + 1, dtau, gx, gw, pot, eta)
                    dS += Inew[i] - I[i]
                rn = math.sqrt(y[0, 0]**2 + y[0, 1]**2 + y[0, 2]**2)
                ro = _norm(x, 0)
            else:
                # y[0] = x[M-l] fixed, y[l] = new end x[M]
                for c in range(3):
                    y[0, c] = x[M - l, c]
                for i in range(1, l + 1):
                    for c in range(3):
                        y[i, c] = y[i - 1, c] + sq*rand_n(s)
                dS = 0.0
                for i in range(l):
                    Inew[i] = action(y, i, i + 1, dtau, gx, gw, pot, eta)
                    dS += Inew[i] - I[M - l + i]
                rn = math.sqrt(y[l, 0]**2 + y[l, 1]**2 + y[l, 2]**2)
                ro = _norm(x, M)
            dlog = log_trial(rn, trial, alpha) - log_trial(ro, trial, alpha) - dS
            acc[3] += 1
            if dlog >= 0.0 or rand_u(s) < math.exp(dlog):
                acc[2] += 1
                if left:
                    for i in range(l):
                        for c in range(3):
                            x[i, c] = y[i, c]
                        I[i] = Inew[i]
                else:
                    for i in range(1, l + 1):
                        for c in range(3):
                            x[M - l + i, c] = y[i, c]
                    for i in range(l):
                        I[M - l + i] = Inew[i]
        # --- measure
        if sweep >= nwarm:
            b = (sweep - nwarm)//bsize
            r0 = _norm(x, 0); rM = _norm(x, M); rm = _norm(x, mid)
            out[b, 0] += 0.5*(local_energy(r0, trial, alpha, pot) + local_energy(rM, trial, alpha, pot))
            out[b, 1] += 0.5*(r0 + rM)
            out[b, 2] += rm
            out[b, 3] += 1.0/rm
            out[b, 4] += rm*rm
            ib = int(rm/hist_dr)
            if ib > nbins:
                ib = nbins
            hist[ib] += 1.0
    out /= bsize
    return out, hist, acc, x


@njit(parallel=True, cache=True)
def run_chains(seeds, M, dtau, pot, eta, trial, alpha, lseg, nwarm, nblocks, bsize,
               gx, gw, hist_dr, nbins, x_inits):
    nc = seeds.shape[0]
    outs = np.zeros((nc, nblocks, 5))
    hists = np.zeros((nc, nbins + 1))
    accs = np.zeros((nc, 4))
    xs = np.zeros_like(x_inits)
    for c in prange(nc):
        o, hh, a, xf = run_chain(seeds[c], M, dtau, pot, eta, trial, alpha, lseg, nwarm,
                                 nblocks, bsize, gx, gw, hist_dr, nbins, x_inits[c])
        outs[c] = o
        hists[c] = hh
        accs[c] = a
        xs[c] = xf
    return outs, hists, accs, xs


def initial_paths(nchains, M, dtau, rng, r0=1.0):
    """Start each chain as a free random walk around a point at distance ~r0."""
    x = np.zeros((nchains, M + 1, 3))
    for c in range(nchains):
        start = rng.normal(size=3)
        start *= r0/np.linalg.norm(start)
        steps = 0.3*np.sqrt(dtau)*rng.normal(size=(M, 3))
        x[c, 0] = start
        x[c, 1:] = start + np.cumsum(steps, axis=0)
        # pull the walk back towards the start so the path stays near the nucleus
        x[c] -= np.linspace(0, 1, M + 1)[:, None]*(x[c, -1] - start)[None, :]
    return x


def simulate(dtau, T, alpha, pot=POT_COULOMB, trial=TRIAL_EXP, eta=0.0, nchains=64,
             nwarm=500, nblocks=100, bsize=50, lseg_time=0.5, nquad=16, seed=1,
             hist_dr=0.25, rmax=10.0):
    M = int(round(T/dtau))
    if M % 2:
        M += 1
    lseg = max(2, int(round(lseg_time/dtau)))
    gx, gw = gl_rule(nquad)
    rng = np.random.default_rng(seed)
    x0 = initial_paths(nchains, M, dtau, rng)
    seeds = np.array([seed*100003 + c for c in range(nchains)], dtype=np.uint64)
    nbins = int(round(rmax/hist_dr))
    outs, hists, accs, xs = run_chains(seeds, M, dtau, pot, eta, trial, alpha, lseg, nwarm,
                                       nblocks, bsize, gx, gw, hist_dr, nbins, x0)
    return dict(M=M, lseg=lseg, outs=outs, hists=hists, accs=accs, xs=xs,
                params=dict(dtau=dtau, T=T, alpha=alpha, pot=pot, trial=trial, eta=eta,
                            nchains=nchains, nwarm=nwarm, nblocks=nblocks, bsize=bsize,
                            lseg=lseg, nquad=nquad, seed=seed, hist_dr=hist_dr, rmax=rmax))


# ------------------------------------------------------------------ statistics
def chain_stats(outs, q):
    """Mean and standard error of quantity q from independent chains.
    Each chain's mean is one independent sample (chains are independent and long);
    the error is the standard deviation of chain means / sqrt(nchains).
    Also returns tau_int estimated from blocking within chains (blocks of bsize sweeps
    doubled until the error estimate plateaus), for reporting."""
    cm = outs[:, :, q].mean(axis=1)
    n = len(cm)
    return cm.mean(), cm.std(ddof=1)/np.sqrt(n)


def blocking_curve(outs, q):
    """Standard error of the grand mean from blocking the pooled block series
    (each chain blocked separately, then combined), for block lengths 1, 2, 4, ...
    in units of the stored blocks."""
    data = outs[:, :, q]
    nc, nb = data.shape
    res = []
    L = 1
    while nb//L >= 8:
        k = nb//L
        bl = data[:, :k*L].reshape(nc, k, L).mean(axis=2)
        var = bl.var(ddof=1)            # pooled over chains and blocks
        res.append((L, np.sqrt(var/(nc*k))))
        L *= 2
    return res
===== END FILE =====

===== FILE: code/transfer.py =====
"""
transfer.py -- deterministic predictions for the Monte Carlo runs.

The sampler (pigs.py) draws open paths x_0, ..., x_M with weight
    Psi_T(x_0) prod_k w(x_k, x_{k+1}; dtau) Psi_T(x_M).
For a spherically symmetric Psi_T every average it measures is fixed by the s-wave
part of the slice operator T with kernel w. On u = r chi(r) that operator has the
radial kernel K_0(r, r') of S04 (eq. C6):
    K_0(r,r') = (4 pi D dtau)^(-1/2) exp(-(r-r')^2/(4 D dtau))
                * int_0^{r r'/(D dtau)} dv exp(-v) exp(-I_V(r, r', v)).
Discretised by Nystrom on composite Gauss-Legendre panels (A = W^1/2 K W^1/2), so
that with u_0 = r Psi_T(r) and u_{k+1} = K u_k:
    end bead      density  prop. to u_0(r) u_M(r)      -> mixed estimators
    middle bead   density  prop. to u_{M/2}(r)^2       -> pure estimators
    E_mix(M)  = int u_0 E_L u_M dr / int u_0 u_M dr
    E_eig     = -ln(lambda_0)/dtau                     (S04, Table 1)
The kernel code (radial_kernels below) is copied from
S04-coulomb-slice-weight/assets/code/round-3/slice_kernel.py, l = 0 only, which
was audited in S04 (ACCEPT) and reproduced S04's eigenvalues to 1e-12.

Independence from the sampler: different representation (radial Legendre kernel
on a grid versus 3D beads), different quadrature of I_V, no random numbers. Shared:
the formula <V> = -erf(a/b)/a and the bridge variance.

Also: the primitive kernel with a cutoff, K_0 free * exp(-dtau (V(r)+V(r'))/2),
V = -1/max(r, eta), for control (c); and closed forms for the oscillator, control (a).

Library versions: python 3.13, numpy 2.5.3, scipy 1.18.1
"""
import numpy as np
from scipy.special import erf, eval_legendre
from scipy.linalg import eigh
from numpy.polynomial.legendre import leggauss

D = 0.5
SQPI = np.sqrt(np.pi)


def h(z):
    z = np.asarray(z, dtype=float)
    out = np.empty_like(z)
    small = z < 1e-4
    zs = z[small]
    out[small] = (2/SQPI)*(1 - zs**2/3 + zs**4/10)
    zl = z[~small]
    out[~small] = erf(zl)/zl
    return out


class Coulomb:
    def __init__(self, q2=1.0):
        self.q2 = q2

    def avg(self, a, b2):
        b = np.sqrt(b2)
        return -self.q2*h(a/b)/b


class Harmonic:
    def __init__(self, k=1.0):
        self.k = k

    def avg(self, a, b2):
        return 0.5*self.k*(a**2 + 1.5*b2)


def radial_grid(R, panel, m):
    npan = int(round(R/panel))
    xg, wg = leggauss(m)
    edges = np.linspace(0.0, R, npan + 1)
    r = (0.5*(edges[1:, None] - edges[:-1, None])*(xg[None, :] + 1) + edges[:-1, None]).ravel()
    w = (0.5*(edges[1:, None] - edges[:-1, None])*wg[None, :]).ravel()
    return r, w


def radial_kernel0(r1, r2, pot, tau, nphi=64, nv=48, vcut=46.0, chunk=1500):
    """S04 radial_kernels, l = 0 (far-field closed form kept for Coulomb)."""
    xf, wf = leggauss(nphi)
    phi = 0.5*np.pi*(xf + 1)
    wphi = 0.5*np.pi*wf*np.sin(phi)/2
    t = np.sin(phi/2)**2
    b2 = 4*D*tau*t*(1 - t)
    xv, wvg = leggauss(nv)
    pref = 1.0/np.sqrt(4*np.pi*D*tau)
    out = np.empty(len(r1))
    r1 = np.asarray(r1, float); r2 = np.asarray(r2, float)
    vmax_all = r1*r2/(D*tau)
    far_all = np.zeros(len(r1), bool)
    if isinstance(pot, Coulomb):
        far_all = np.minimum(r1, r2)**2/(D*tau) - np.minimum(vmax_all, vcut) >= 36.0
    for i0 in range(0, len(r1), chunk):
        a1 = r1[i0:i0 + chunk]; a2 = r2[i0:i0 + chunk]
        far = far_all[i0:i0 + chunk]
        vmax = vmax_all[i0:i0 + chunk]
        V = np.minimum(vmax, vcut)
        v = 0.5*V[:, None]*(xv[None, :] + 1)
        wv = 0.5*V[:, None]*wvg[None, :]
        I = np.empty_like(v)
        nr = ~far
        if np.any(nr):
            c = (1 - t)[None, :]*a1[nr, None] + t[None, :]*a2[nr, None]
            asq = c[:, :, None]**2 - b2[None, :, None]*v[nr, None, :]
            a = np.sqrt(np.maximum(asq, 0.0))
            avgV = pot.avg(a, np.broadcast_to(b2[None, :, None], a.shape))
            I[nr] = tau*np.einsum('p,cpv->cv', wphi, avgV)
        if np.any(far):
            S = (a1[far] + a2[far])[:, None]
            sd = np.sqrt((a1[far] - a2[far])[:, None]**2 + 4*D*tau*v[far])
            I[far] = -pot.q2*tau*np.log1p(2*sd/(S - sd))/sd
        E = wv*np.exp(-v - I)
        g = pref*np.exp(-(a1 - a2)**2/(4*D*tau))
        out[i0:i0 + chunk] = g*np.sum(E, axis=1)
    return out


def free_kernel0(r1, r2, tau):
    pref = 1.0/np.sqrt(4*np.pi*D*tau)
    return pref*(np.exp(-(r1 - r2)**2/(4*D*tau)) - np.exp(-(r1 + r2)**2/(4*D*tau)))


def build(tau, R=25.0, panel=0.25, m=12, kind="coulomb", nphi=64, nv=48, eta=None,
          ecut=34.0):
    """Symmetric Nystrom matrix A for K_0. kind in {'coulomb','harmonic','primitive'}."""
    r, w = radial_grid(R, panel, m)
    N = len(r)
    I, J = np.triu_indices(N)
    keep = (r[I] - r[J])**2/(4*D*tau) <= ecut
    I = I[keep]; J = J[keep]
    if kind == "coulomb":
        K = radial_kernel0(r[I], r[J], Coulomb(1.0), tau, nphi, nv)
    elif kind == "harmonic":
        K = radial_kernel0(r[I], r[J], Harmonic(1.0), tau, nphi, nv)
    elif kind == "primitive":
        V = -1.0/np.maximum(r, eta)
        K = free_kernel0(r[I], r[J], tau)*np.exp(-0.5*tau*(V[I] + V[J]))
    sw = np.sqrt(w)
    A = np.zeros((N, N))
    A[I, J] = sw[I]*K*sw[J]
    A[J, I] = A[I, J]
    return r, w, A


def top_eig(A, k=1):
    N = A.shape[0]
    ev, vec = eigh(A, subset_by_index=[N - k, N - 1])
    return ev[::-1], vec[:, ::-1]


def predictions(r, w, A, tau, M, uT, EL, bins, rmax_mid=None):
    """Exact averages of the sampler at (tau, M) for trial u_T = r Psi_T (on nodes).
    bins: histogram edges, aligned with panel edges.
    Returns dict with E_mix, end-bead <r>, middle-bead <r>, <1/r>, <r^2> and bin
    probabilities of the middle bead, plus the same quantities at M -> infinity
    from the top eigenvector."""
    sw = np.sqrt(w)
    v0 = sw*uT
    vs = [v0]
    v = v0.copy()
    norms = 0.0
    for k in range(M):
        v = A @ v
        nv_ = np.linalg.norm(v)
        v = v/nv_
        vs.append(v)
    vM = vs[M]; vh = vs[M//2]
    out = {}
    den = np.sum(v0*vM)
    out["E_mix"] = float(np.sum(v0*EL*vM)/den)
    out["r_end"] = float(np.sum(v0*r*vM)/den)
    pm = vh**2/np.sum(vh**2)            # middle-bead probability per node
    out["r_mid"] = float(np.sum(pm*r))
    out["invr_mid"] = float(np.sum(pm/r))
    out["r2_mid"] = float(np.sum(pm*r**2))
    idx = np.digitize(r, bins) - 1
    P = np.array([pm[idx == b].sum() for b in range(len(bins) - 1)])
    out["P_mid"] = P
    lam, vec = top_eig(A, 1)
    phi = vec[:, 0]*np.sign(np.sum(vec[:, 0]))
    out["E_eig"] = float(-np.log(lam[0])/tau)
    d = np.sum(v0*phi)
    out["E_mix_inf"] = float(np.sum(v0*EL*phi)/d)
    p0 = phi**2
    out["r_mid_inf"] = float(np.sum(p0*r))
    out["invr_mid_inf"] = float(np.sum(p0/r))
    out["r2_mid_inf"] = float(np.sum(p0*r**2))
    out["r_end_inf"] = float(np.sum(v0*r*phi)/d)
    out["P_mid_inf"] = np.array([p0[idx == b].sum() for b in range(len(bins) - 1)])
    return out


# ---------------------------------------------------------------- oscillator
def osc_gamma(tau, a, M):
    """1D oscillator (k = 1): Gaussian exponent after M applications of S03's slice
    kernel w = (2 pi tau)^(-1/2) exp[-(x-x')^2/2tau - tau(x^2+xx'+x'^2)/6 - tau^2/12]
    to exp(-a x^2/2):  gamma_{k+1} = c - B^2/(c + gamma_k), c = 1/tau + tau/3,
    B = 1/tau - tau/6. Fixed point kappa = sqrt(1 + tau^2/12)."""
    c = 1/tau + tau/3
    B = 1/tau - tau/6
    g = a
    gs = [g]
    for _ in range(M):
        g = c - B**2/(c + g)
        gs.append(g)
    return np.array(gs)


def osc_predictions(tau, a, M):
    """3D oscillator, trial exp(-a r^2/2): E_L = 3a/2 + (1-a^2) r^2/2."""
    gs = osc_gamma(tau, a, M)
    gM = gs[M]; gh = gs[M//2]
    kap = np.sqrt(1 + tau**2/12)
    return {
        "E_mix": 3*(a/2 + (1 - a**2)/(2*(a + gM))),
        "E_mix_inf": 3*(a/2 + (1 - a**2)/(2*(a + kap))),
        "r2_mid": 3/(2*gh),
        "r2_mid_inf": 3/(2*kap),
        "E_eig": 3*(tau/12 + np.log(kap + tau/2)/tau),     # S03: -ln(lambda_0)/tau, times 3
    }
===== END FILE =====

===== FILE: code/radial_solver.py =====
"""
radial_solver.py -- independent radial reference for the 1s state (PLAN step 1.5, S07).

Solves -1/2 u'' - u/r = E u, u(0) = 0, u(R) = 0, on a uniform grid with second-order
central differences (tridiagonal symmetric eigenproblem), for h = R/N with
N = 2000, 4000, 8000, 16000, and Richardson-extrapolates in h^2 (two levels).
Nothing about the exact solution is used in the solver; the exact values are
printed only for comparison afterwards.

Outputs: E_1s, <r>, <1/r>, <r^2>, and the radial probability in the 0.25-bohr bins
used by the sampler's histogram, P_bin = int_bin u^2 dr / int u^2 dr.
Declared failure (before running): |E - (-1/2)| > 1e-8 or |<r> - 3/2| > 1e-6 after
extrapolation, or the bin probabilities differ from int_bin 4 r^2 e^{-2r} dr by more
than 1e-6.
What this would not catch: an error in the Hamiltonian itself (shared with every
other part of the project: H = -1/2 lap - 1/r in atomic units).

Library versions: python 3.13, numpy 2.5.3, scipy 1.18.1
"""
import json, os
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import quad

R = 40.0
BINS = np.arange(0.0, 10.0 + 1e-9, 0.25)


def solve(N):
    h = R/N
    r = h*np.arange(1, N)
    d = 1.0/h**2 - 1.0/r
    e = -0.5/h**2*np.ones(N - 2)
    E, U = eigh_tridiagonal(d, e, select="i", select_range=(0, 0))
    u = U[:, 0]
    u = u*np.sign(u.sum())
    # trapezoid (endpoints are zero) -> normalisation and moments, O(h^2)
    n = np.sum(u**2)*h
    p = u**2*h/n
    mom = dict(r=np.sum(p*r), invr=np.sum(p/r), r2=np.sum(p*r**2))
    # bin probabilities: integrate u^2 on each bin by trapezoid on the grid
    cdf = np.concatenate([[0.0], np.cumsum(0.5*(np.concatenate([[0.0], u[:-1]**2]) + u**2)*h)])/n
    rr = np.concatenate([[0.0], r])
    Pb = np.diff(np.interp(BINS, rr, cdf))
    return E[0], mom, Pb


def richardson(vals):
    """vals at h, h/2, h/4, h/8 with error series in h^2, h^4: two levels."""
    a = [(4*vals[i + 1] - vals[i])/3 for i in range(len(vals) - 1)]
    b = [(16*a[i + 1] - a[i])/15 for i in range(len(a) - 1)]
    return a, b


if __name__ == "__main__":
    Ns = [2000, 4000, 8000, 16000]
    res = [solve(N) for N in Ns]
    Es = [x[0] for x in res]
    print("N       E_1s               <r>              <1/r>            <r^2>")
    for N, (E, m, _) in zip(Ns, res):
        print(f"{N:<7} {E:.12f}  {m['r']:.12f}  {m['invr']:.12f}  {m['r2']:.12f}")
    out = {}
    for key, getter in (("E", lambda x: x[0]), ("r", lambda x: x[1]["r"]),
                        ("invr", lambda x: x[1]["invr"]), ("r2", lambda x: x[1]["r2"])):
        v = [getter(x) for x in res]
        a, b = richardson(v)
        out[key] = b[-1]
        print(f"Richardson {key:<5}: level1 {a[-1]:.12f}  level2 {b[-1]:.12f}  (change {b[-1]-b[-2]:.1e})")
    Pv = np.array([x[2] for x in res])
    a, b = richardson(list(Pv))
    Pb = b[-1]
    exact = {"E": -0.5, "r": 1.5, "invr": 1.0, "r2": 3.0}
    Pex = np.array([quad(lambda r: 4*r**2*np.exp(-2*r), lo, hi)[0] for lo, hi in zip(BINS[:-1], BINS[1:])])
    print()
    print("Comparison with the exact 1s values (used only here):")
    fail = False
    for k in exact:
        d = out[k] - exact[k]
        print(f"  {k:<5} {out[k]:.12f}  exact {exact[k]}  diff {d:+.1e}")
    fail |= abs(out["E"] + 0.5) > 1e-8 or abs(out["r"] - 1.5) > 1e-6
    dP = np.max(np.abs(Pb - Pex))
    print(f"  bin probabilities: max |P_solver - P_exact| = {dP:.1e} over {len(Pb)} bins")
    fail |= dP > 1e-6
    print("RESULT:", "FAIL" if fail else "PASS")
    os.makedirs("../results", exist_ok=True)
    json.dump(dict(E=out["E"], r=out["r"], invr=out["invr"], r2=out["r2"],
                   bins=BINS.tolist(), P_bin=Pb.tolist()),
              open("../results/radial_reference.json", "w"), indent=1)
===== END FILE =====

===== FILE: code/run_all.py =====
"""
run_all.py -- the pre-registered runs of protocol.md section 5.

Each job is written to ../results/raw/<name>.npz with its parameters, per-chain
block means (E_mix, r_end, r_mid, invr_mid, r2_mid), middle-bead histograms and
acceptance counts. Jobs already present are skipped, so the script can be
re-run after an interruption. Usage: python3 run_all.py [job-prefix ...]

Library versions: python 3.13, numpy 2.5.3, numba 0.68.1
"""
import os, sys, time, json
import numpy as np
import pigs
from slice_weight import POT_COULOMB, POT_HARMONIC

OUT = os.path.join(os.path.dirname(__file__), "..", "results", "raw")
os.makedirs(OUT, exist_ok=True)

JOBS = []
# C-a: oscillator positive control
for dt in (0.5, 0.125):
    JOBS.append(dict(name=f"Ca_osc_dt{dt}", dtau=dt, T=8.0, alpha=0.7, pot=POT_HARMONIC,
                     trial=pigs.TRIAL_GAUSS, nchains=32, nwarm=500, nblocks=80, bsize=50,
                     lseg_time=1.0, seed=101 + int(1/dt)))
# C-b: exact trial function
JOBS.append(dict(name="Cb_exact_dt0.125", dtau=0.125, T=8.0, alpha=1.0, nchains=16,
                 nwarm=200, nblocks=10, bsize=50, lseg_time=1.0, seed=201))
# C-c: primitive weight with cutoff
for eta in (0.3, 0.1):
    JOBS.append(dict(name=f"Cc_prim_eta{eta}", dtau=0.25, T=8.0, alpha=0.8,
                     pot=pigs.POT_PRIMITIVE, eta=eta, nchains=32, nwarm=500, nblocks=40,
                     bsize=50, lseg_time=1.0, seed=301 + int(100*eta)))
# E1: main sweep, alpha = 0.8
for k, dt in enumerate((0.5, 0.25, 0.125, 0.0625, 0.03125)):
    JOBS.append(dict(name=f"E1_a0.8_dt{dt}", dtau=dt, T=16.0, alpha=0.8, nchains=64,
                     nwarm=1000, nblocks=300, bsize=50, lseg_time=1.0, seed=1000 + k))
# E2: alpha = 1.2
for k, dt in enumerate((0.5, 0.25, 0.125, 0.0625)):
    JOBS.append(dict(name=f"E2_a1.2_dt{dt}", dtau=dt, T=16.0, alpha=1.2, nchains=64,
                     nwarm=1000, nblocks=300, bsize=50, lseg_time=1.0, seed=2000 + k))
# P: projection length
for k, TT in enumerate((8.0, 32.0)):
    JOBS.append(dict(name=f"P_a0.8_dt0.125_T{int(TT)}", dtau=0.125, T=TT, alpha=0.8,
                     nchains=64, nwarm=1000, nblocks=300, bsize=50, lseg_time=1.0,
                     seed=3000 + k))
# R: radial density (pure estimators), long segments
for k, dt in enumerate((0.25, 0.125, 0.0625)):
    JOBS.append(dict(name=f"R_a0.8_dt{dt}_T32", dtau=dt, T=32.0, alpha=0.8, nchains=64,
                     nwarm=1000, nblocks=200, bsize=50, lseg_time=4.0, seed=4000 + k))


def run(job):
    path = os.path.join(OUT, job["name"] + ".npz")
    if os.path.exists(path):
        print("skip", job["name"], flush=True)
        return
    kw = {k: v for k, v in job.items() if k != "name"}
    t0 = time.time()
    res = pigs.simulate(**kw)
    el = time.time() - t0
    a = res["accs"].sum(0)
    E, dE = pigs.chain_stats(res["outs"], 0)
    rm, drm = pigs.chain_stats(res["outs"], 2)
    np.savez_compressed(path, outs=res["outs"], hists=res["hists"], accs=res["accs"],
                        M=res["M"], lseg=res["lseg"], elapsed=el,
                        params=json.dumps(res["params"]))
    print(f"{job['name']:<26} M={res['M']:<5} l={res['lseg']:<4} {el:7.1f}s "
          f"acc_int={a[0]/max(a[1],1):.2f} acc_end={a[2]/a[3]:.2f} "
          f"E_mix={E:.6f}+-{dE:.1e} r_mid={rm:.4f}+-{drm:.1e}", flush=True)


if __name__ == "__main__":
    pref = sys.argv[1:]
    for job in JOBS:
        if not pref or any(job["name"].startswith(p) for p in pref):
            run(job)
    print("done", flush=True)
===== END FILE =====

===== FILE: code/predict_all.py =====
"""
predict_all.py -- deterministic predictions for every pre-registered run, the
primitive-weight control down to eta = 1e-3, and the numbers for the comparison
with Kole and De Raedt's Table II. Writes ../results/predictions.json.

Coulomb runs: transfer.build(R=25, panel=0.25, m=12) (grid convergence in
check_transfer.out). Oscillator: closed forms (transfer.osc_predictions).
Primitive: free radial kernel times exp(-dtau (V(r)+V(r'))/2), V = -1/max(r, eta),
on a grid graded geometrically toward r = 0 so that r ~ eta is resolved; the
eigenvalue at each eta is checked by doubling the nodes per panel.

Library versions: python 3.13, numpy 2.5.3, scipy 1.18.1
"""
import json, os, re
import numpy as np
from numpy.polynomial.legendre import leggauss
import transfer as T
from run_all import JOBS

BINS = np.arange(0.0, 10.0 + 1e-9, 0.25)
BINS_FULL = np.concatenate([BINS, [25.0]])        # last bin = overflow (r > 10)


def coulomb_pred(dtau, Tt, alpha, cache={}):
    if dtau not in cache:
        cache[dtau] = T.build(dtau, R=25.0, panel=0.25, m=12)
    r, w, A = cache[dtau]
    M = int(round(Tt/dtau)); M += M % 2
    uT = r*np.exp(-alpha*r)
    EL = -alpha**2/2 + (alpha - 1)/r
    p = T.predictions(r, w, A, dtau, M, uT, EL, BINS_FULL)
    return {k: (v.tolist() if isinstance(v, np.ndarray) else v) for k, v in p.items()}


def graded_grid(eta, R=25.0, m=12):
    """Panels: geometric from eta/50 up to 0.25, then uniform 0.25 to R, with an
    extra edge at eta so that the kink of V = -1/max(r, eta) is on a panel edge
    (run 1 without it: m=12 vs m=24 differed by 8.8e-5 at eta = 0.3)."""
    g = list(np.geomspace(eta/50, 0.25, int(np.ceil(np.log(0.25/(eta/50))/np.log(2))) + 1))
    edges = np.array(sorted(set([0.0] + g + list(np.arange(0.5, R + 1e-9, 0.25)) + [eta])))
    xg, wg = leggauss(m)
    lo = edges[:-1, None]; hi = edges[1:, None]
    r = (0.5*(hi - lo)*(xg[None, :] + 1) + lo).ravel()
    w = (0.5*(hi - lo)*wg[None, :]).ravel()
    return r, w


def prim_matrix(dtau, eta, m=12):
    r, w = graded_grid(eta, m=m)
    V = -1.0/np.maximum(r, eta)
    K = T.free_kernel0(r[:, None], r[None, :], dtau)*np.exp(-0.5*dtau*(V[:, None] + V[None, :]))
    sw = np.sqrt(w)
    return r, w, sw[:, None]*K*sw[None, :]


def prim_pred(dtau, eta, Tt, alpha, m=12):
    r, w, A = prim_matrix(dtau, eta, m)
    M = int(round(Tt/dtau)); M += M % 2
    uT = r*np.exp(-alpha*r)
    EL = -alpha**2/2 + (alpha - 1)/r
    p = T.predictions(r, w, A, dtau, M, uT, EL, BINS_FULL)
    return {k: (v.tolist() if isinstance(v, np.ndarray) else v) for k, v in p.items()}


if __name__ == "__main__":
    out = {"runs": {}, "primitive_sweep": [], "tableII": {}}
    for job in JOBS:
        name = job["name"]
        if name.startswith("Ca_"):
            p = T.osc_predictions(job["dtau"], job["alpha"], int(round(job["T"]/job["dtau"])))
            out["runs"][name] = {k: float(v) for k, v in p.items()}
        elif name.startswith("Cc_"):
            out["runs"][name] = prim_pred(job["dtau"], job["eta"], job["T"], job["alpha"])
        else:
            out["runs"][name] = coulomb_pred(job["dtau"], job["T"], job["alpha"])
        print(f"{name:<26} E_mix={out['runs'][name]['E_mix']:.8f}", flush=True)

    print("\nPrimitive weight with cutoff, dtau = 1/4: E_eig(eta) = -ln(lambda_0)/dtau")
    print("  eta       E_eig(m=12)        E_eig(m=24)        diff      eta*E_eig")
    for eta in (0.3, 0.1, 0.03, 0.01, 0.003, 0.001):
        e = []
        for m in (12, 24):
            r, w, A = prim_matrix(0.25, eta, m)
            lam, _ = T.top_eig(A, 1)
            e.append(-np.log(lam[0])/0.25)
        out["primitive_sweep"].append(dict(eta=eta, E_eig=e[0], E_eig_m24=e[1]))
        print(f"  {eta:<8} {e[0]:18.10f} {e[1]:18.10f} {e[1]-e[0]:+.1e}  {eta*e[0]:+.4f}")

    print("\nKole-De Raedt Table II comparison (Kole-De Raedt slice weight, D = 1/2):")
    print("  tau      E_eig = -ln(l0)/tau     E_eig + 1/2     E_td = -d ln(l0)/dtau   E_td + 1/2")
    for tau in (0.05, 0.025):
        vals = {}
        for f in (1.0, 0.99, 1.01):
            t = tau*f
            r, w, A = T.build(t, R=25.0, panel=0.25, m=12)
            lam, _ = T.top_eig(A, 1)
            vals[f] = np.log(lam[0])
        Eeig = -vals[1.0]/tau
        Etd = -(vals[1.01] - vals[0.99])/(0.02*tau)
        out["tableII"][str(tau)] = dict(E_eig=Eeig, E_td=Etd)
        print(f"  {tau:<8} {Eeig:.10f}       {Eeig+0.5:+.2e}       {Etd:.10f}        {Etd+0.5:+.2e}")
    json.dump(out, open("../results/predictions.json", "w"), indent=1)
    print("\nwritten ../results/predictions.json")
===== END FILE =====

===== FILE: code/predict_curves.py =====
"""
predict_curves.py -- noise-free curves for the figures: E_mix at T -> infinity for
alpha = 0.8 and 1.2, E_eig, and the middle-bead <r>, <1/r> at T -> infinity, at the
nine S04 values dtau = 2^-1 ... 2^-5 (factor sqrt 2), plus the predicted radial
probability per bin at T -> infinity for dtau = 1/16. Writes ../results/curves.json.
Library versions: python 3.13, numpy 2.5.3, scipy 1.18.1
"""
import json
import numpy as np
import transfer as T

BINS_FULL = np.concatenate([np.arange(0.0, 10.0 + 1e-9, 0.25), [25.0]])
out = {"dtau": [], "E_eig": [], "E_mix_inf_0.8": [], "E_mix_inf_1.2": [],
       "r_mid_inf": [], "invr_mid_inf": [], "r2_mid_inf": []}
for k in range(9):
    dt = 0.5*2**(-k/2)
    r, w, A = T.build(dt, R=25.0, panel=0.25, m=12)
    for a in (0.8, 1.2):
        p = T.predictions(r, w, A, dt, 2, r*np.exp(-a*r), -a**2/2 + (a - 1)/r, BINS_FULL)
        out[f"E_mix_inf_{a}"].append(p["E_mix_inf"])
    out["dtau"].append(dt); out["E_eig"].append(p["E_eig"])
    out["r_mid_inf"].append(p["r_mid_inf"]); out["invr_mid_inf"].append(p["invr_mid_inf"])
    out["r2_mid_inf"].append(p["r2_mid_inf"])
    print(f"dtau={dt:.6f} E_eig={p['E_eig']:.9f} E_mix(0.8)={out['E_mix_inf_0.8'][-1]:.9f} "
          f"E_mix(1.2)={out['E_mix_inf_1.2'][-1]:.9f} <r>={p['r_mid_inf']:.7f} <1/r>={p['invr_mid_inf']:.7f}", flush=True)
json.dump(out, open("../results/curves.json", "w"), indent=1)
===== END FILE =====

===== FILE: code/analyze.py =====
"""
analyze.py -- everything the article reports, from ../results/raw/*.npz,
../results/predictions.json, ../results/curves.json, ../results/radial_reference.json.

Prints all numbers to stdout (analyze.out), writes ../results/summary.json, the
LaTeX table fragments ../results/tables/*.tex that the article inputs, and the
figures ../results/figures/*.pdf (+ .png).

Statistics: chains are independent, so the error of a run average is the standard
deviation of the 64 (or 32, 16) chain means over sqrt(n_chains). Histograms: each
chain's bin fractions are one sample; per-bin error from the chain-to-chain spread.
Fits: weighted least squares (scipy.optimize.curve_fit, absolute_sigma=True).

Library versions: python 3.13, numpy 2.5.3, scipy 1.18.1, matplotlib (see output)
"""
import json, os, glob
import numpy as np
from scipy.optimize import curve_fit
from scipy.stats import chi2 as chi2dist
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "..", "results")
os.makedirs(os.path.join(RES, "tables"), exist_ok=True)
os.makedirs(os.path.join(RES, "figures"), exist_ok=True)
pred = json.load(open(os.path.join(RES, "predictions.json")))
curves = json.load(open(os.path.join(RES, "curves.json")))
ref = json.load(open(os.path.join(RES, "radial_reference.json")))
BLUE, ORANGE, AQUA, GREY = "#2a78d6", "#eb6834", "#1baf7a", "#6b6b6b"
QN = ["E_mix", "r_end", "r_mid", "invr_mid", "r2_mid"]


def pigs_blocking(outs, q):
    """Same as pigs.blocking_curve (copied to keep analyze.py free of numba)."""
    data = outs[:, :, q]
    nc, nb = data.shape
    res = []
    L = 1
    while nb//L >= 8:
        k = nb//L
        bl = data[:, :k*L].reshape(nc, k, L).mean(axis=2)
        res.append((L, np.sqrt(bl.var(ddof=1)/(nc*k))))
        L *= 2
    return res

print("matplotlib", matplotlib.__version__)
runs = {}
for f in sorted(glob.glob(os.path.join(RES, "raw", "*.npz"))):
    d = np.load(f, allow_pickle=False)
    name = os.path.basename(f)[:-4]
    outs = d["outs"]
    nc = outs.shape[0]
    cm = outs.mean(axis=1)                     # chain means (nc, 5)
    mean = cm.mean(axis=0)
    err = cm.std(axis=0, ddof=1)/np.sqrt(nc)
    runs[name] = dict(outs=outs, hists=d["hists"], accs=d["accs"], M=int(d["M"]),
                      params=json.loads(str(d["params"])), mean=mean, err=err,
                      elapsed=float(d["elapsed"]), nc=nc)

# ------------------------------------------------------------- 1. run vs prediction
print("\n=== 1. Monte Carlo vs deterministic prediction (same dtau, M, trial) ===")
print(f"{'run':<26}{'quantity':<10}{'MC':>14}{'err':>10}{'predicted':>14}{'z':>8}")
zs_E, zs_all, rows = [], [], []
for name, R in runs.items():
    P = pred["runs"].get(name)
    if P is None:
        continue
    if name.startswith("Ca_"):
        qs = [("E_mix", 0), ("r2_mid", 4)]
    elif name.startswith("Cb_"):
        qs = [("E_mix", 0)]
    else:
        qs = [("E_mix", 0), ("r_end", 1), ("r_mid", 2), ("invr_mid", 3), ("r2_mid", 4)]
    for q, i in qs:
        m, e, p = R["mean"][i], R["err"][i], P[q]
        if e == 0:
            z = 0.0 if abs(m - p) < 1e-12 else np.inf
        else:
            z = (m - p)/e
        print(f"{name:<26}{q:<10}{m:14.6f}{e:10.1e}{p:14.6f}{z:8.2f}")
        rows.append(dict(run=name, q=q, mc=m, err=e, pred=p, z=z))
        if e > 0:
            zs_all.append(z)
            if q == "E_mix":
                zs_E.append(z)
zs_E = np.array(zs_E); zs_all = np.array(zs_all)
chi2E = float(np.sum(zs_E**2)); pE = float(chi2dist.sf(chi2E, len(zs_E)))
print(f"\nEnergy averages: chi2 = {chi2E:.2f} for {len(zs_E)} runs, p = {pE:.3f}; max |z| = {np.max(np.abs(zs_E)):.2f}")
print(f"All averages: {len(zs_all)} comparisons, max |z| = {np.max(np.abs(zs_all)):.2f}, "
      f"|z| > 2: {int(np.sum(np.abs(zs_all) > 2))}, |z| > 3: {int(np.sum(np.abs(zs_all) > 3))}")
if "Cb_exact_dt0.125" in runs:
    dev = np.max(np.abs(runs["Cb_exact_dt0.125"]["outs"][:, :, 0] + 0.5))
    print(f"C-b exact trial: max |block mean of E_L + 1/2| = {dev:.1e}")

# ------------------------------------------------------------- 2. histograms
print("\n=== 2. Middle-bead radial histograms vs predicted bin probabilities ===")
edges = np.array(ref["bins"] + [25.0])
Pex = np.array(ref["P_bin"] + [1.0 - float(np.sum(ref["P_bin"]))])
hist_res = {}
for name, R in runs.items():
    if not (name.startswith("R_") or name.startswith("E1_")):
        continue
    H = R["hists"]
    frac = H/H.sum(axis=1, keepdims=True)
    pm = frac.mean(axis=0); pe = frac.std(axis=0, ddof=1)/np.sqrt(R["nc"])
    Ppred = np.array(pred["runs"][name]["P_mid"])
    Ntot = H.sum()
    nc = R["nc"]
    # (a) pre-registered: bins with expected count >= 10 (in total)
    ok = (Ppred*Ntot >= 10) & (pe > 0)
    c2 = float(np.sum(((pm[ok] - Ppred[ok])/pe[ok])**2)); dof = int(ok.sum())
    # (b) post hoc (added after (a) failed for E1 at dtau = 1/2 because of tail bins in
    #     which most chains have zero counts, where the chain-to-chain error is not
    #     usable): bins with expected count >= 20 per chain kept, all others merged
    #     into one tail bin.
    keep = Ppred*Ntot/nc >= 20
    fr_k = frac[:, keep]; fr_t = frac[:, ~keep].sum(axis=1, keepdims=True)
    F2 = np.hstack([fr_k, fr_t]); P2 = np.append(Ppred[keep], Ppred[~keep].sum())
    X2 = np.append(Pex[keep], Pex[~keep].sum())
    m2 = F2.mean(axis=0); e2 = F2.std(axis=0, ddof=1)/np.sqrt(nc)
    c2b = float(np.sum(((m2 - P2)/e2)**2)); dofb = len(P2)
    c2x = float(np.sum(((m2 - X2)/e2)**2))
    hist_res[name] = dict(pm=pm, pe=pe, Ppred=Ppred, chi2_pre=c2, dof_pre=dof,
                          p_pre=float(chi2dist.sf(c2, dof)), chi2=c2b, dof=dofb,
                          p=float(chi2dist.sf(c2b, dofb)), chi2_exact=c2x,
                          p_exact=float(chi2dist.sf(c2x, dofb)))
    print(f"{name:<26} pre-registered test: chi2/dof = {c2:.1f}/{dof}, p = {hist_res[name]['p_pre']:.3f}; "
          f"tail merged: chi2/dof = {c2b:.1f}/{dofb}, p = {hist_res[name]['p']:.3f}; "
          f"vs exact 4r^2e^-2r (tail merged): chi2/dof = {c2x:.1f}/{dofb}, p = {hist_res[name]['p_exact']:.2g}")

# ------------------------------------------------------------- 3. fits
def f_lin(x, E0, a): return E0 + a*x
def f_quad(x, E0, a, b): return E0 + a*x + b*x**2
def f_pow(x, E0, a, p): return E0 + a*x**p
MODELS = [("p=1", f_lin, [-0.5, 0.01]), ("p=1,2", f_quad, [-0.5, 0.01, 0.0]),
          ("p free", f_pow, [-0.5, 0.01, 1.0])]


def do_fit(x, y, s, fn, p0):
    popt, pcov = curve_fit(fn, x, y, p0=p0, sigma=s, absolute_sigma=True, maxfev=20000)
    c2 = float(np.sum(((y - fn(x, *popt))/s)**2)); dof = len(x) - len(popt)
    pv = float(chi2dist.sf(c2, dof)) if dof > 0 else float("nan")
    return popt, np.sqrt(np.diag(pcov)), c2, dof, pv


def sweep(prefix):
    names = sorted([n for n in runs if n.startswith(prefix)], key=lambda n: -runs[n]["params"]["dtau"])
    x = np.array([runs[n]["params"]["dtau"] for n in names])
    y = np.array([runs[n]["mean"][0] for n in names])
    s = np.array([runs[n]["err"][0] for n in names])
    return names, x, y, s


fits = {}
print("\n=== 3. Extrapolation of E_mix(dtau) ===")
for prefix, label in (("E1_", "alpha=0.8"), ("E2_", "alpha=1.2")):
    names, x, y, s = sweep(prefix)
    if len(x) < 3:
        continue
    fits[label] = {}
    print(f"{label}: dtau = {x.tolist()}")
    for mname, fn, p0 in MODELS:
        if len(x) - len(p0) < 1:
            continue
        try:
            popt, perr, c2, dof, pv = do_fit(x, y, s, fn, p0)
            popt2, perr2, *_ = do_fit(x[1:], y[1:], s[1:], fn, p0) if len(x) - 1 - len(p0) >= 0 else (popt*np.nan, perr*np.nan)
        except Exception as ex:
            print("  fit failed", mname, ex); continue
        drop = popt2[0] - popt[0]
        accepted = (pv > 0.05) and (abs(drop) < perr[0])
        fits[label][mname] = dict(E0=popt[0], dE0=perr[0], params=popt.tolist(), perr=perr.tolist(),
                                  chi2=c2, dof=dof, p=pv, drop=drop, accepted=bool(accepted))
        extra = f" p={popt[2]:.2f}+-{perr[2]:.2f}" if mname == "p free" else ""
        print(f"  {mname:<7} E0 = {popt[0]:.6f} +- {perr[0]:.1e}  chi2/dof = {c2:.2f}/{dof}  p = {pv:.2f}"
              f"  drop-largest change = {drop:+.1e}{extra}  {'ACCEPTED' if accepted else 'rejected'}")
    # same fits applied to the noise-free predictions at the same points (model check)
    yp = np.array([pred["runs"][n]["E_mix"] for n in names])
    for mname, fn, p0 in MODELS:
        if len(x) - len(p0) < 1:
            continue
        popt, *_ = do_fit(x, yp, s, fn, p0)
        fits[label].setdefault("model_check", {})[mname] = popt[0]
        print(f"  [model check] same fit on the deterministic E_mix at these points: E0 = {popt[0]:.6f}")

# central value and budget (protocol addendum)
budget = {}
if "alpha=0.8" in fits:
    F = fits["alpha=0.8"]
    order = ["p=1", "p=1,2", "p free"]
    acc = [m for m in order if m in F and F[m]["accepted"]]
    central = acc[0] if acc else "p=1"
    if not acc:
        print("  WARNING: no fit accepted; central value from p=1 (criterion 6 failed)")
    E0 = F[central]["E0"]
    stat = F[central]["dE0"]
    spread = max([abs(F[m]["E0"] - E0) for m in acc if m != central] + [0.0])
    extrap = float(np.hypot(spread, F[central]["drop"]))
    proj = max(abs(pred["runs"][n]["E_mix"] - pred["runs"][n]["E_mix_inf"]) for n in sweep("E1_")[0])
    quadb = 1e-6
    trial = float("nan")
    if "alpha=1.2" in fits:
        F2 = fits["alpha=1.2"]
        m2 = central if central in F2 else "p=1"
        trial = abs(E0 - F2[m2]["E0"])
    tot = float(np.sqrt(stat**2 + extrap**2 + proj**2 + quadb**2 + (trial if np.isfinite(trial) else 0)**2))
    budget = dict(central_model=central, E0=E0, stat=stat, extrap=extrap, spread=spread,
                  drop=F[central]["drop"], proj=proj, quad=quadb, trial=trial, total=tot)
    print("\n=== 4. E_1s and error budget (alpha = 0.8, central model %s) ===" % central)
    for k in ("stat", "extrap", "proj", "quad", "trial", "total"):
        print(f"  {k:<7} {budget[k]:.1e}")
    print(f"  E_1s = {E0:.5f} +- {tot:.5f}   (E_1s + 1/2 = {E0+0.5:+.1e} = {(E0+0.5)/tot:+.2f} sigma)")
    if "alpha=1.2" in fits:
        F2 = fits["alpha=1.2"]
        m2 = central if central in F2 else "p=1"
        d = F[m2]["E0"] - F2[m2]["E0"]
        comb = np.hypot(F[m2]["dE0"], F2[m2]["dE0"])
        print(f"  E1 vs E2 ({m2} fits): difference {d:+.1e}, combined sigma {comb:.1e}, ratio {d/comb:+.2f}")
        budget["E1_E2_ratio"] = d/comb
        budget["E1_E2_model"] = m2

# ------------------------------------------------------------- 4b. secondary joint fit (not pre-registered)
joint = {}
if "alpha=0.8" in fits and "alpha=1.2" in fits:
    n1, x1, y1, s1 = sweep("E1_"); n2, x2, y2, s2 = sweep("E2_")
    X = np.concatenate([x1, x2]); Y = np.concatenate([y1, y2]); Sg = np.concatenate([s1, s2])
    G = np.concatenate([np.zeros(len(x1)), np.ones(len(x2))])
    def f_joint(xg, E0, a1, b1, a2, b2):
        x, g = xg
        return E0 + np.where(g == 0, a1*x + b1*x**2, a2*x + b2*x**2)
    popt, pcov = curve_fit(f_joint, (X, G), Y, p0=[-0.5, 0.01, 0, -0.01, 0], sigma=Sg, absolute_sigma=True)
    c2 = float(np.sum(((Y - f_joint((X, G), *popt))/Sg)**2)); dof = len(Y) - 5
    joint = dict(E0=popt[0], dE0=float(np.sqrt(pcov[0, 0])), chi2=c2, dof=dof, p=float(chi2dist.sf(c2, dof)))
    print(f"\n=== 4b. Secondary (not pre-registered): E1 and E2 jointly, common E0, p=1,2 each ===")
    print(f"  E0 = {popt[0]:.6f} +- {joint['dE0']:.1e}  chi2/dof = {c2:.2f}/{dof}  p = {joint['p']:.2f}")

# ------------------------------------------------------------- 5. pure moments
print("\n=== 5. Pure (middle-bead) moments, radial runs (T = 32) ===")
rnames = sorted([n for n in runs if n.startswith("R_")], key=lambda n: -runs[n]["params"]["dtau"])
pure = {}
if rnames:
    x = np.array([runs[n]["params"]["dtau"] for n in rnames])
    for q, i, exact in (("r_mid", 2, 1.5), ("invr_mid", 3, 1.0), ("r2_mid", 4, 3.0), ("r_end", 1, None)):
        y = np.array([runs[n]["mean"][i] for n in rnames]); s = np.array([runs[n]["err"][i] for n in rnames])
        line = "  ".join(f"{yy:.4f}+-{ss:.1e}" for yy, ss in zip(y, s))
        if q != "r_end":
            popt, perr, c2, dof, pv = do_fit(x, y, s, f_lin, [exact, 0.1])
            pure[q] = dict(x=x.tolist(), y=y.tolist(), s=s.tolist(), X0=popt[0], dX0=perr[0], chi2=c2, dof=dof)
            print(f"  {q:<9} {line}   linear extrapolation: {popt[0]:.4f} +- {perr[0]:.1e} (exact {exact}, "
                  f"chi2/dof {c2:.1f}/{dof})")
        else:
            pure[q] = dict(x=x.tolist(), y=y.tolist(), s=s.tolist())
            print(f"  {q:<9} {line}   (mixed estimator, NOT <r>)")
    Evir = [-0.5*runs[n]["mean"][3] for n in rnames]
    print("  virial energy -<1/r>_mid/2:", "  ".join(f"{e:.4f}" for e in Evir))

# ------------------------------------------------------------- 5b. blocking vs chain-mean error
print("\n=== 5b. Blocking plateau vs chain-mean error (energy), production runs ===")
bratios = []
for name in sorted(runs):
    if name[:2] not in ("E1", "E2", "P_", "R_"):
        continue
    bc = pigs_blocking(runs[name]["outs"], 0)
    plateau = max(e for L, e in bc[-3:])
    ratio = plateau/runs[name]["err"][0]
    bratios.append(ratio)
    print(f"  {name:<26} chain-mean error {runs[name]['err'][0]:.2e}  blocking plateau {plateau:.2e}  ratio {ratio:.2f}")

# ------------------------------------------------------------- 6. other numbers
print("\n=== 6. Other numbers ===")
for name in sorted(runs):
    R = runs[name]; a = R["accs"].sum(0)
    print(f"  {name:<26} M={R['M']:<5} l={R['params']['lseg']:<4} chains={R['nc']:<3} "
          f"acc_int={a[0]/max(a[1],1):.2f} acc_end={a[2]/a[3]:.2f} wall={R['elapsed']:.0f}s")
print("  primitive control (deterministic, dtau = 1/4):")
for e in pred["primitive_sweep"]:
    print(f"    eta={e['eta']:<6} E_eig={e['E_eig']:.6f}  eta*E={e['eta']*e['E_eig']:+.4f}")
print("  Table II:", json.dumps(pred["tableII"]))

# ------------------------------------------------------------- tables
def fmt_pm(m, e, nd=5):
    return f"${m:.{nd}f}({int(round(e*10**nd))})$" if e > 0 else f"${m:.{nd}f}$"

T1 = []
order = ["Ca_osc_dt0.5", "Ca_osc_dt0.125", "Cb_exact_dt0.125", "Cc_prim_eta0.3", "Cc_prim_eta0.1"] + \
        [n for n, *_ in [sweep("E1_")]][0] + [n for n, *_ in [sweep("E2_")]][0] + \
        sorted([n for n in runs if n.startswith("P_")]) + rnames
labels = {"Ca": "oscillator", "Cb": "exact $\\Psi_T$", "Cc": "primitive", "E1": "", "E2": "", "P_": "", "R_": ""}
for n in order:
    if n not in runs or n not in pred["runs"]:
        continue
    R = runs[n]; P = pred["runs"][n]; pr = R["params"]
    dt = pr["dtau"]; dts = {0.5: "1/2", 0.25: "1/4", 0.125: "1/8", 0.0625: "1/16", 0.03125: "1/32"}[dt]
    if n.startswith("Ca"):
        what = f"osc., $a={pr['alpha']}$"
    elif n.startswith("Cb"):
        what = "$\\alpha=1$"
    elif n.startswith("Cc"):
        what = f"prim., $\\eta={pr['eta']}$"
    else:
        what = f"$\\alpha={pr['alpha']}$"
    z = (R["mean"][0] - P["E_mix"])/R["err"][0] if R["err"][0] > 0 else 0.0
    T1.append(f"{what} & {dts} & {int(pr['T'])} & {fmt_pm(R['mean'][0], R['err'][0])} & ${P['E_mix']:.5f}$ & ${z:+.1f}$ \\\\")
open(os.path.join(RES, "tables", "runs.tex"), "w").write("\n".join(T1) + "\n")

if budget:
    B = budget
    lines = [
        f"statistical (fit error, central fit) & ${B['stat']*1e4:.1f}$ \\\\",
        f"extrapolation (fit spread, drop-largest) & ${B['extrap']*1e4:.1f}$ \\\\",
        f"projection length ($T=16$) & ${B['proj']*1e4:.1f}$ \\\\",
        f"trial function ($\\alpha=0.8$ vs $1.2$) & ${B['trial']*1e4:.1f}$ \\\\",
        f"slice-action quadrature & $<0.01$ \\\\",
        f"\\hline total (quadrature sum) & ${B['total']*1e4:.1f}$ \\\\",
    ]
    open(os.path.join(RES, "tables", "budget.tex"), "w").write("\n".join(lines) + "\n")

# ------------------------------------------------------------- figures
plt.rcParams.update({"font.size": 8, "font.family": "serif", "axes.linewidth": 0.6,
                     "xtick.major.width": 0.6, "ytick.major.width": 0.6, "lines.linewidth": 1.0})
cx = np.array(curves["dtau"])
fig, ax = plt.subplots(figsize=(3.4, 2.6))
ax.axhline(-0.5, color="black", lw=0.6, ls=":")
ax.plot(cx, curves["E_eig"], color=GREY, lw=1.0, label=r"$-\ln\lambda_0/\Delta\tau$ (S04)")
for prefix, key, col, lab in (("E1_", "E_mix_inf_0.8", BLUE, r"$E_{\rm mix}$, $\alpha=0.8$"),
                              ("E2_", "E_mix_inf_1.2", ORANGE, r"$E_{\rm mix}$, $\alpha=1.2$")):
    ax.plot(cx, curves[key], color=col, lw=0.8, ls="--")
    names, x, y, s = sweep(prefix)
    ax.errorbar(x, y, yerr=s, fmt="o", ms=3, color=col, capsize=1.5, elinewidth=0.7, label=lab)
    lab2 = "alpha=0.8" if prefix == "E1_" else "alpha=1.2"
    if lab2 in fits and "p=1,2" in fits[lab2]:
        pp = fits[lab2]["p=1,2"]["params"]
        xx = np.linspace(0, 0.52, 50)
        ax.plot(xx, f_quad(xx, *pp), color=col, lw=0.6, alpha=0.7)
ax.set_xlim(0, 0.52)
ax.set_xlabel(r"$\Delta\tau$ (hartree$^{-1}$)")
ax.set_ylabel(r"energy (hartree)")
ax.legend(frameon=False, fontsize=6.5, loc="upper left")
fig.tight_layout()
for ext in ("pdf", "png"):
    fig.savefig(os.path.join(RES, "figures", f"fig_energy.{ext}"), dpi=200)

FIGRUN = "R_a0.8_dt0.125_T32"
if rnames:
    nR = FIGRUN
    H = hist_res[nR]
    cen = 0.5*(edges[:-2] + edges[1:-1]); wdt = 0.25
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(3.4, 3.2), sharex=True,
                                 gridspec_kw=dict(height_ratios=[2.2, 1]))
    rr = np.linspace(0, 10, 400)
    a1.plot(rr, 4*rr**2*np.exp(-2*rr), color="black", lw=0.8, label=r"exact $4r^2e^{-2r}$")
    a1.step(edges[:-1], np.append(H["Ppred"][:-1], H["Ppred"][-2])/wdt, where="post", color=GREY, lw=0.7,
            label=r"predicted, $\Delta\tau=%s$" % "1/8")
    a1.errorbar(cen, H["pm"][:-1]/wdt, yerr=H["pe"][:-1]/wdt, fmt="o", ms=2.2, color=BLUE,
                elinewidth=0.6, capsize=0, label="Monte Carlo, middle bead")
    a1.set_ylabel(r"$P(r)$ (bohr$^{-1}$)")
    a1.legend(frameon=False, fontsize=6.5)
    zp = (H["pm"][:-1] - H["Ppred"][:-1])/np.where(H["pe"][:-1] > 0, H["pe"][:-1], np.inf)
    zx = (H["pm"][:-1] - Pex[:-1])/np.where(H["pe"][:-1] > 0, H["pe"][:-1], np.inf)
    a2.axhline(0, color="black", lw=0.5)
    a2.plot(cen, zp, "o", ms=2.2, color=BLUE, label="vs predicted")
    a2.plot(cen, zx, "s", ms=2.0, mfc="none", mec=ORANGE, mew=0.6, label="vs exact")
    a2.set_ylabel(r"residual / $\sigma$")
    a2.set_xlabel(r"$r$ (bohr)")
    a2.set_xlim(0, 8)
    a2.legend(frameon=False, fontsize=6, ncol=2, loc="upper right")
    fig.tight_layout()
    for ext in ("pdf", "png"):
        fig.savefig(os.path.join(RES, "figures", f"fig_radial.{ext}"), dpi=200)

summary = dict(rows=rows, chi2E=chi2E, pE=pE, fits=fits, budget=budget,
               hist={k: {kk: (vv.tolist() if isinstance(vv, np.ndarray) else vv) for kk, vv in v.items()}
                     for k, v in hist_res.items()},
               pure=pure)
json.dump(summary, open(os.path.join(RES, "summary.json"), "w"), indent=1, default=float)
print("\nwritten summary.json, tables/, figures/")

# ------------------------------------------------------------- numbers.tex (macros for the article)
def sci(x, nd=1):
    m, e = f"{x:.{nd}e}".split("e")
    return f"{m}\\times10^{{{int(e)}}}"

def pm_paren(m, e, nd):
    return f"{m:.{nd}f}({int(round(e*10**nd))})"

N = {}
N["nRuns"] = str(len([n for n in runs if n in pred["runs"]]))
N["chiE"] = f"{chi2E:.1f}"; N["nE"] = str(len(zs_E)); N["pE"] = f"{pE:.2f}"
N["nComp"] = str(len(zs_all)); N["maxZ"] = f"{np.max(np.abs(zs_all)):.1f}"
N["nZtwo"] = str(int(np.sum(np.abs(zs_all) > 2))); N["nZthree"] = str(int(np.sum(np.abs(zs_all) > 3)))
N["cpuHours"] = f"{sum(R['elapsed'] for R in runs.values())/3600:.1f}"
for r_ in rows:
    if r_["run"].startswith("Ca_") and r_["q"] == "E_mix":
        N["zOsc" + ("A" if "0.5" in r_["run"] else "B")] = f"{r_['z']:+.1f}"
    if r_["run"].startswith("Cc_") and r_["q"] == "E_mix":
        tag = "A" if "0.3" in r_["run"] else "B"
        N["zPrim" + tag] = f"{r_['z']:+.1f}"
        N["EPrim" + tag] = pm_paren(r_["mc"], r_["err"], 4)
        N["EPrimPred" + tag] = f"{r_['pred']:.4f}"
ps = {e["eta"]: e["E_eig"] for e in pred["primitive_sweep"]}
N["primEtaA"] = f"{ps[0.01]:.1f}"; N["primEtaB"] = f"{ps[0.001]:.0f}"; N["primEtaProd"] = f"{0.001*ps[0.001]:.2f}"
N["primEtaC"] = f"{ps[0.3]:.4f}"; N["primEtaD"] = f"{ps[0.1]:.4f}"; N["primEtaE"] = f"{ps[0.03]:.3f}"
tII = pred["tableII"]
N["tIIeigA"] = sci(tII["0.05"]["E_eig"] + 0.5); N["tIItdA"] = sci(tII["0.05"]["E_td"] + 0.5)
N["tIIeigB"] = sci(tII["0.025"]["E_eig"] + 0.5); N["tIItdB"] = sci(tII["0.025"]["E_td"] + 0.5)
for lab, tag in (("alpha=0.8", "A"), ("alpha=1.2", "B")):
    if lab in fits:
        for mname, mt in (("p=1", "Lin"), ("p=1,2", "Quad"), ("p free", "Pow")):
            if mname in fits[lab]:
                f_ = fits[lab][mname]
                N[f"fit{mt}{tag}"] = pm_paren(f_["E0"], f_["dE0"], 5)
                N[f"fit{mt}{tag}chi"] = f"{f_['chi2']:.1f}/{f_['dof']}"
                N[f"fit{mt}{tag}p"] = f"{f_['p']:.2f}"
                N[f"fit{mt}{tag}drop"] = sci(f_["drop"])
                N[f"fit{mt}{tag}acc"] = "accepted" if f_["accepted"] else "rejected"
                if mname == "p free":
                    N[f"fitPow{tag}exp"] = pm_paren(f_["params"][2], f_["perr"][2], 2)
        for mname, mt in (("p=1", "Lin"), ("p=1,2", "Quad"), ("p free", "Pow")):
            if "model_check" in fits[lab] and mname in fits[lab]["model_check"]:
                N[f"fitCheck{mt}{tag}"] = f"{fits[lab]['model_check'][mname]:.5f}"
if budget:
    N["Eres"] = f"{budget['E0']:.5f}"; N["Etot"] = f"{budget['total']:.5f}"
    N["EresPM"] = pm_paren(budget["E0"], budget["total"], 4)
    N["Estat"] = f"{budget['stat']*1e4:.1f}"; N["Eextrap"] = f"{budget['extrap']*1e4:.1f}"
    N["Eproj"] = f"{budget['proj']*1e4:.2f}"; N["Etrial"] = f"{budget['trial']*1e4:.1f}"
    N["Edev"] = f"{(budget['E0']+0.5)/budget['total']:+.1f}"
    N["Ecentral"] = {"p=1": "$p=1$ fixed", "p=1,2": "the joint $p=1,2$ fit", "p free": "free $p$"}[budget["central_model"]]
    if "E1_E2_ratio" in budget:
        N["EoneEtwo"] = f"{abs(budget['E1_E2_ratio']):.1f}"
    N["targetMet"] = "is met" if budget["total"] <= 1e-3 else "is not met"
    N["Etotsci"] = sci(budget["total"])
if rnames:
    nR = FIGRUN
    H = hist_res[nR]
    H16 = hist_res["R_a0.8_dt0.0625_T32"]
    N["histPsixteen"] = f"{H16['p']:.2f}"; N["histPXsixteen"] = f"{H16['p_exact']:.2f}"
    N["histChiXsixteen"] = f"{H16['chi2_exact']:.1f}/{H16['dof']}"
    N["histChi"] = f"{H['chi2']:.1f}/{H['dof']}"; N["histP"] = f"{H['p']:.2f}"
    N["histChiX"] = f"{H['chi2_exact']:.0f}/{H['dof']}"; N["histPX"] = sci(H["p_exact"])
    N["histChiPre"] = f"{H['chi2_pre']:.1f}/{H['dof_pre']}"; N["histPPre"] = f"{H['p_pre']:.2f}"
    for q, tag in (("r_mid", "R"), ("invr_mid", "Inv"), ("r2_mid", "Rsq")):
        if q in pure:
            N[f"pure{tag}"] = pm_paren(pure[q]["X0"], pure[q]["dX0"], 3)
            N[f"pure{tag}chi"] = f"{pure[q]['chi2']:.1f}/{pure[q]['dof']}"
    N["rMidLast"] = pm_paren(runs[nR]["mean"][2], runs[nR]["err"][2], 3)
    N["rEndLast"] = pm_paren(runs[nR]["mean"][1], runs[nR]["err"][1], 3)
    N["rMidLastPred"] = f"{pred['runs'][nR]['r_mid']:.3f}"
    N["EmixRlast"] = pm_paren(runs[nR]["mean"][0], runs[nR]["err"][0], 4)
    N["EmixRlastDev"] = f"{abs(runs[nR]['mean'][0] + 0.5)/runs[nR]['err'][0]:.1f}"
if joint:
    N["jointE"] = pm_paren(joint["E0"], joint["dE0"], 4)
    N["jointChi"] = f"{joint['chi2']:.1f}/{joint['dof']}"
zmax_row = max([r_ for r_ in rows if r_["err"] > 0], key=lambda r_: abs(r_["z"]))
N["zMaxWhat"] = {"r_mid": "$\\langle r\\rangle_{\\rm mid}$", "invr_mid": "$\\langle r^{-1}\\rangle_{\\rm mid}$",
                 "r2_mid": "$\\langle r^2\\rangle_{\\rm mid}$", "E_mix": "$E_{\\rm mix}$", "r_end": "end-bead $r$"}[zmax_row["q"]]
pre_fail = [n for n, H in hist_res.items() if H["p_pre"] < 0.01]
def _desc(n):
    d = {0.5: "1/2", 0.25: "1/4", 0.125: "1/8", 0.0625: "1/16", 0.03125: "1/32"}[runs[n]["params"]["dtau"]]
    return f"{n.split('_')[0]} at $\\dt={d}$"
N["histPreFail"] = " and ".join(_desc(n) for n in pre_fail) if pre_fail else "none"
N["nHistPreFail"] = str(len(pre_fail))
if bratios:
    lo, hi = min(bratios), max(bratios)
    N["blockRange"] = f"{100*max(abs(1-lo), abs(hi-1)):.0f}\\%"
N["histMinP"] = f"{min(H['p'] for H in hist_res.values()):.2f}"
with open(os.path.join(RES, "tables", "numbers.tex"), "w") as fh:
    for k, v in N.items():
        fh.write(f"\\newcommand{{\\{k}}}{{{v}}}\n")
print("numbers.tex:", len(N), "macros")
===== END FILE =====

===== FILE: code/check_slice_weight.py =====
"""
check_slice_weight.py -- quadrature error of slice_weight.slice_action.

Reference: adaptive quadrature of the same phi integral, copied from
S04-coulomb-slice-weight/assets/code/round-3/slice_kernel.py (I_coulomb_quad,
audited in S04), and, for the oscillator, the closed form
    I = dtau (x^2 + x.y + y^2)/6 + dtau^2/4        (3D; S03's 1D weight times three).
A second, independent reference for the Coulomb case integrates <V> = -erf(a/b)/a
over u directly (no phi substitution) with scipy.quad, on a few pairs.

Pairs tested, for dtau in {1/2, 1/8, 1/32}:
  (i)  'typical': x drawn from |psi_1s|^2-like radii, y = x + sqrt(dtau) N(0,1);
  (ii) 'nucleus': |x| in {1e-4, 1e-3, 1e-2, 0.1} * sqrt(dtau), y typical;
  (iii)'both near': both beads within 0.1 sqrt(dtau) of the nucleus.
Run 1 used one 32-point panel on [0, pi] and failed (ii) (4.6e-4; kept as
check_slice_weight.run1.out). Run 2 tests the graded rule of slice_weight.py.
Declared failure (before running): the chosen rule (16 nodes per panel) has max |dI| > 1e-6
on (i), or > 1e-4 on (ii)-(iii); or the harmonic case differs from the closed form
by more than 1e-12.
What this would not catch: an error shared by the bridge formula itself (both
references use <V> = -erf(a/b)/a, derived and checked in S04).
"""
import numpy as np
from scipy.integrate import quad
from scipy.special import erf
from slice_weight import slice_action, gl_rule, POT_COULOMB, POT_HARMONIC

D = 0.5
SQPI = np.sqrt(np.pi)


def h_np(z):
    return 2/SQPI if z < 1e-8 else erf(z)/z


def I_quad_phi(x, xp, tau):
    """S04 I_coulomb_quad with q2 = 1, D = 1/2 (same break points)."""
    def zphi(phi):
        y0 = np.cos(phi/2)**2*x + np.sin(phi/2)**2*xp
        return np.linalg.norm(y0)/(np.sqrt(D*tau)*np.sin(phi))
    f = lambda phi: h_np(zphi(phi))
    L = np.sqrt(D*tau)
    fx = np.linalg.norm(x)/L; fxp = np.linalg.norm(xp)/L
    pts = set()
    for c in (0.1, 1.0, 10.0):
        if 0 < c*fx < 1.0:
            pts.add(c*fx)
        if 0 < c*fxp < 1.0:
            pts.add(np.pi - c*fxp)
    pts = sorted(pts)
    val = quad(f, 0.0, np.pi, epsabs=1e-15, epsrel=1e-13, limit=500,
               points=pts if pts else None)[0]
    return -0.5*np.sqrt(tau/D)*val


def I_quad_u(x, xp, tau):
    """Direct u-integral of <V>_u = -erf(a/b)/a, b^2 = 4 D u (tau-u)/tau."""
    def f(u):
        t = u/tau
        a = np.linalg.norm((1-t)*x + t*xp)
        b = np.sqrt(4*D*u*(tau-u)/tau)
        if b == 0:
            return -1.0/a
        return -h_np(a/b)/b
    return quad(f, 0.0, tau, epsabs=1e-14, epsrel=1e-12, limit=500)[0]


def nb(x, y, tau, n, pot):
    gx, gw = gl_rule(n)
    return slice_action(x[0], x[1], x[2], y[0], y[1], y[2], tau, gx, gw, pot)


rng = np.random.default_rng(20261126)
NS = (8, 12, 16, 24)   # nodes per panel; each half [0,pi/2], [pi/2,pi] has >= 1 panel
print("Coulomb: |I_GL(n) - I_ref|, reference = adaptive phi quadrature (S04)")
fail = False
for tau in (0.5, 0.125, 0.03125):
    sets = {}
    # (i) typical
    r = rng.gamma(3.0, 0.5, size=60)            # radial law of |psi_1s|^2
    u = rng.normal(size=(60, 3)); u /= np.linalg.norm(u, axis=1)[:, None]
    X = r[:, None]*u
    Y = X + np.sqrt(tau)*rng.normal(size=(60, 3))
    sets["typical"] = list(zip(X, Y))
    # (ii) one bead near the nucleus
    pairs = []
    for c in (1e-4, 1e-3, 1e-2, 0.1):
        for _ in range(5):
            d = rng.normal(size=3); d /= np.linalg.norm(d)
            x = c*np.sqrt(tau)*d
            y = x + np.sqrt(tau)*rng.normal(size=3)
            pairs.append((x, y))
    sets["nucleus"] = pairs
    # (iii) both near
    pairs = []
    for _ in range(10):
        x = 0.1*np.sqrt(tau)*rng.normal(size=3)/np.sqrt(3)
        y = 0.1*np.sqrt(tau)*rng.normal(size=3)/np.sqrt(3)
        pairs.append((x, y))
    sets["both near"] = pairs
    for name, pairs in sets.items():
        ref = np.array([I_quad_phi(x, y, tau) for x, y in pairs])
        line = f"tau={tau:<8} {name:<10}"
        for n in NS:
            got = np.array([nb(x, y, tau, n, POT_COULOMB) for x, y in pairs])
            err = np.max(np.abs(got - ref))
            line += f"  n={n}: {err:.1e}"
            if n == 16:
                lim = 1e-6 if name == "typical" else 1e-4
                if err > lim:
                    fail = True
        print(line)

print()
print("Second reference (direct u-integral) vs adaptive phi quadrature, 6 pairs per tau")
for tau in (0.5, 0.03125):
    errs = []
    for _ in range(6):
        x = rng.normal(size=3); y = x + np.sqrt(tau)*rng.normal(size=3)
        errs.append(abs(I_quad_u(x, y, tau) - I_quad_phi(x, y, tau)))
    print(f"tau={tau}: max |I_u - I_phi| = {max(errs):.1e}")

print()
print("Harmonic: |I_GL(16) - closed form|")
for tau in (0.5, 0.125, 0.03125):
    errs = []
    for _ in range(50):
        x = rng.normal(size=3); y = x + np.sqrt(tau)*rng.normal(size=3)
        cf = tau*(x@x + x@y + y@y)/6 + tau**2/4
        errs.append(abs(nb(x, y, tau, 16, POT_HARMONIC) - cf))
    e = max(errs)
    print(f"tau={tau}: max err = {e:.1e}")
    if e > 1e-12:
        fail = True
print()
print("RESULT:", "FAIL" if fail else "PASS")
===== END FILE =====

===== FILE: code/check_transfer.py =====
"""
check_transfer.py -- checks of transfer.py before it is used as a prediction.
(1) Coulomb: E_eig = -ln(lambda_0)/dtau against S04 Table 1 (R=80 reference grid).
(2) Oscillator: Nystrom E_eig and E_mix(M) for a Gaussian trial against the closed
    forms in transfer.osc_predictions (S03's kernel, derived independently).
(3) Grid: the hydrogen predictions used later (E_mix, r_mid) at m=12 vs m=16 and
    R=25 vs R=30.
Declared failure: (1) any |dE| > 1e-9; (2) any |dE| > 1e-9; (3) any change > 1e-7.
What this would not catch: an error in <V> shared with S04 (the slice formula).
"""
import time
import numpy as np
import transfer as T

S04 = {0.5: -0.478746265792, 0.25: -0.489649821005, 0.125: -0.495292262030,
       0.0625: -0.497972864787, 0.03125: -0.499163886400}
fail = False
print("(1) Coulomb eigenvalue energies vs S04 Table 1")
for tau, ref in S04.items():
    t0 = time.time()
    r, w, A = T.build(tau, R=25.0, panel=0.25, m=12)
    lam, _ = T.top_eig(A, 1)
    E = -np.log(lam[0])/tau
    d = E - ref
    fail |= abs(d) > 1e-9
    print(f"  tau={tau:<8} E_eig={E:.12f}  S04={ref:.12f}  diff={d:+.1e}  N={len(r)}  {time.time()-t0:.1f}s")

print("(2) Oscillator (3D, k=1): Nystrom vs closed form, trial a=0.7")
a = 0.7
for tau in (0.5, 0.125):
    r, w, A = T.build(tau, R=12.0, panel=0.25, m=12, kind="harmonic")
    uT = r*np.exp(-a*r**2/2)
    EL = 1.5*a + (1 - a**2)*r**2/2
    for M in (4, 16, 64):
        p = T.predictions(r, w, A, tau, M, uT, EL, np.arange(0, 12.25, 0.25))
        c = T.osc_predictions(tau, a, M)
        d1 = p["E_mix"] - c["E_mix"]; d2 = p["r2_mid"] - c["r2_mid"]; d3 = p["E_eig"] - c["E_eig"]
        fail |= max(abs(d1), abs(d2), abs(d3)) > 1e-9
        print(f"  tau={tau} M={M:<3} E_mix {p['E_mix']:.12f} vs {c['E_mix']:.12f} ({d1:+.1e});"
              f" r2_mid {d2:+.1e}; E_eig {p['E_eig']:.12f} vs {c['E_eig']:.12f} ({d3:+.1e})")

print("(3) Grid convergence of hydrogen predictions (alpha=0.8, T=16)")
alpha = 0.8
for tau in (0.5, 0.03125):
    M = int(round(16/tau))
    res = {}
    for name, kw in (("R25 m12", dict(R=25.0, m=12)), ("R25 m16", dict(R=25.0, m=16)),
                     ("R30 m12", dict(R=30.0, m=12))):
        r, w, A = T.build(tau, panel=0.25, **kw)
        uT = r*np.exp(-alpha*r)
        EL = -alpha**2/2 + (alpha - 1)/r
        res[name] = T.predictions(r, w, A, tau, M, uT, EL, np.arange(0, kw["R"] + 0.25, 0.25))
    for q in ("E_mix", "r_mid", "invr_mid", "E_eig"):
        b = res["R25 m12"][q]
        d = max(abs(res[k][q] - b) for k in res)
        fail |= d > 1e-7
        print(f"  tau={tau} {q:<9} {b:.10f}  max change {d:.1e}")
print("RESULT:", "FAIL" if fail else "PASS")
===== END FILE =====

===== FILE: code/check_bias_dt05.py =====
"""
check_bias_dt05.py -- is the +6e-4 offset of E1 at dtau = 1/2 and 1/4 a fluctuation?
Not pre-registered: added after E1(1/2) z = +1.27 and E1(1/4) z = +1.89 were seen.
Run: dtau = 1/2, T = 8 (M = 16), alpha = 0.8, 64 chains x 40000 measured sweeps,
new seed; compare with the deterministic prediction at the same (dtau, M).
Declared failure: |z| > 3.
"""
import numpy as np, pigs, transfer as T
res = pigs.simulate(0.5, 8.0, 0.8, nchains=64, nwarm=2000, nblocks=400, bsize=100, seed=777)
E, dE = pigs.chain_stats(res['outs'], 0)
r, w, A = T.build(0.5, R=25.0, panel=0.25, m=12)
p = T.predictions(r, w, A, 0.5, res['M'], r*np.exp(-0.8*r), -0.32 - 0.2/r, np.arange(0, 25.25, 0.25))
print(f"M={res['M']} E_mix MC = {E:.6f} +- {dE:.1e}   predicted = {p['E_mix']:.6f}   z = {(E-p['E_mix'])/dE:+.2f}")
for q, name in ((2, 'r_mid'), (3, 'invr_mid'), (1, 'r_end')):
    m, s = pigs.chain_stats(res['outs'], q)
    print(f"{name}: MC = {m:.5f} +- {s:.1e}   predicted = {p[name]:.5f}   z = {(m-p[name])/s:+.2f}")
print("blocking E:", [(L, f'{e:.2e}') for L, e in pigs.blocking_curve(res['outs'], 0)])
===== END FILE =====

===== FILE: code/check_warmup.py =====
"""
check_warmup.py -- added after analyze.out showed the middle-bead moments of
E2 (alpha=1.2, dtau=1/2) at z = -3.25, +2.78, -2.84 and of C-c (eta=0.3) at -2.3, -2.7,
all displaced toward the starting radius r ~ 1. Not pre-registered.
Test: for each run, the middle-bead <r> over the first and the second half of the
measured sweeps (chain means, independent chains), against the prediction.
A warm-up (initialisation) bias shows up as a first half farther from the prediction
than the second; an underestimated error would not depend on the half.
"""
import glob, json, os
import numpy as np
pred = json.load(open("../results/predictions.json"))
print(f"{'run':<26}{'z(r_mid) 1st half':>18}{'z(r_mid) 2nd half':>18}{'z(1/r) 1st':>12}{'z(1/r) 2nd':>12}")
for f in sorted(glob.glob("../results/raw/*.npz")):
    name = os.path.basename(f)[:-4]
    if name.startswith("Ca") or name.startswith("Cb"):
        continue
    o = np.load(f)["outs"]; nb = o.shape[1]; P = pred["runs"][name]
    out = []
    for q, key in ((2, "r_mid"), (3, "invr_mid")):
        for half in (slice(0, nb//2), slice(nb//2, nb)):
            cm = o[:, half, q].mean(axis=1)
            out.append((cm.mean() - P[key])/(cm.std(ddof=1)/np.sqrt(len(cm))))
    print(f"{name:<26}{out[0]:18.2f}{out[1]:18.2f}{out[2]:12.2f}{out[3]:12.2f}")
===== END FILE =====

===== FILE: code/check_e2_dt05.py =====
"""
check_e2_dt05.py -- added after E2 (alpha = 1.2, dtau = 1/2, T = 16) gave middle-bead
z = -3.25 (r), +2.78 (1/r), -2.84 (r^2), and check_warmup.py showed it is not a warm-up
effect. Not pre-registered. Same setting, new seed, four times the measured sweeps.
If the offset (-0.020 in <r>_mid) is real it appears here at about 6 sigma.
Declared failure: |z| > 3 for <r>_mid.
"""
import json
import numpy as np, pigs
pred = json.load(open("../results/predictions.json"))["runs"]["E2_a1.2_dt0.5"]
res = pigs.simulate(0.5, 16.0, 1.2, nchains=64, nwarm=2000, nblocks=600, bsize=100, seed=9999,
                    lseg_time=1.0)
for q, key in ((0, "E_mix"), (1, "r_end"), (2, "r_mid"), (3, "invr_mid"), (4, "r2_mid")):
    m, s = pigs.chain_stats(res["outs"], q)
    print(f"{key:<9} MC = {m:.5f} +- {s:.1e}   predicted = {pred[key]:.5f}   z = {(m-pred[key])/s:+.2f}")
print("blocking r_mid:", [(L, f"{e:.1e}") for L, e in pigs.blocking_curve(res["outs"], 2)])
===== END FILE =====

===== FILE: code/_quick.py =====
import time, numpy as np
import pigs, transfer as T
from slice_weight import POT_COULOMB, POT_HARMONIC
t0=time.time()
res = pigs.simulate(0.25, 8.0, 0.8, nchains=4, nwarm=10, nblocks=2, bsize=5, seed=7)
print("compile+tiny", time.time()-t0)
for dtau,Tt in ((0.25,8.0),(0.0625,8.0)):
    t0=time.time()
    res = pigs.simulate(dtau, Tt, 0.8, nchains=32, nwarm=300, nblocks=40, bsize=50, seed=11)
    el=time.time()-t0
    E,dE = pigs.chain_stats(res['outs'],0); rm,drm = pigs.chain_stats(res['outs'],2)
    a=res['accs'].sum(0)
    print(f"dtau={dtau} M={res['M']} l={res['lseg']} time={el:.1f}s acc_int={a[0]/a[1]:.2f} acc_end={a[2]/a[3]:.2f}")
    print("  E_mix", E, dE, " r_mid", rm, drm)
    print("  blocking E:", [(L, f"{e:.2e}") for L,e in pigs.blocking_curve(res['outs'],0)])
    r,w,A = T.build(dtau, R=25.0, panel=0.25, m=12)
    p = T.predictions(r,w,A,dtau,res['M'], r*np.exp(-0.8*r), -0.32-0.2/r, np.arange(0,25.25,0.25))
    print("  predicted E_mix", p['E_mix'], " r_mid", p['r_mid'])
# oscillator
t0=time.time()
res = pigs.simulate(0.25, 8.0, 0.7, pot=POT_HARMONIC, trial=pigs.TRIAL_GAUSS, nchains=32, nwarm=300, nblocks=40, bsize=50, seed=5)
E,dE = pigs.chain_stats(res['outs'],0); r2,dr2 = pigs.chain_stats(res['outs'],4)
c = T.osc_predictions(0.25, 0.7, res['M'])
print("osc", time.time()-t0, E, dE, c['E_mix'], " r2_mid", r2, dr2, c['r2_mid'])
===== END FILE =====

===== FILE: code/_tune.py =====
import time, numpy as np, pigs
for lt in (0.5, 1.0, 2.0, 4.0):
    t0=time.time()
    res = pigs.simulate(0.0625, 16.0, 0.8, nchains=32, nwarm=400, nblocks=40, bsize=50, seed=3, lseg_time=lt)
    el=time.time()-t0
    a=res['accs'].sum(0)
    E,dE = pigs.chain_stats(res['outs'],0); rm,drm = pigs.chain_stats(res['outs'],2)
    # per-sweep variance estimate from block of 1 stored block is not per sweep; use effective:
    print(f"lt={lt} l={res['lseg']} t={el:.1f}s acc_int={a[0]/a[1]:.2f} acc_end={a[2]/a[3]:.2f} "
          f"dE={dE:.2e} eff_E={1/(dE**2*el):.3g} drm={drm:.2e} eff_r={1/(drm**2*el):.3g}  E={E:.5f} rm={rm:.4f}")
===== END FILE =====

===== FILE: code/_proj.py =====
import numpy as np, transfer as T
for tau in (0.5, 0.125, 0.03125):
    r,w,A = T.build(tau, R=25.0, panel=0.25, m=12)
    for alpha in (0.8, 1.2):
        uT=r*np.exp(-alpha*r); EL=-alpha**2/2+(alpha-1)/r
        line=f"tau={tau} alpha={alpha}:"
        for Tt in (4,8,16,24,32):
            M=int(round(Tt/tau)); M+=M%2
            p=T.predictions(r,w,A,tau,M,uT,EL,np.arange(0,25.25,0.25))
            line+=f" T={Tt}: Emix-inf={p['E_mix']-p['E_mix_inf']:+.1e} rmid-inf={p['r_mid']-p['r_mid_inf']:+.1e};"
        print(line, f" E_mix_inf={p['E_mix_inf']:.6f} E_eig={p['E_eig']:.6f} r_mid_inf={p['r_mid_inf']:.5f} invr={p['invr_mid_inf']:.5f}")
===== END FILE =====

===== FILE: code/check_slice_weight.run1.out =====
Coulomb: |I_GL(n) - I_ref|, reference = adaptive phi quadrature (S04)
tau=0.5      typical     n=16: 1.4e-06  n=24: 3.0e-08  n=32: 1.4e-09  n=48: 2.2e-12  n=64: 1.5e-14
tau=0.5      nucleus     n=16: 1.6e-03  n=24: 5.7e-04  n=32: 4.6e-04  n=48: 2.2e-04  n=64: 6.1e-05
tau=0.5      both near   n=16: 5.9e-04  n=24: 4.2e-05  n=32: 4.9e-06  n=48: 6.0e-07  n=64: 4.2e-08
tau=0.125    typical     n=16: 5.0e-05  n=24: 4.4e-06  n=32: 6.8e-08  n=48: 4.4e-09  n=64: 1.4e-12
tau=0.125    nucleus     n=16: 8.1e-04  n=24: 2.8e-04  n=32: 2.3e-04  n=48: 1.1e-04  n=64: 3.0e-05
tau=0.125    both near   n=16: 4.3e-04  n=24: 6.8e-05  n=32: 3.5e-05  n=48: 5.8e-07  n=64: 5.5e-07
tau=0.03125  typical     n=16: 2.5e-13  n=24: 2.6e-16  n=32: 6.9e-17  n=48: 2.4e-16  n=64: 1.2e-16
tau=0.03125  nucleus     n=16: 4.0e-04  n=24: 1.4e-04  n=32: 1.2e-04  n=48: 5.4e-05  n=64: 1.5e-05
tau=0.03125  both near   n=16: 2.2e-04  n=24: 8.9e-05  n=32: 7.5e-06  n=48: 3.1e-06  n=64: 8.0e-07

Second reference (direct u-integral) vs adaptive phi quadrature, 6 pairs per tau
tau=0.5: max |I_u - I_phi| = 1.1e-16
tau=0.03125: max |I_u - I_phi| = 1.4e-17

Harmonic: |I_GL(32) - closed form|
tau=0.5: max err = 2.7e-15
tau=0.125: max err = 7.8e-16
tau=0.03125: max err = 1.4e-16

RESULT: FAIL
===== END FILE =====

===== FILE: code/check_slice_weight.out =====
Coulomb: |I_GL(n) - I_ref|, reference = adaptive phi quadrature (S04)
tau=0.5      typical     n=8: 1.3e-05  n=12: 5.0e-07  n=16: 4.2e-08  n=24: 3.5e-10
tau=0.5      nucleus     n=8: 4.0e-06  n=12: 1.3e-07  n=16: 1.5e-09  n=24: 1.9e-12
tau=0.5      both near   n=8: 2.7e-07  n=12: 5.6e-09  n=16: 1.6e-10  n=24: 2.1e-13
tau=0.125    typical     n=8: 2.3e-05  n=12: 1.5e-06  n=16: 7.7e-08  n=24: 2.3e-09
tau=0.125    nucleus     n=8: 2.3e-06  n=12: 5.7e-08  n=16: 5.2e-09  n=24: 4.0e-12
tau=0.125    both near   n=8: 1.5e-07  n=12: 3.1e-09  n=16: 8.7e-11  n=24: 1.2e-13
tau=0.03125  typical     n=8: 4.7e-13  n=12: 8.3e-15  n=16: 1.2e-16  n=24: 4.2e-17
tau=0.03125  nucleus     n=8: 3.9e-06  n=12: 3.2e-07  n=16: 2.1e-08  n=24: 1.8e-10
tau=0.03125  both near   n=8: 7.1e-08  n=12: 1.5e-09  n=16: 4.2e-11  n=24: 5.7e-14

Second reference (direct u-integral) vs adaptive phi quadrature, 6 pairs per tau
tau=0.5: max |I_u - I_phi| = 1.1e-16
tau=0.03125: max |I_u - I_phi| = 1.4e-17

Harmonic: |I_GL(16) - closed form|
tau=0.5: max err = 8.9e-16
tau=0.125: max err = 3.3e-16
tau=0.03125: max err = 4.2e-17

RESULT: PASS
===== END FILE =====

===== FILE: code/check_transfer.out =====
(1) Coulomb eigenvalue energies vs S04 Table 1
  tau=0.5      E_eig=-0.478746265752  S04=-0.478746265792  diff=+4.0e-11  N=1200  6.7s
  tau=0.25     E_eig=-0.489649821006  S04=-0.489649821005  diff=-8.5e-13  N=1200  3.3s
  tau=0.125    E_eig=-0.495292262044  S04=-0.495292262030  diff=-1.4e-11  N=1200  1.7s
  tau=0.0625   E_eig=-0.497972864777  S04=-0.497972864787  diff=+9.9e-12  N=1200  1.1s
  tau=0.03125  E_eig=-0.499163886406  S04=-0.499163886400  diff=-5.9e-12  N=1200  0.6s
(2) Oscillator (3D, k=1): Nystrom vs closed form, trial a=0.7
  tau=0.5 M=4   E_mix 1.498957036777 vs 1.498957036777 (+3.6e-15); r2_mid +2.0e-14; E_eig 1.513398510594 vs 1.513398510594 (-1.2e-14)
  tau=0.5 M=16  E_mix 1.497273490179 vs 1.497273490179 (+3.6e-15); r2_mid +2.0e-14; E_eig 1.513398510594 vs 1.513398510594 (-1.2e-14)
  tau=0.5 M=64  E_mix 1.497273481088 vs 1.497273481088 (+3.6e-15); r2_mid +2.0e-14; E_eig 1.513398510594 vs 1.513398510594 (-1.2e-14)
  tau=0.125 M=4   E_mix 1.534632023299 vs 1.534632023299 (+2.6e-14); r2_mid +1.2e-13; E_eig 1.500937521280 vs 1.500937521280 (-3.0e-13)
  tau=0.125 M=16  E_mix 1.501538307054 vs 1.501538307054 (+3.8e-14); r2_mid +2.2e-13; E_eig 1.500937521280 vs 1.500937521280 (-3.0e-13)
  tau=0.125 M=64  E_mix 1.499827797855 vs 1.499827797855 (+3.9e-14); r2_mid +2.3e-13; E_eig 1.500937521280 vs 1.500937521280 (-3.0e-13)
(3) Grid convergence of hydrogen predictions (alpha=0.8, T=16)
  tau=0.5 E_mix     -0.4956811377  max change 4.1e-10
  tau=0.5 r_mid     1.5707468898  max change 1.9e-10
  tau=0.5 invr_mid  0.9517702904  max change 5.3e-09
  tau=0.5 E_eig     -0.4787462658  max change 5.4e-11
  tau=0.03125 E_mix     -0.4997754769  max change 1.3e-11
  tau=0.03125 r_mid     1.5126513037  max change 2.6e-11
  tau=0.03125 invr_mid  0.9937848026  max change 1.7e-10
  tau=0.03125 E_eig     -0.4991638864  max change 8.6e-12
RESULT: PASS
===== END FILE =====

===== FILE: code/radial_solver.out =====
N       E_1s               <r>              <1/r>            <r^2>
2000    -0.499950009998  1.500100009994  0.999800059980  3.000400000000
4000    -0.499987500624  1.500025000625  0.999950003749  3.000100000001
8000    -0.499996875038  1.500006250035  0.999987500237  3.000024999983
16000   -0.499999218749  1.500001562491  0.999996875022  3.000006249956
Richardson E    : level1 -0.499999999986  level2 -0.499999999995  (change 3.1e-12)
Richardson r    : level1 1.499999999977  level2 1.499999999986  (change -8.1e-12)
Richardson invr : level1 0.999999999950  level2 1.000000000009  (change 5.6e-12)
Richardson r2   : level1 2.999999999947  level2 2.999999999945  (change -3.1e-11)

Comparison with the exact 1s values (used only here):
  E     -0.499999999995  exact -0.5  diff +4.8e-12
  r     1.499999999986  exact 1.5  diff -1.4e-11
  invr  1.000000000009  exact 1.0  diff +8.8e-12
  r2    2.999999999945  exact 3.0  diff -5.5e-11
  bin probabilities: max |P_solver - P_exact| = 2.1e-12 over 40 bins
RESULT: PASS
===== END FILE =====

===== FILE: code/predict_all.run1.out =====
Ca_osc_dt0.5               E_mix=1.49727349
Ca_osc_dt0.125             E_mix=1.49982780
Cb_exact_dt0.125           E_mix=-0.50000000
Cc_prim_eta0.3             E_mix=-0.49316213
Cc_prim_eta0.1             E_mix=-0.51030209
E1_a0.8_dt0.5              E_mix=-0.49568114
E1_a0.8_dt0.25             E_mix=-0.49774925
E1_a0.8_dt0.125            E_mix=-0.49891280
E1_a0.8_dt0.0625           E_mix=-0.49950126
E1_a0.8_dt0.03125          E_mix=-0.49977548
E2_a1.2_dt0.5              E_mix=-0.50463315
E2_a1.2_dt0.25             E_mix=-0.50246217
E2_a1.2_dt0.125            E_mix=-0.50119661
E2_a1.2_dt0.0625           E_mix=-0.50053962
P_a0.8_dt0.125_T8          E_mix=-0.49844861
P_a0.8_dt0.125_T32         E_mix=-0.49893457
R_a0.8_dt0.25_T32          E_mix=-0.49777138
R_a0.8_dt0.125_T32         E_mix=-0.49893457
R_a0.8_dt0.0625_T32        E_mix=-0.49952286

Primitive weight with cutoff, dtau = 1/4: E_eig(eta) = -ln(lambda_0)/dtau
  eta       E_eig(m=12)        E_eig(m=24)        diff      eta*E_eig
  0.3           -0.4709914279      -0.4709033444 +8.8e-05  -0.1413
  0.1           -0.5274189818      -0.5274424716 -2.3e-05  -0.0527
  0.03          -1.1391097398      -1.1370790591 +2.0e-03  -0.0342
  0.01         -48.2826771699     -48.2953574617 -1.3e-02  -0.4828
  0.003       -266.7184485088    -266.7604944878 -4.2e-02  -0.8002
  0.001       -920.0685254653    -920.1131687391 -4.5e-02  -0.9201

Kole-De Raedt Table II comparison (Kole-De Raedt slice weight, D = 1/2):
  tau      E_eig = -ln(l0)/tau     E_eig + 1/2     E_td = -d ln(l0)/dtau   E_td + 1/2
  0.05     -0.4984693157       +1.53e-03       -0.4965279356        +3.47e-03
  0.025    -0.4993760172       +6.24e-04       -0.4985530967        +1.45e-03

written ../results/predictions.json
===== END FILE =====

===== FILE: code/predict_all.out =====
Ca_osc_dt0.5               E_mix=1.49727349
Ca_osc_dt0.125             E_mix=1.49982780
Cb_exact_dt0.125           E_mix=-0.50000000
Cc_prim_eta0.3             E_mix=-0.49314455
Cc_prim_eta0.1             E_mix=-0.51030406
E1_a0.8_dt0.5              E_mix=-0.49568114
E1_a0.8_dt0.25             E_mix=-0.49774925
E1_a0.8_dt0.125            E_mix=-0.49891280
E1_a0.8_dt0.0625           E_mix=-0.49950126
E1_a0.8_dt0.03125          E_mix=-0.49977548
E2_a1.2_dt0.5              E_mix=-0.50463315
E2_a1.2_dt0.25             E_mix=-0.50246217
E2_a1.2_dt0.125            E_mix=-0.50119661
E2_a1.2_dt0.0625           E_mix=-0.50053962
P_a0.8_dt0.125_T8          E_mix=-0.49844861
P_a0.8_dt0.125_T32         E_mix=-0.49893457
R_a0.8_dt0.25_T32          E_mix=-0.49777138
R_a0.8_dt0.125_T32         E_mix=-0.49893457
R_a0.8_dt0.0625_T32        E_mix=-0.49952286

Primitive weight with cutoff, dtau = 1/4: E_eig(eta) = -ln(lambda_0)/dtau
  eta       E_eig(m=12)        E_eig(m=24)        diff      eta*E_eig
  0.3           -0.4709175278      -0.4709175278 +7.8e-16  -0.1413
  0.1           -0.5274265854      -0.5274265854 +7.8e-16  -0.0527
  0.03          -1.1372170627      -1.1372170627 -1.7e-13  -0.0341
  0.01         -48.2964253819     -48.2964254090 -2.7e-08  -0.4830
  0.003       -266.7920826083    -266.7922463166 -1.6e-04  -0.8004
  0.001       -920.1755671325    -920.1755672294 -9.7e-08  -0.9202

Kole-De Raedt Table II comparison (Kole-De Raedt slice weight, D = 1/2):
  tau      E_eig = -ln(l0)/tau     E_eig + 1/2     E_td = -d ln(l0)/dtau   E_td + 1/2
  0.05     -0.4984693157       +1.53e-03       -0.4965279356        +3.47e-03
  0.025    -0.4993760172       +6.24e-04       -0.4985530967        +1.45e-03

written ../results/predictions.json
===== END FILE =====

===== FILE: code/predict_curves.out =====
dtau=0.500000 E_eig=-0.478746266 E_mix(0.8)=-0.495703967 E_mix(1.2)=-0.504646666 <r>=1.5604607 <1/r>=0.9555663
dtau=0.353553 E_eig=-0.485028195 E_mix(0.8)=-0.496870669 E_mix(1.2)=-0.503431086 <r>=1.5427506 <1/r>=0.9673779
dtau=0.250000 E_eig=-0.489649821 E_mix(0.8)=-0.497771439 E_mix(1.2)=-0.502473105 <r>=1.5296790 <1/r>=0.9765989
dtau=0.176777 E_eig=-0.492965888 E_mix(0.8)=-0.498444980 E_mix(1.2)=-0.501744208 <r>=1.5202612 <1/r>=0.9835645
dtau=0.125000 E_eig=-0.495292262 E_mix(0.8)=-0.498934620 E_mix(1.2)=-0.501206385 <r>=1.5136223 <1/r>=0.9886745
dtau=0.088388 E_eig=-0.496892009 E_mix(0.8)=-0.499281885 E_mix(1.2)=-0.500820036 <r>=1.5090334 <1/r>=0.9923275
dtau=0.062500 E_eig=-0.497972865 E_mix(0.8)=-0.499522909 E_mix(1.2)=-0.500548897 <r>=1.5059166 <1/r>=0.9948803
dtau=0.044194 E_eig=-0.498691933 E_mix(0.8)=-0.499687070 E_mix(1.2)=-0.500362433 <r>=1.5038325 <1/r>=0.9966291
dtau=0.031250 E_eig=-0.499163886 E_mix(0.8)=-0.499797057 E_mix(1.2)=-0.500236444 <r>=1.5024582 <1/r>=0.9978067
===== END FILE =====

===== FILE: code/check_bias_dt05.out =====
M=16 E_mix MC = -0.495101 +- 2.8e-04   predicted = -0.495250   z = +0.53
r_mid: MC = 1.61450 +- 5.2e-03   predicted = 1.61142   z = +0.60
invr_mid: MC = 0.93342 +- 2.0e-03   predicted = 0.93599   z = -1.29
r_end: MC = 1.71056 +- 3.1e-03   predicted = 1.70932   z = +0.40
blocking E: [(1, '2.27e-04'), (2, '2.40e-04'), (4, '2.49e-04'), (8, '2.55e-04'), (16, '2.57e-04'), (32, '2.60e-04')]
===== END FILE =====

===== FILE: code/check_warmup.out =====
run                        z(r_mid) 1st half z(r_mid) 2nd half  z(1/r) 1st  z(1/r) 2nd
Cc_prim_eta0.1                         -0.43              0.39        0.48       -1.04
Cc_prim_eta0.3                         -1.17             -1.78        1.48        0.89
E1_a0.8_dt0.03125                      -1.15             -0.30        1.03       -0.76
E1_a0.8_dt0.0625                        0.16             -1.44       -1.20        1.81
E1_a0.8_dt0.125                        -0.48              0.48        0.14        0.32
E1_a0.8_dt0.25                          0.66             -0.87       -0.18        0.86
E1_a0.8_dt0.5                           0.64             -0.14       -0.63        0.30
E2_a1.2_dt0.0625                        0.09             -1.17       -0.52        1.08
E2_a1.2_dt0.125                        -0.34             -0.29        0.67       -0.47
E2_a1.2_dt0.25                         -1.07             -1.43        0.83        1.43
E2_a1.2_dt0.5                          -1.35             -3.55        1.02        3.23
P_a0.8_dt0.125_T32                      1.60              0.18       -0.84       -0.82
P_a0.8_dt0.125_T8                       0.74             -0.05       -1.43        0.58
R_a0.8_dt0.0625_T32                    -1.43              0.90       -0.20       -0.81
R_a0.8_dt0.125_T32                      1.07             -0.76       -0.91        0.31
R_a0.8_dt0.25_T32                      -0.24              0.17        1.10        0.57
===== END FILE =====

===== FILE: code/check_e2_dt05.out =====
E_mix     MC = -0.50485 +- 2.4e-04   predicted = -0.50463   z = -0.88
r_end     MC = 1.39103 +- 1.3e-03   predicted = 1.38923   z = +1.41
r_mid     MC = 1.54847 +- 3.4e-03   predicted = 1.55102   z = -0.76
invr_mid  MC = 0.96101 +- 1.8e-03   predicted = 0.95918   z = +1.02
r2_mid    MC = 3.17039 +- 1.6e-02   predicted = 3.18438   z = -0.85
blocking r_mid: [(1, '2.6e-03'), (2, '2.9e-03'), (4, '3.1e-03'), (8, '3.3e-03'), (16, '3.4e-03'), (32, '3.5e-03'), (64, '3.5e-03')]
===== END FILE =====

===== FILE: code/_quick.out =====
compile+tiny 0.16395163536071777
dtau=0.25 M=32 l=2 time=3.8s acc_int=0.95 acc_end=0.68
  E_mix -0.501487304301765 0.00199184031242914  r_mid 1.478369969580056 0.038606825188327
  blocking E: [(1, '1.42e-03'), (2, '1.58e-03'), (4, '1.81e-03')]
  predicted E_mix -0.49729612348554036  r_mid 1.5827873719924614
dtau=0.0625 M=128 l=8 time=11.8s acc_int=0.94 acc_end=0.68
  E_mix -0.495716902500818 0.0023330450852014155  r_mid 1.5896741445337093 0.05811968475369239
  blocking E: [(1, '1.35e-03'), (2, '1.53e-03'), (4, '1.75e-03')]
  predicted E_mix -0.499031769915725  r_mid 1.5604950605353332
osc 1.0421037673950195 1.496908171440257 0.0017063596933908865 1.4993126187812047  r2_mid 1.4967900538316692 0.018736067786739655 1.4962836489592886
===== END FILE =====

===== FILE: code/_tune.out =====
lt=0.5 l=8 t=23.8s acc_int=0.94 acc_end=0.68 dE=2.13e-03 eff_E=9.22e+03 drm=5.04e-02 eff_r=16.5  E=-0.49676 rm=1.5199
lt=1.0 l=16 t=24.0s acc_int=0.87 acc_end=0.54 dE=1.16e-03 eff_E=3.11e+04 drm=2.31e-02 eff_r=78.1  E=-0.49877 rm=1.5096
lt=2.0 l=32 t=26.1s acc_int=0.73 acc_end=0.38 dE=1.53e-03 eff_E=1.64e+04 drm=1.31e-02 eff_r=222  E=-0.49867 rm=1.5151
lt=4.0 l=64 t=30.1s acc_int=0.50 acc_end=0.20 dE=2.50e-03 eff_E=5.33e+03 drm=7.09e-03 eff_r=661  E=-0.49742 rm=1.4997
===== END FILE =====

===== FILE: code/_proj.out =====
tau=0.5 alpha=0.8: T=4: Emix-inf=+2.2e-03 rmid-inf=+1.2e-01; T=8: Emix-inf=+4.5e-04 rmid-inf=+5.1e-02; T=16: Emix-inf=+2.3e-05 rmid-inf=+1.0e-02; T=24: Emix-inf=+1.2e-06 rmid-inf=+2.3e-03; T=32: Emix-inf=+7.0e-08 rmid-inf=+5.2e-04;  E_mix_inf=-0.495704 E_eig=-0.478746 r_mid_inf=1.56046 invr=0.95557
tau=0.5 alpha=1.2: T=4: Emix-inf=+1.7e-03 rmid-inf=-1.1e-01; T=8: Emix-inf=+3.0e-04 rmid-inf=-4.6e-02; T=16: Emix-inf=+1.4e-05 rmid-inf=-9.4e-03; T=24: Emix-inf=+7.1e-07 rmid-inf=-2.1e-03; T=32: Emix-inf=+4.0e-08 rmid-inf=-4.7e-04;  E_mix_inf=-0.504647 E_eig=-0.478746 r_mid_inf=1.56046 invr=0.95557
tau=0.125 alpha=0.8: T=4: Emix-inf=+2.5e-03 rmid-inf=+1.3e-01; T=8: Emix-inf=+4.9e-04 rmid-inf=+5.4e-02; T=16: Emix-inf=+2.2e-05 rmid-inf=+1.0e-02; T=24: Emix-inf=+1.1e-06 rmid-inf=+2.1e-03; T=32: Emix-inf=+5.3e-08 rmid-inf=+4.6e-04;  E_mix_inf=-0.498935 E_eig=-0.495292 r_mid_inf=1.51362 invr=0.98867
tau=0.125 alpha=1.2: T=4: Emix-inf=+1.4e-03 rmid-inf=-8.9e-02; T=8: Emix-inf=+2.4e-04 rmid-inf=-3.7e-02; T=16: Emix-inf=+9.8e-06 rmid-inf=-7.1e-03; T=24: Emix-inf=+4.6e-07 rmid-inf=-1.5e-03; T=32: Emix-inf=+2.3e-08 rmid-inf=-3.2e-04;  E_mix_inf=-0.501206 E_eig=-0.495292 r_mid_inf=1.51362 invr=0.98867
tau=0.03125 alpha=0.8: T=4: Emix-inf=+2.6e-03 rmid-inf=+1.4e-01; T=8: Emix-inf=+4.9e-04 rmid-inf=+5.5e-02; T=16: Emix-inf=+2.2e-05 rmid-inf=+1.0e-02; T=24: Emix-inf=+1.0e-06 rmid-inf=+2.1e-03; T=32: Emix-inf=+5.0e-08 rmid-inf=+4.4e-04;  E_mix_inf=-0.499797 E_eig=-0.499164 r_mid_inf=1.50246 invr=0.99781
tau=0.03125 alpha=1.2: T=4: Emix-inf=+1.4e-03 rmid-inf=-8.5e-02; T=8: Emix-inf=+2.3e-04 rmid-inf=-3.5e-02; T=16: Emix-inf=+9.1e-06 rmid-inf=-6.7e-03; T=24: Emix-inf=+4.2e-07 rmid-inf=-1.4e-03; T=32: Emix-inf=+2.0e-08 rmid-inf=-2.9e-04;  E_mix_inf=-0.500236 E_eig=-0.499164 r_mid_inf=1.50246 invr=0.99781
===== END FILE =====

===== FILE: results/run_all.log =====
Ca_osc_dt0.5               M=16    l=2        1.5s acc_int=0.87 acc_end=0.43 E_mix=1.495795+-1.1e-03 r_mid=1.1224+-2.7e-03
Ca_osc_dt0.125             M=64    l=8        5.0s acc_int=0.84 acc_end=0.43 E_mix=1.500875+-1.2e-03 r_mid=1.1295+-3.1e-03
Cb_exact_dt0.125           M=64    l=8        1.1s acc_int=0.87 acc_end=0.48 E_mix=-0.500000+-0.0e+00 r_mid=1.4570+-3.5e-02
Cc_prim_eta0.3             M=32    l=4        0.3s acc_int=0.89 acc_end=0.56 E_mix=-0.494836+-1.3e-03 r_mid=1.5910+-2.0e-02
Cc_prim_eta0.1             M=32    l=4        0.3s acc_int=0.85 acc_end=0.54 E_mix=-0.511173+-2.4e-03 r_mid=1.4744+-2.5e-02
E1_a0.8_dt0.5              M=32    l=2       67.3s acc_int=0.91 acc_end=0.56 E_mix=-0.495070+-4.8e-04 r_mid=1.5737+-7.6e-03
E1_a0.8_dt0.25             M=64    l=4      152.5s acc_int=0.88 acc_end=0.55 E_mix=-0.496993+-4.0e-04 r_mid=1.5384+-6.0e-03
E1_a0.8_dt0.125            M=128   l=8      280.1s acc_int=0.87 acc_end=0.55 E_mix=-0.498775+-4.0e-04 r_mid=1.5240+-5.7e-03
E1_a0.8_dt0.0625           M=256   l=16     336.5s acc_int=0.87 acc_end=0.55 E_mix=-0.499664+-4.6e-04 r_mid=1.5110+-6.3e-03
E1_a0.8_dt0.03125          M=512   l=32     591.0s acc_int=0.87 acc_end=0.55 E_mix=-0.500465+-4.8e-04 r_mid=1.5066+-6.0e-03
E2_a1.2_dt0.5              M=32    l=2       61.3s acc_int=0.90 acc_end=0.43 E_mix=-0.504795+-5.3e-04 r_mid=1.5309+-6.2e-03
E2_a1.2_dt0.25             M=64    l=4      111.6s acc_int=0.88 acc_end=0.43 E_mix=-0.503050+-5.4e-04 r_mid=1.5121+-6.2e-03
E2_a1.2_dt0.125            M=128   l=8      191.4s acc_int=0.87 acc_end=0.42 E_mix=-0.501506+-5.3e-04 r_mid=1.5040+-5.6e-03
E2_a1.2_dt0.0625           M=256   l=16     332.1s acc_int=0.86 acc_end=0.42 E_mix=-0.500460+-6.4e-04 r_mid=1.4950+-4.9e-03
P_a0.8_dt0.125_T8          M=64    l=8      101.6s acc_int=0.88 acc_end=0.55 E_mix=-0.498199+-4.2e-04 r_mid=1.5703+-6.4e-03
P_a0.8_dt0.125_T32         M=256   l=8      352.7s acc_int=0.87 acc_end=0.55 E_mix=-0.498646+-3.1e-04 r_mid=1.5216+-6.7e-03
R_a0.8_dt0.25_T32          M=128   l=16     149.3s acc_int=0.51 acc_end=0.21 E_mix=-0.497809+-9.7e-04 r_mid=1.5299+-3.1e-03
R_a0.8_dt0.125_T32         M=256   l=32     257.4s acc_int=0.50 acc_end=0.20 E_mix=-0.500628+-1.0e-03 r_mid=1.5145+-2.9e-03
R_a0.8_dt0.0625_T32        M=512   l=64     463.4s acc_int=0.49 acc_end=0.20 E_mix=-0.500342+-1.1e-03 r_mid=1.5050+-2.9e-03
done
===== END FILE =====

===== FILE: results/analyze.out =====
matplotlib 3.11.2

=== 1. Monte Carlo vs deterministic prediction (same dtau, M, trial) ===
run                       quantity              MC       err     predicted       z
Ca_osc_dt0.125            E_mix           1.500875   1.2e-03      1.499828    0.88
Ca_osc_dt0.125            r2_mid          1.502175   7.9e-03      1.499201    0.38
Ca_osc_dt0.5              E_mix           1.495795   1.1e-03      1.497273   -1.38
Ca_osc_dt0.5              r2_mid          1.483076   7.0e-03      1.484781   -0.24
Cb_exact_dt0.125          E_mix          -0.500000   0.0e+00     -0.500000    0.00
Cc_prim_eta0.1            E_mix          -0.511173   2.4e-03     -0.510304   -0.36
Cc_prim_eta0.1            r_end           1.632984   1.3e-02      1.630177    0.21
Cc_prim_eta0.1            r_mid           1.474371   2.5e-02      1.476456   -0.08
Cc_prim_eta0.1            invr_mid        1.127755   2.0e-02      1.133555   -0.29
Cc_prim_eta0.1            r2_mid          2.995030   1.3e-01      3.004805   -0.08
Cc_prim_eta0.3            E_mix          -0.494836   1.3e-03     -0.493145   -1.29
Cc_prim_eta0.3            r_end           1.701694   1.3e-02      1.725482   -1.81
Cc_prim_eta0.3            r_mid           1.591012   2.0e-02      1.637539   -2.29
Cc_prim_eta0.3            invr_mid        0.933542   9.5e-03      0.915863    1.86
Cc_prim_eta0.3            r2_mid          3.338105   9.6e-02      3.595916   -2.67
E1_a0.8_dt0.03125         E_mix          -0.500465   4.8e-04     -0.499775   -1.44
E1_a0.8_dt0.03125         r_end           1.664003   3.7e-03      1.668450   -1.19
E1_a0.8_dt0.03125         r_mid           1.506588   6.0e-03      1.512651   -1.01
E1_a0.8_dt0.03125         invr_mid        0.994406   2.6e-03      0.993785    0.24
E1_a0.8_dt0.03125         r2_mid          3.025478   3.1e-02      3.061391   -1.17
E1_a0.8_dt0.0625          E_mix          -0.499664   4.6e-04     -0.499501   -0.36
E1_a0.8_dt0.0625          r_end           1.667830   3.5e-03      1.670463   -0.76
E1_a0.8_dt0.0625          r_mid           1.511041   6.3e-03      1.516120   -0.81
E1_a0.8_dt0.0625          invr_mid        0.991973   3.0e-03      0.990873    0.37
E1_a0.8_dt0.0625          r2_mid          3.040748   2.9e-02      3.074402   -1.14
E1_a0.8_dt0.125           E_mix          -0.498775   4.0e-04     -0.498913    0.35
E1_a0.8_dt0.125           r_end           1.674368   2.8e-03      1.674959   -0.21
E1_a0.8_dt0.125           r_mid           1.524014   5.7e-03      1.523847    0.03
E1_a0.8_dt0.125           invr_mid        0.985779   2.9e-03      0.984697    0.37
E1_a0.8_dt0.125           r2_mid          3.103909   3.2e-02      3.103645    0.01
E1_a0.8_dt0.25            E_mix          -0.496993   4.0e-04     -0.497749    1.89
E1_a0.8_dt0.25            r_end           1.688212   3.6e-03      1.684346    1.08
E1_a0.8_dt0.25            r_mid           1.538422   6.0e-03      1.539941   -0.25
E1_a0.8_dt0.25            invr_mid        0.974404   3.2e-03      0.972682    0.54
E1_a0.8_dt0.25            r2_mid          3.160486   3.2e-02      3.165475   -0.16
E1_a0.8_dt0.5             E_mix          -0.495070   4.8e-04     -0.495681    1.26
E1_a0.8_dt0.5             r_end           1.711271   4.7e-03      1.702336    1.91
E1_a0.8_dt0.5             r_mid           1.573736   7.6e-03      1.570747    0.39
E1_a0.8_dt0.5             invr_mid        0.950600   3.8e-03      0.951770   -0.31
E1_a0.8_dt0.5             r2_mid          3.299964   3.8e-02      3.286933    0.34
E2_a1.2_dt0.0625          E_mix          -0.500460   6.4e-04     -0.500540    0.13
E2_a1.2_dt0.0625          r_end           1.366392   2.2e-03      1.366128    0.12
E2_a1.2_dt0.0625          r_mid           1.495029   4.9e-03      1.499119   -0.84
E2_a1.2_dt0.0625          invr_mid        0.999153   3.1e-03      0.997643    0.48
E2_a1.2_dt0.0625          r2_mid          2.967753   2.4e-02      2.987937   -0.85
E2_a1.2_dt0.125           E_mix          -0.501506   5.3e-04     -0.501197   -0.58
E2_a1.2_dt0.125           r_end           1.371076   2.2e-03      1.369466    0.73
E2_a1.2_dt0.125           r_mid           1.503963   5.6e-03      1.506497   -0.45
E2_a1.2_dt0.125           invr_mid        0.992226   2.9e-03      0.991544    0.23
E2_a1.2_dt0.125           r2_mid          3.003471   2.8e-02      3.015120   -0.41
E2_a1.2_dt0.25            E_mix          -0.503050   5.4e-04     -0.502462   -1.08
E2_a1.2_dt0.25            r_end           1.378601   2.4e-03      1.376341    0.95
E2_a1.2_dt0.25            r_mid           1.512096   6.2e-03      1.521823   -1.57
E2_a1.2_dt0.25            invr_mid        0.984475   3.3e-03      0.979707    1.43
E2_a1.2_dt0.25            r2_mid          3.025359   2.9e-02      3.072424   -1.64
E2_a1.2_dt0.5             E_mix          -0.504795   5.3e-04     -0.504633   -0.30
E2_a1.2_dt0.5             r_end           1.385449   2.7e-03      1.389232   -1.40
E2_a1.2_dt0.5             r_mid           1.530854   6.2e-03      1.551024   -3.25
E2_a1.2_dt0.5             invr_mid        0.969080   3.6e-03      0.959184    2.78
E2_a1.2_dt0.5             r2_mid          3.095174   3.1e-02      3.184377   -2.84
P_a0.8_dt0.125_T32        E_mix          -0.498646   3.1e-04     -0.498935    0.95
P_a0.8_dt0.125_T32        r_end           1.673717   2.9e-03      1.674597   -0.31
P_a0.8_dt0.125_T32        r_mid           1.521578   6.7e-03      1.514080    1.12
P_a0.8_dt0.125_T32        invr_mid        0.984940   3.1e-03      0.988502   -1.14
P_a0.8_dt0.125_T32        r2_mid          3.088422   3.5e-02      3.053317    1.00
P_a0.8_dt0.125_T8         E_mix          -0.498199   4.2e-04     -0.498449    0.59
P_a0.8_dt0.125_T8         r_end           1.682144   4.0e-03      1.682299   -0.04
P_a0.8_dt0.125_T8         r_mid           1.570327   6.4e-03      1.567738    0.41
P_a0.8_dt0.125_T8         invr_mid        0.965384   2.8e-03      0.966823   -0.51
P_a0.8_dt0.125_T8         r2_mid          3.327041   3.5e-02      3.323513    0.10
R_a0.8_dt0.0625_T32       E_mix          -0.500342   1.1e-03     -0.499523   -0.77
R_a0.8_dt0.0625_T32       r_end           1.669264   3.2e-03      1.670105   -0.27
R_a0.8_dt0.0625_T32       r_mid           1.505002   2.9e-03      1.506365   -0.46
R_a0.8_dt0.0625_T32       invr_mid        0.992315   3.4e-03      0.994710   -0.71
R_a0.8_dt0.0625_T32       r2_mid          3.014005   1.2e-02      3.024317   -0.85
R_a0.8_dt0.125_T32        E_mix          -0.500628   1.0e-03     -0.498935   -1.65
R_a0.8_dt0.125_T32        r_end           1.672041   3.6e-03      1.674597   -0.72
R_a0.8_dt0.125_T32        r_mid           1.514505   2.9e-03      1.514080    0.15
R_a0.8_dt0.125_T32        invr_mid        0.986771   4.2e-03      0.988502   -0.42
R_a0.8_dt0.125_T32        r2_mid          3.050729   1.2e-02      3.053317   -0.21
R_a0.8_dt0.25_T32         E_mix          -0.497809   9.7e-04     -0.497771   -0.04
R_a0.8_dt0.25_T32         r_end           1.682567   3.5e-03      1.683973   -0.40
R_a0.8_dt0.25_T32         r_mid           1.529948   3.1e-03      1.530158   -0.07
R_a0.8_dt0.25_T32         invr_mid        0.980112   3.3e-03      0.976422    1.10
R_a0.8_dt0.25_T32         r2_mid          3.119681   1.3e-02      3.114684    0.38

Energy averages: chi2 = 18.15 for 18 runs, p = 0.446; max |z| = 1.89
All averages: 84 comparisons, max |z| = 3.25, |z| > 2: 5, |z| > 3: 1
C-b exact trial: max |block mean of E_L + 1/2| = 0.0e+00

=== 2. Middle-bead radial histograms vs predicted bin probabilities ===
E1_a0.8_dt0.03125          pre-registered test: chi2/dof = 34.0/32, p = 0.373; tail merged: chi2/dof = 12.6/21, p = 0.922; vs exact 4r^2e^-2r (tail merged): chi2/dof = 19.5/21, p = 0.55
E1_a0.8_dt0.0625           pre-registered test: chi2/dof = 257.8/32, p = 0.000; tail merged: chi2/dof = 22.1/21, p = 0.395; vs exact 4r^2e^-2r (tail merged): chi2/dof = 58.6/21, p = 2.1e-05
E1_a0.8_dt0.125            pre-registered test: chi2/dof = 18.0/33, p = 0.984; tail merged: chi2/dof = 15.9/21, p = 0.774; vs exact 4r^2e^-2r (tail merged): chi2/dof = 187.0/21, p = 1.3e-28
E1_a0.8_dt0.25             pre-registered test: chi2/dof = 15.8/33, p = 0.995; tail merged: chi2/dof = 12.6/21, p = 0.923; vs exact 4r^2e^-2r (tail merged): chi2/dof = 445.8/21, p = 2.9e-81
E1_a0.8_dt0.5              pre-registered test: chi2/dof = 64.1/33, p = 0.001; tail merged: chi2/dof = 7.4/21, p = 0.997; vs exact 4r^2e^-2r (tail merged): chi2/dof = 1011.5/21, p = 9.8e-201
R_a0.8_dt0.0625_T32        pre-registered test: chi2/dof = 23.4/30, p = 0.800; tail merged: chi2/dof = 10.7/20, p = 0.953; vs exact 4r^2e^-2r (tail merged): chi2/dof = 19.5/20, p = 0.49
R_a0.8_dt0.125_T32         pre-registered test: chi2/dof = 30.8/30, p = 0.424; tail merged: chi2/dof = 17.6/20, p = 0.616; vs exact 4r^2e^-2r (tail merged): chi2/dof = 86.8/20, p = 2.7e-10
R_a0.8_dt0.25_T32          pre-registered test: chi2/dof = 33.5/31, p = 0.349; tail merged: chi2/dof = 19.3/20, p = 0.499; vs exact 4r^2e^-2r (tail merged): chi2/dof = 317.5/20, p = 2.2e-55

=== 3. Extrapolation of E_mix(dtau) ===
alpha=0.8: dtau = [0.5, 0.25, 0.125, 0.0625, 0.03125]
  p=1     E0 = -0.500319 +- 3.1e-04  chi2/dof = 3.46/3  p = 0.33  drop-largest change = -4.3e-04  rejected
  p=1,2   E0 = -0.500988 +- 4.8e-04  chi2/dof = 0.13/2  p = 0.94  drop-largest change = -1.6e-05  ACCEPTED
  p free  E0 = -0.502441 +- 2.3e-03  chi2/dof = 0.26/2  p = 0.88  drop-largest change = +1.0e-03 p=0.48+-0.27  ACCEPTED
  [model check] same fit on the deterministic E_mix at these points: E0 = -0.500017
  [model check] same fit on the deterministic E_mix at these points: E0 = -0.500101
  [model check] same fit on the deterministic E_mix at these points: E0 = -0.500158
alpha=1.2: dtau = [0.5, 0.25, 0.125, 0.0625]
  p=1     E0 = -0.500274 +- 5.0e-04  chi2/dof = 1.14/2  p = 0.57  drop-largest change = +5.6e-04  rejected
  p=1,2   E0 = -0.499384 +- 9.7e-04  chi2/dof = 0.01/1  p = 0.93  drop-largest change = +1.5e-04  ACCEPTED
  p free  E0 = -0.496104 +- 1.1e-02  chi2/dof = 0.02/1  p = 0.88  drop-largest change = -2.2e-03 p=0.34+-0.57  ACCEPTED
  [model check] same fit on the deterministic E_mix at these points: E0 = -0.500039
  [model check] same fit on the deterministic E_mix at these points: E0 = -0.499837
  [model check] same fit on the deterministic E_mix at these points: E0 = -0.499638

=== 4. E_1s and error budget (alpha = 0.8, central model p=1,2) ===
  stat    4.8e-04
  extrap  1.5e-03
  proj    2.3e-05
  quad    1.0e-06
  trial   1.6e-03
  total   2.2e-03
  E_1s = -0.50099 +- 0.00222   (E_1s + 1/2 = -9.9e-04 = -0.45 sigma)
  E1 vs E2 (p=1,2 fits): difference -1.6e-03, combined sigma 1.1e-03, ratio -1.48

=== 4b. Secondary (not pre-registered): E1 and E2 jointly, common E0, p=1,2 each ===
  E0 = -0.500675 +- 4.3e-04  chi2/dof = 2.33/4  p = 0.68

=== 5. Pure (middle-bead) moments, radial runs (T = 32) ===
  r_mid     1.5299+-3.1e-03  1.5145+-2.9e-03  1.5050+-2.9e-03   linear extrapolation: 1.4973 +- 3.6e-03 (exact 1.5, chi2/dof 0.1/1)
  invr_mid  0.9801+-3.3e-03  0.9868+-4.2e-03  0.9923+-3.4e-03   linear extrapolation: 0.9958 +- 4.3e-03 (exact 1.0, chi2/dof 0.1/1)
  r2_mid    3.1197+-1.3e-02  3.0507+-1.2e-02  3.0140+-1.2e-02   linear extrapolation: 2.9795 +- 1.5e-02 (exact 3.0, chi2/dof 0.0/1)
  r_end     1.6826+-3.5e-03  1.6720+-3.6e-03  1.6693+-3.2e-03   (mixed estimator, NOT <r>)
  virial energy -<1/r>_mid/2: -0.4901  -0.4934  -0.4962

=== 5b. Blocking plateau vs chain-mean error (energy), production runs ===
  E1_a0.8_dt0.03125          chain-mean error 4.80e-04  blocking plateau 4.52e-04  ratio 0.94
  E1_a0.8_dt0.0625           chain-mean error 4.55e-04  blocking plateau 4.07e-04  ratio 0.89
  E1_a0.8_dt0.125            chain-mean error 4.00e-04  blocking plateau 3.85e-04  ratio 0.96
  E1_a0.8_dt0.25             chain-mean error 4.00e-04  blocking plateau 3.93e-04  ratio 0.98
  E1_a0.8_dt0.5              chain-mean error 4.84e-04  blocking plateau 4.34e-04  ratio 0.90
  E2_a1.2_dt0.0625           chain-mean error 6.35e-04  blocking plateau 5.57e-04  ratio 0.88
  E2_a1.2_dt0.125            chain-mean error 5.29e-04  blocking plateau 5.62e-04  ratio 1.06
  E2_a1.2_dt0.25             chain-mean error 5.41e-04  blocking plateau 4.99e-04  ratio 0.92
  E2_a1.2_dt0.5              chain-mean error 5.34e-04  blocking plateau 4.95e-04  ratio 0.93
  P_a0.8_dt0.125_T32         chain-mean error 3.05e-04  blocking plateau 3.79e-04  ratio 1.24
  P_a0.8_dt0.125_T8          chain-mean error 4.20e-04  blocking plateau 4.38e-04  ratio 1.04
  R_a0.8_dt0.0625_T32        chain-mean error 1.06e-03  blocking plateau 1.05e-03  ratio 0.98
  R_a0.8_dt0.125_T32         chain-mean error 1.03e-03  blocking plateau 9.90e-04  ratio 0.96
  R_a0.8_dt0.25_T32          chain-mean error 9.74e-04  blocking plateau 9.19e-04  ratio 0.94

=== 6. Other numbers ===
  Ca_osc_dt0.125             M=64    l=8    chains=32  acc_int=0.84 acc_end=0.43 wall=5s
  Ca_osc_dt0.5               M=16    l=2    chains=32  acc_int=0.87 acc_end=0.43 wall=1s
  Cb_exact_dt0.125           M=64    l=8    chains=16  acc_int=0.87 acc_end=0.48 wall=1s
  Cc_prim_eta0.1             M=32    l=4    chains=32  acc_int=0.85 acc_end=0.54 wall=0s
  Cc_prim_eta0.3             M=32    l=4    chains=32  acc_int=0.89 acc_end=0.56 wall=0s
  E1_a0.8_dt0.03125          M=512   l=32   chains=64  acc_int=0.87 acc_end=0.55 wall=591s
  E1_a0.8_dt0.0625           M=256   l=16   chains=64  acc_int=0.87 acc_end=0.55 wall=336s
  E1_a0.8_dt0.125            M=128   l=8    chains=64  acc_int=0.87 acc_end=0.55 wall=280s
  E1_a0.8_dt0.25             M=64    l=4    chains=64  acc_int=0.88 acc_end=0.55 wall=152s
  E1_a0.8_dt0.5              M=32    l=2    chains=64  acc_int=0.91 acc_end=0.56 wall=67s
  E2_a1.2_dt0.0625           M=256   l=16   chains=64  acc_int=0.86 acc_end=0.42 wall=332s
  E2_a1.2_dt0.125            M=128   l=8    chains=64  acc_int=0.87 acc_end=0.42 wall=191s
  E2_a1.2_dt0.25             M=64    l=4    chains=64  acc_int=0.88 acc_end=0.43 wall=112s
  E2_a1.2_dt0.5              M=32    l=2    chains=64  acc_int=0.90 acc_end=0.43 wall=61s
  P_a0.8_dt0.125_T32         M=256   l=8    chains=64  acc_int=0.87 acc_end=0.55 wall=353s
  P_a0.8_dt0.125_T8          M=64    l=8    chains=64  acc_int=0.88 acc_end=0.55 wall=102s
  R_a0.8_dt0.0625_T32        M=512   l=64   chains=64  acc_int=0.49 acc_end=0.20 wall=463s
  R_a0.8_dt0.125_T32         M=256   l=32   chains=64  acc_int=0.50 acc_end=0.20 wall=257s
  R_a0.8_dt0.25_T32          M=128   l=16   chains=64  acc_int=0.51 acc_end=0.21 wall=149s
  primitive control (deterministic, dtau = 1/4):
    eta=0.3    E_eig=-0.470918  eta*E=-0.1413
    eta=0.1    E_eig=-0.527427  eta*E=-0.0527
    eta=0.03   E_eig=-1.137217  eta*E=-0.0341
    eta=0.01   E_eig=-48.296425  eta*E=-0.4830
    eta=0.003  E_eig=-266.792083  eta*E=-0.8004
    eta=0.001  E_eig=-920.175567  eta*E=-0.9202
  Table II: {"0.05": {"E_eig": -0.49846931567924024, "E_td": -0.4965279356335429}, "0.025": {"E_eig": -0.49937601718846464, "E_td": -0.49855309667640874}}

written summary.json, tables/, figures/
numbers.tex: 104 macros
===== END FILE =====

===== FILE: results/predictions.json =====
{
 "runs": {
  "Ca_osc_dt0.5": {
   "E_mix": 1.4972734901785487,
   "E_mix_inf": 1.497273481088122,
   "r2_mid": 1.4847808811657748,
   "r2_mid_inf": 1.4846149779161804,
   "E_eig": 1.5133985105942656
  },
  "Ca_osc_dt0.125": {
   "E_mix": 1.4998277978551349,
   "E_mix_inf": 1.499827787433222,
   "r2_mid": 1.4992012746414782,
   "r2_mid_inf": 1.4990243901406912,
   "E_eig": 1.500937521280389
  },
  "Cb_exact_dt0.125": {
   "E_mix": -0.5,
   "r_end": 1.5066334926422376,
   "r_mid": 1.5118607072876604,
   "invr_mid": 0.9894402032888264,
   "r2_mid": 3.0424784906241147,
   "P_mid": [
    0.013850750579316014,
    0.06419859515540981,
    0.10904944330161749,
    0.13095268089561635,
    0.13237501086542133,
    0.12074535066123522,
    0.10286821315323232,
    0.08347420822499672,
    0.06531096670396591,
    0.049671487763367474,
    0.03692978337835927,
    0.02695140867428487,
    0.019366862246502047,
    0.013735306292441136,
    0.009632217443621272,
    0.006689124175903906,
    0.004605670251513367,
    0.0031472451960272837,
    0.002136213506891533,
    0.0014412556507031474,
    0.0009671207188191099,
    0.000645785467817364,
    0.0004292976909613274,
    0.0002842245571982836,
    0.00018747645908645476,
    0.0001232383268854881,
    8.07561506594845e-05,
    5.276430171850721e-05,
    3.4382102995735445e-05,
    2.2347840005021177e-05,
    1.4491866266069188e-05,
    9.377047166494689e-06,
    6.0551062348774815e-06,
    3.902531800501716e-06,
    2.5106734212151904e-06,
    1.612496161862035e-06,
    1.0339831933784555e-06,
    6.620224418350975e-07,
    4.2326403921485984e-07,
    2.702474817026973e-07,
    4.730252197465663e-07
   ],
   "E_eig": -0.49529226204370946,
   "E_mix_inf": -0.5,
   "r_mid_inf": 1.5136223422030446,
   "invr_mid_inf": 0.9886745285725029,
   "r2_mid_inf": 3.050902741657489,
   "r_end_inf": 1.5067975826618034,
   "P_mid_inf": [
    0.013831399495495693,
    0.06411100230735525,
    0.10890849001108704,
    0.13079918732831713,
    0.13224348949908923,
    0.12065518423645685,
    0.10282487668915208,
    0.08347365694955029,
    0.06534412105360296,
    0.049727680736202345,
    0.03699896637968762,
    0.027025301556318333,
    0.019439346794937893,
    0.013802349149711363,
    0.009691547571356096,
    0.006739820790799742,
    0.004647757012847602,
    0.003181340900242017,
    0.0021632585621522427,
    0.0014623146735417442,
    0.0009832515903793423,
    0.0006579612003246144,
    0.0004383671376741872,
    0.00029089963299122585,
    0.00019233597186848916,
    0.00012674105064211484,
    8.325802462384903e-05,
    5.4536461167475987e-05,
    3.56278123274296e-05,
    2.3217355783489456e-05,
    1.5094884126376794e-05,
    9.792763888165588e-06,
    6.340130466370201e-06,
    4.09696345652667e-06,
    2.6426874849036275e-06,
    1.7017430844632704e-06,
    1.0940761978585536e-06,
    7.023347104220289e-07,
    4.502132868650347e-07,
    2.8820536110965706e-07,
    5.080622516700363e-07
   ]
  },
  "Cc_prim_eta0.3": {
   "E_mix": -0.4931445543956446,
   "r_end": 1.725481613362989,
   "r_mid": 1.637538898259623,
   "invr_mid": 0.9158630909757846,
   "r2_mid": 3.5959161325409883,
   "P_mid": [
    0.010991969075303427,
    0.05604576032608731,
    0.09357462077380525,
    0.11769904241164493,
    0.124394471065858,
    0.11770968332012004,
    0.10362871302208038,
    0.08681865511311672,
    0.07016444852782715,
    0.055186001385577124,
    0.04250474850858672,
    0.03220451959746026,
    0.02408554857489089,
    0.017828055088759915,
    0.013087522274770091,
    0.009543944731345413,
    0.006922788545573397,
    0.0049999667621216035,
    0.0035986787484828856,
    0.0025827947746491996,
    0.0018493802090516097,
    0.001321659743408662,
    0.0009429671121098598,
    0.0006718153722130533,
    0.0004780207228826124,
    0.0003397297516183019,
    0.0002411803913667633,
    0.00017103792914883168,
    0.00012117072249235597,
    8.575621921813016e-05,
    6.0631888320026e-05,
    4.2826002532786575e-05,
    3.0219551164698425e-05,
    2.130325047820901e-05,
    1.5003245951913126e-05,
    1.0556285181735896e-05,
    7.420438461422965e-06,
    5.211318065973495e-06,
    3.6565624116602346e-06,
    2.563387964737952e-06,
    5.957267896049283e-06
   ],
   "E_eig": -0.47091752780431884,
   "E_mix_inf": -0.493565786015379,
   "r_mid_inf": 1.5895191494943555,
   "invr_mid_inf": 0.9336254956570209,
   "r2_mid_inf": 3.345865696746786,
   "r_end_inf": 1.718500012247881,
   "P_mid_inf": [
    0.011376642771532901,
    0.05796856521201951,
    0.09664304188977496,
    0.12126415002476786,
    0.12770091048496132,
    0.1202328915384557,
    0.10514649990166648,
    0.08734077861394869,
    0.06983835127821274,
    0.05422005439297567,
    0.04111547963178604,
    0.030585309138559072,
    0.02239187537570534,
    0.01617396877378518,
    0.011548767555593123,
    0.008164344925923198,
    0.005721633062814738,
    0.003979061773417454,
    0.0027483814250278877,
    0.0018867882431177112,
    0.001288207681127519,
    0.0008751722782189356,
    0.0005918930091580052,
    0.0003986631109977709,
    0.00026750490586901186,
    0.00017887594028166947,
    0.00011922928634663112,
    7.923702517354135e-05,
    5.251457127586372e-05,
    3.4715273218222435e-05,
    2.2894165019601697e-05,
    1.5064669897799725e-05,
    9.892039313761296e-06,
    6.482741659880331e-06,
    4.240612940380467e-06,
    2.7691190599050997e-06,
    1.8052605312506682e-06,
    1.1750657433908461e-06,
    7.63737562240849e-07,
    4.956998367790266e-07,
    9.0779272192237e-07
   ]
  },
  "Cc_prim_eta0.1": {
   "E_mix": -0.5103040623218156,
   "r_end": 1.630177035631617,
   "r_mid": 1.4764564843101833,
   "invr_mid": 1.1335552308515946,
   "r2_mid": 3.004805421650573,
   "P_mid": [
    0.028980641789703075,
    0.07149670349076781,
    0.1118331295076441,
    0.1318312571018172,
    0.13068311345261127,
    0.11676500146080822,
    0.09778698797463607,
    0.07839322832916851,
    0.060898492350130465,
    0.046214094802206354,
    0.03445940416546468,
    0.02535597535312603,
    0.018471717374457183,
    0.013355941177969517,
    0.0096033553026028,
    0.006877080922683185,
    0.004910412097426762,
    0.0034989816539419496,
    0.002489730560023707,
    0.0017698869711206102,
    0.0012573357362921644,
    0.0008927873698732652,
    0.0006336872896531391,
    0.0004496166369912083,
    0.0003188896110292443,
    0.00022607182004290527,
    0.00016018837732412495,
    0.00011343888138231162,
    8.028005391732649e-05,
    5.6772667634248184e-05,
    4.0117329955604454e-05,
    2.8324718910386437e-05,
    1.9981342493748434e-05,
    1.4083104546907648e-05,
    9.916998907841518e-06,
    6.97697866508879e-06,
    4.9041086170443096e-06,
    3.443984558844548e-06,
    2.4164381137229582e-06,
    1.693986936829853e-06,
    3.936725844549691e-06
   ],
   "E_eig": -0.5274265854490626,
   "E_mix_inf": -0.5108657096563025,
   "r_mid_inf": 1.4175104465450656,
   "invr_mid_inf": 1.1641092656879528,
   "r2_mid_inf": 2.7203992435620115,
   "r_end_inf": 1.6220801084864906,
   "P_mid_inf": [
    0.030258475810195636,
    0.07457054810618001,
    0.11637970773862315,
    0.1366758903169192,
    0.13471963438249304,
    0.11941780598708104,
    0.09895339229394415,
    0.07825367782692186,
    0.05976142161142876,
    0.044413877795692835,
    0.03229715353609243,
    0.023072187390283324,
    0.016240025296427596,
    0.011288862065309591,
    0.007763498527751481,
    0.005289698006544441,
    0.0035749968584667035,
    0.0023988754864015757,
    0.0015994600357114351,
    0.001060386784143434,
    0.0006994041614284939,
    0.00045917414353795834,
    0.0003001893394898795,
    0.00019549745717820373,
    0.00012686867418632735,
    8.206496998007451e-05,
    5.2924878397793606e-05,
    3.403744955418284e-05,
    2.1834102587949787e-05,
    1.3972434051919792e-05,
    8.921474624448193e-06,
    5.684494046725417e-06,
    3.6148846104283007e-06,
    2.2945429847546613e-06,
    1.453932402607764e-06,
    9.197749400925013e-07,
    5.809620443507199e-07,
    3.664199098073174e-07,
    2.3078570500294895e-07,
    1.451670774119797e-07,
    2.4409465047588406e-07
   ]
  },
  "E1_a0.8_dt0.5": {
   "E_mix": -0.49568113774139755,
   "r_end": 1.7023363424790834,
   "r_mid": 1.570746889840836,
   "invr_mid": 0.9517702903861565,
   "r2_mid": 3.28693308014861,
   "P_mid": [
    0.012494029337574255,
    0.05858642094887542,
    0.10156815144607861,
    0.12474950311916366,
    0.12879027533445972,
    0.11973231660810241,
    0.10380759589965764,
    0.08565234067314492,
    0.0681186183242198,
    0.05266032722973932,
    0.039806973259896065,
    0.029550435918360596,
    0.021612859609587674,
    0.015613684345824119,
    0.01116404767236677,
    0.007913637379743247,
    0.005568798964435887,
    0.00389472806518091,
    0.0027098755065847638,
    0.001877355518004664,
    0.0012959549614203467,
    0.0008919931207594233,
    0.0006125055089300289,
    0.00041981226746924785,
    0.0002873365886181529,
    0.00019646638266764997,
    0.00013424452874772906,
    9.169500697940629e-05,
    6.262485360488197e-05,
    4.2775343623764476e-05,
    2.9225606326860023e-05,
    1.9976483770029278e-05,
    1.3661808186863671e-05,
    9.349020256930419e-06,
    6.402008000953091e-06,
    4.387038576471322e-06,
    3.0083999748410385e-06,
    2.0644504399181712e-06,
    1.4176447216945896e-06,
    9.741108249696012e-07,
    2.149705099356587e-06
   ],
   "E_eig": -0.4787462657519491,
   "E_mix_inf": -0.49570396714814563,
   "r_mid_inf": 1.5604607464102087,
   "invr_mid_inf": 0.9555663350264848,
   "r2_mid_inf": 3.2327083655349655,
   "r_end_inf": 1.7019463871270566,
   "P_mid_inf": [
    0.012580807307283177,
    0.05898564036659894,
    0.1022312180374465,
    0.12550421566888637,
    0.12947754430780775,
    0.12025184421062943,
    0.1041193345921225,
    0.08576085962988775,
    0.06805479661711157,
    0.05246637859220025,
    0.03952625016156287,
    0.029221513682314803,
    0.021266817368814573,
    0.015273498866451808,
    0.010845219705573398,
    0.007625415117768119,
    0.005315582723723987,
    0.0036774115940382186,
    0.002527000562211464,
    0.0017260352012898903,
    0.0011725680642928518,
    0.0007926761399329999,
    0.0005334788624267523,
    0.0003575784269464932,
    0.00023878433592568258,
    0.00015890983315473543,
    0.00010541952660434063,
    6.972986672632132e-05,
    4.599760824919824e-05,
    3.0265789610268005e-05,
    1.9867472542405543e-05,
    1.3012881242066148e-05,
    8.505594675615934e-06,
    5.5486959899745085e-06,
    3.6131170745635705e-06,
    2.3486783118352925e-06,
    1.5242534304340864e-06,
    9.876914939583191e-07,
    6.390741477391407e-07,
    4.12932990278725e-07,
    7.4684050767702e-07
   ]
  },
  "E1_a0.8_dt0.25": {
   "E_mix": -0.4977492532462049,
   "r_end": 1.6843456333952802,
   "r_mid": 1.5399408298575632,
   "invr_mid": 0.972682142049758,
   "r2_mid": 3.165475268691522,
   "P_mid": [
    0.013242399938546931,
    0.06175257179888646,
    0.10587590099838248,
    0.12829538825878237,
    0.1307146915128007,
    0.12009320934589668,
    0.10303480009349983,
    0.08420955243232693,
    0.06637981664556002,
    0.050886491289402064,
    0.038158159305891164,
    0.028108681566141835,
    0.02040619055437589,
    0.014636678020830955,
    0.010393289796938853,
    0.007318192644726756,
    0.0051166456512084174,
    0.0035562832424156383,
    0.0024595979823349664,
    0.0016941776607558075,
    0.0011630665353632179,
    0.0007963168134017767,
    0.0005440698668349123,
    0.000371136462911461,
    0.00025288289075258075,
    0.0001721809633909017,
    0.00011718760893774313,
    7.975162447128968e-05,
    5.4283726466350775e-05,
    3.696278373803603e-05,
    2.518256278911498e-05,
    1.71685866535773e-05,
    1.1714199562461923e-05,
    7.999529535018478e-06,
    5.4677402295098235e-06,
    3.7406725382453454e-06,
    2.5614570912799324e-06,
    1.7555333740177067e-06,
    1.204198362675505e-06,
    8.266675984521121e-07,
    1.820836292711068e-06
   ],
   "E_eig": -0.4896498210058476,
   "E_mix_inf": -0.49777143864009915,
   "r_mid_inf": 1.529678970383396,
   "invr_mid_inf": 0.976598931374207,
   "r2_mid_inf": 3.112141779133764,
   "r_end_inf": 1.6839724826378506,
   "P_mid_inf": [
    0.013334764682528913,
    0.06217497789717298,
    0.10656881738498697,
    0.12907109000185515,
    0.13140741295880956,
    0.12060391354094237,
    0.10332811876318097,
    0.08429513255522438,
    0.06629270482466522,
    0.05067176525959078,
    0.03786076955877229,
    0.027767773864745056,
    0.020052691772591516,
    0.014292978351092089,
    0.010074100369041857,
    0.007031932764687284,
    0.0048669500200520886,
    0.003343397422818323,
    0.002281552633264088,
    0.001547709260447132,
    0.0010442964710965785,
    0.0007012224231271109,
    0.0004687885480906738,
    0.00031214328835521814,
    0.000207077319967277,
    0.000136911770638262,
    9.023855250550971e-05,
    5.930444904963835e-05,
    3.8870146403891166e-05,
    2.5413204093311725e-05,
    1.6576374285852794e-05,
    1.0788772347586022e-05,
    7.007550239441023e-06,
    4.542825483064274e-06,
    2.9396843327726053e-06,
    1.8990443202549982e-06,
    1.224814887284299e-06,
    7.887595217451074e-07,
    5.072154017664084e-07,
    3.2572124049310736e-07,
    5.791781433431606e-07
   ]
  },
  "E1_a0.8_dt0.125": {
   "E_mix": -0.49891279661954707,
   "r_end": 1.6749594532772576,
   "r_mid": 1.5238468141706822,
   "invr_mid": 0.9846972580022925,
   "r2_mid": 3.103644755995923,
   "P_mid": [
    0.013735623209247136,
    0.0636756849554985,
    0.1082013376909978,
    0.13001560444536556,
    0.1315510559357866,
    0.12015146210965838,
    0.10254263305447765,
    0.08340064363636909,
    0.06544324810421677,
    0.049952558882279854,
    0.03730400773446979,
    0.027371239056875895,
    0.019795471917753285,
    0.014146675580125702,
    0.010009836903777946,
    0.0070241170249659805,
    0.004894833706270894,
    0.0033912846680621313,
    0.00233829054933208,
    0.0016058757211471243,
    0.0010993342815844515,
    0.0007506518002082084,
    0.0005115541788113573,
    0.0003481075304774141,
    0.00023664756646713143,
    0.00016077987584353333,
    0.0001092079345883109,
    7.418231137374549e-05,
    5.040586620946127e-05,
    3.426796985128314e-05,
    2.3312907085362663e-05,
    1.5873135351650747e-05,
    1.0817556623073048e-05,
    7.379441939188565e-06,
    5.039188854982095e-06,
    3.4446417104209253e-06,
    2.3570429316511134e-06,
    1.6144194076148692e-06,
    1.1068004965243922e-06,
    7.594510287261862e-07,
    1.6712124778070041e-06
   ],
   "E_eig": -0.49529226204370946,
   "E_mix_inf": -0.4989346203610058,
   "r_mid_inf": 1.5136223422030446,
   "invr_mid_inf": 0.9886745285725029,
   "r2_mid_inf": 3.050902741657489,
   "r_end_inf": 1.6745955963264247,
   "P_mid_inf": [
    0.013831399495495693,
    0.06411100230735525,
    0.10890849001108704,
    0.13079918732831713,
    0.13224348949908923,
    0.12065518423645685,
    0.10282487668915208,
    0.08347365694955029,
    0.06534412105360296,
    0.049727680736202345,
    0.03699896637968762,
    0.027025301556318333,
    0.019439346794937893,
    0.013802349149711363,
    0.009691547571356096,
    0.006739820790799742,
    0.004647757012847602,
    0.003181340900242017,
    0.0021632585621522427,
    0.0014623146735417442,
    0.0009832515903793423,
    0.0006579612003246144,
    0.0004383671376741872,
    0.00029089963299122585,
    0.00019233597186848916,
    0.00012674105064211484,
    8.325802462384903e-05,
    5.4536461167475987e-05,
    3.56278123274296e-05,
    2.3217355783489456e-05,
    1.5094884126376794e-05,
    9.792763888165588e-06,
    6.340130466370201e-06,
    4.09696345652667e-06,
    2.6426874849036275e-06,
    1.7017430844632704e-06,
    1.0940761978585536e-06,
    7.023347104220289e-07,
    4.502132868650347e-07,
    2.8820536110965706e-07,
    5.080622516700363e-07
   ]
  },
  "E1_a0.8_dt0.0625": {
   "E_mix": -0.49950125566437636,
   "r_end": 1.670463162763441,
   "r_mid": 1.516119513143381,
   "invr_mid": 0.9908727987713831,
   "r2_mid": 3.074401564234641,
   "P_mid": [
    0.014021057325397985,
    0.06467486271420204,
    0.1093021931041977,
    0.13080035639858117,
    0.13191568705158052,
    0.12014801364463853,
    0.10228294333244382,
    0.08299798854828605,
    0.06498715791820979,
    0.04950345535324036,
    0.036896854575936326,
    0.027022093375240662,
    0.019507937317162057,
    0.01391708374006746,
    0.009830933305424297,
    0.00688744044426371,
    0.004792105784936185,
    0.003315117650329071,
    0.0022824622429823502,
    0.0015653526479946173,
    0.0010701645371099535,
    0.0007298036232811824,
    0.0004967442127716195,
    0.00033764169853825276,
    0.0002292844859021649,
    0.0001556192612707545,
    0.00010560253621396412,
    7.167020693375848e-05,
    4.86594414607444e-05,
    3.305608741083865e-05,
    2.2473218611413646e-05,
    1.5292034274943752e-05,
    1.0415792154465839e-05,
    7.101872409265221e-06,
    4.8475288322194766e-06,
    3.3123549891156513e-06,
    2.265762176609223e-06,
    1.5514451821011475e-06,
    1.0633594937078944e-06,
    7.294860079881686e-07,
    1.6045798602142454e-06
   ],
   "E_eig": -0.4979728647771276,
   "E_mix_inf": -0.4995229086831193,
   "r_mid_inf": 1.5059166059159041,
   "invr_mid_inf": 0.9948802514765285,
   "r2_mid_inf": 3.021961284657994,
   "r_end_inf": 1.670103770236585,
   "P_mid_inf": [
    0.014118773816501584,
    0.0651167187430739,
    0.1100157484991496,
    0.13158706967890446,
    0.13260739301105198,
    0.12064792648147431,
    0.10255958859530284,
    0.08306486681269161,
    0.06488231006249852,
    0.04927385696901262,
    0.03658835640410324,
    0.026673984316444122,
    0.019150793860714218,
    0.013572680270154425,
    0.009513271100936038,
    0.006604248940203686,
    0.0045464155000791585,
    0.0031066852037010062,
    0.002108949703029833,
    0.0014232386463355175,
    0.000955406287976669,
    0.0006382884052572072,
    0.0004245745207492548,
    0.00028129619070932127,
    0.00018569102703628538,
    0.00012216927285115445,
    8.012891444369628e-05,
    5.24049652634295e-05,
    3.418224103269741e-05,
    2.2240949784901972e-05,
    1.4437853302027503e-05,
    9.352188572509117e-06,
    6.045663497904638e-06,
    3.9007505029057495e-06,
    2.512317631248554e-06,
    1.615353567052794e-06,
    1.036974582512388e-06,
    6.646814761587081e-07,
    4.25440181792923e-07,
    2.719410439883743e-07,
    4.774451742804287e-07
   ]
  },
  "E1_a0.8_dt0.03125": {
   "E_mix": -0.49977547686423024,
   "r_end": 1.668449706753728,
   "r_mid": 1.512651303708385,
   "invr_mid": 0.9937848026215333,
   "r2_mid": 3.061391260750304,
   "P_mid": [
    0.014168712376060974,
    0.06513579401810898,
    0.10978987779519271,
    0.13114366406733619,
    0.13206930599138036,
    0.12013801624716874,
    0.10216058395748394,
    0.08281400925439254,
    0.0647812139327446,
    0.049302043718771685,
    0.036715114487383634,
    0.026866806645122858,
    0.019380428504473777,
    0.013815524848702338,
    0.009751970071874092,
    0.006827233995836776,
    0.004746935049967567,
    0.0032816814170240215,
    0.002257991990017761,
    0.0015476162769559347,
    0.001057414450727374,
    0.0007207023367158053,
    0.0004902865341692368,
    0.000333083268397251,
    0.00022608079678140917,
    0.00015337604842338088,
    0.00010403676374922606,
    7.058015612525799e-05,
    4.790222647740092e-05,
    3.2531018877141973e-05,
    2.2109651129623917e-05,
    1.5040582783742099e-05,
    1.0242038789697885e-05,
    6.98189067290712e-06,
    4.764719749397891e-06,
    3.2552221155887494e-06,
    2.226353532430596e-06,
    1.524266063138002e-06,
    1.0446160595121045e-06,
    7.165602539697184e-07,
    1.575852406911918e-06
   ],
   "E_eig": -0.49916388640588466,
   "E_mix_inf": -0.4997970566605678,
   "r_mid_inf": 1.5024582010077945,
   "invr_mid_inf": 0.9978066602404778,
   "r2_mid_inf": 3.0090869013255546,
   "r_end_inf": 1.668092285740423,
   "P_mid_inf": [
    0.014267434087691346,
    0.06558065747927247,
    0.11050623564116518,
    0.13193168680676354,
    0.13276058514260072,
    0.12063614060810084,
    0.1024346696241919,
    0.08287811777240588,
    0.06467380652782308,
    0.04907035103451145,
    0.03640509763303689,
    0.026517758246499334,
    0.019022861535490685,
    0.0134711160074896,
    0.009434613004078512,
    0.006544556226352842,
    0.00450187957322992,
    0.0030739352512989104,
    0.002085165685341805,
    0.0014061532184382317,
    0.0009432501302392223,
    0.0006297128403710318,
    0.00041857087121628195,
    0.0002771218836532849,
    0.0001828066493194794,
    0.00012018746408685523,
    7.877427290595501e-05,
    5.1483403058070116e-05,
    3.355803938529067e-05,
    2.181986575768219e-05,
    1.4154854950198978e-05,
    9.162655776093145e-06,
    5.919139628010068e-06,
    3.816545026153033e-06,
    2.456435715858547e-06,
    1.578367269578485e-06,
    1.0125561477172856e-06,
    6.485985549273453e-07,
    4.148710420831111e-07,
    2.6501006391219787e-07,
    4.644400487431162e-07
   ]
  },
  "E2_a1.2_dt0.5": {
   "E_mix": -0.5046331469679772,
   "r_end": 1.3892324063347294,
   "r_mid": 1.551023526456857,
   "invr_mid": 0.9591843864991904,
   "r2_mid": 3.1843774519140022,
   "P_mid": [
    0.012664739128031852,
    0.0593713684512382,
    0.10287037776009707,
    0.1262286084090072,
    0.1301322807302523,
    0.12073995205879415,
    0.10440309907058475,
    0.08584635066592583,
    0.06797374161290791,
    0.052261322137688415,
    0.03924045749726826,
    0.02889313985850877,
    0.020926271653875204,
    0.01494292291431427,
    0.010539195466638398,
    0.007352261493697961,
    0.005078820343889499,
    0.0034771484065371006,
    0.0023611143919571305,
    0.0015911100845197466,
    0.0010645891268120415,
    0.0007075127520835493,
    0.00046719574130516824,
    0.00030661523220171233,
    0.00020004029661978626,
    0.00012976379505807284,
    8.370920233851231e-05,
    5.370793930142932e-05,
    3.4277121617683545e-05,
    2.1763090925040556e-05,
    1.3747807671862243e-05,
    8.641458080183048e-06,
    5.40535601049737e-06,
    3.3650234696258602e-06,
    2.0850756197155158e-06,
    1.2860859560401455e-06,
    7.897303036320812e-07,
    4.828322643876184e-07,
    2.939494023010218e-07,
    1.7822147060921572e-07,
    2.680257541390295e-07
   ],
   "E_eig": -0.4787462657519491,
   "E_mix_inf": -0.5046466656131788,
   "r_mid_inf": 1.5604607464102087,
   "invr_mid_inf": 0.9555663350264848,
   "r2_mid_inf": 3.2327083655349655,
   "r_end_inf": 1.3893777179340934,
   "P_mid_inf": [
    0.012580807307283177,
    0.05898564036659894,
    0.1022312180374465,
    0.12550421566888637,
    0.12947754430780775,
    0.12025184421062943,
    0.1041193345921225,
    0.08576085962988775,
    0.06805479661711157,
    0.05246637859220025,
    0.03952625016156287,
    0.029221513682314803,
    0.021266817368814573,
    0.015273498866451808,
    0.010845219705573398,
    0.007625415117768119,
    0.005315582723723987,
    0.0036774115940382186,
    0.002527000562211464,
    0.0017260352012898903,
    0.0011725680642928518,
    0.0007926761399329999,
    0.0005334788624267523,
    0.0003575784269464932,
    0.00023878433592568258,
    0.00015890983315473543,
    0.00010541952660434063,
    6.972986672632132e-05,
    4.599760824919824e-05,
    3.0265789610268005e-05,
    1.9867472542405543e-05,
    1.3012881242066148e-05,
    8.505594675615934e-06,
    5.5486959899745085e-06,
    3.6131170745635705e-06,
    2.3486783118352925e-06,
    1.5242534304340864e-06,
    9.876914939583191e-07,
    6.390741477391407e-07,
    4.12932990278725e-07,
    7.4684050767702e-07
   ]
  },
  "E2_a1.2_dt0.25": {
   "E_mix": -0.5024621745334337,
   "r_end": 1.3763407360815407,
   "r_mid": 1.5218234297057318,
   "invr_mid": 0.9797068655803325,
   "r2_mid": 3.072423718195939,
   "P_mid": [
    0.013409056968412438,
    0.0625144031528153,
    0.10712436527719864,
    0.12969043951416384,
    0.1319564583527495,
    0.12100309108265282,
    0.10354985666229528,
    0.08434854635342133,
    0.06620747704742504,
    0.05048550217539753,
    0.03761065117184047,
    0.02748591088184753,
    0.019764189016475395,
    0.014015737822063959,
    0.009819596677750782,
    0.006806420709119751,
    0.004672760831795001,
    0.0031801295163710643,
    0.0021470658885324513,
    0.0014388973160355035,
    0.0009576490174106625,
    0.0006332078673257026,
    0.0004160936491945873,
    0.00027180551438800145,
    0.0001765412280691363,
    0.00011403487098373221,
    7.326619651376872e-05,
    4.6827972440268064e-05,
    2.97780910308411e-05,
    1.884199337998789e-05,
    1.1864249725855109e-05,
    7.4349777741313155e-06,
    4.637524875752859e-06,
    2.8793923696151967e-06,
    1.7797732253135543e-06,
    1.0952666684804971e-06,
    6.711352132246096e-07,
    4.0952501716650626e-07,
    2.4887332624083203e-07,
    1.5064442641500413e-07,
    2.258182774912127e-07
   ],
   "E_eig": -0.4896498210058476,
   "E_mix_inf": -0.5024731054364091,
   "r_mid_inf": 1.529678970383396,
   "invr_mid_inf": 0.976598931374207,
   "r2_mid_inf": 3.112141779133764,
   "r_end_inf": 1.3764567395671243,
   "P_mid_inf": [
    0.013334764682528913,
    0.06217497789717298,
    0.10656881738498697,
    0.12907109000185515,
    0.13140741295880956,
    0.12060391354094237,
    0.10332811876318097,
    0.08429513255522438,
    0.06629270482466522,
    0.05067176525959078,
    0.03786076955877229,
    0.027767773864745056,
    0.020052691772591516,
    0.014292978351092089,
    0.010074100369041857,
    0.007031932764687284,
    0.0048669500200520886,
    0.003343397422818323,
    0.002281552633264088,
    0.001547709260447132,
    0.0010442964710965785,
    0.0007012224231271109,
    0.0004687885480906738,
    0.00031214328835521814,
    0.000207077319967277,
    0.000136911770638262,
    9.023855250550971e-05,
    5.930444904963835e-05,
    3.8870146403891166e-05,
    2.5413204093311725e-05,
    1.6576374285852794e-05,
    1.0788772347586022e-05,
    7.007550239441023e-06,
    4.542825483064274e-06,
    2.9396843327726053e-06,
    1.8990443202549982e-06,
    1.224814887284299e-06,
    7.887595217451074e-07,
    5.072154017664084e-07,
    3.2572124049310736e-07,
    5.791781433431606e-07
   ]
  },
  "E2_a1.2_dt0.125": {
   "E_mix": -0.5011966066062842,
   "r_end": 1.3694655242400027,
   "r_mid": 1.5064970426596893,
   "invr_mid": 0.991544314618262,
   "r2_mid": 3.015120453823239,
   "P_mid": [
    0.013901411006937765,
    0.06442891321323423,
    0.10942378979396869,
    0.13136785884267388,
    0.1327423673510058,
    0.1210130666534249,
    0.10301861602329686,
    0.0835134249482506,
    0.0652583552020999,
    0.04955147485854913,
    0.03676653275286331,
    0.026765873667506507,
    0.0191755526716515,
    0.013550146838177474,
    0.009461014867989427,
    0.006536308215918704,
    0.004473096762564043,
    0.003034941744458196,
    0.0020430101478482007,
    0.0013652830655476028,
    0.0009061806538369865,
    0.0005976099156319294,
    0.0003917176072740704,
    0.0002552690389831623,
    0.00016542120214264685,
    0.00010661909705167501,
    6.835971006424593e-05,
    4.360615687845416e-05,
    2.767779294122802e-05,
    1.7482330418584796e-05,
    1.0989949991297419e-05,
    6.876419801749324e-06,
    4.282916829345429e-06,
    2.6556283911740515e-06,
    1.6394018676444475e-06,
    1.0077084720856333e-06,
    6.16819311694988e-07,
    3.7600916340923224e-07,
    2.282979514981419e-07,
    1.380754291141053e-07,
    2.066396012776132e-07
   ],
   "E_eig": -0.49529226204370946,
   "E_mix_inf": -0.5012063854376763,
   "r_mid_inf": 1.5136223422030446,
   "invr_mid_inf": 0.9886745285725029,
   "r2_mid_inf": 3.050902741657489,
   "r_end_inf": 1.3695685129506996,
   "P_mid_inf": [
    0.013831399495495693,
    0.06411100230735525,
    0.10890849001108704,
    0.13079918732831713,
    0.13224348949908923,
    0.12065518423645685,
    0.10282487668915208,
    0.08347365694955029,
    0.06534412105360296,
    0.049727680736202345,
    0.03699896637968762,
    0.027025301556318333,
    0.019439346794937893,
    0.013802349149711363,
    0.009691547571356096,
    0.006739820790799742,
    0.004647757012847602,
    0.003181340900242017,
    0.0021632585621522427,
    0.0014623146735417442,
    0.0009832515903793423,
    0.0006579612003246144,
    0.0004383671376741872,
    0.00029089963299122585,
    0.00019233597186848916,
    0.00012674105064211484,
    8.325802462384903e-05,
    5.4536461167475987e-05,
    3.56278123274296e-05,
    2.3217355783489456e-05,
    1.5094884126376794e-05,
    9.792763888165588e-06,
    6.340130466370201e-06,
    4.09696345652667e-06,
    2.6426874849036275e-06,
    1.7017430844632704e-06,
    1.0940761978585536e-06,
    7.023347104220289e-07,
    4.502132868650347e-07,
    2.8820536110965706e-07,
    5.080622516700363e-07
   ]
  },
  "E2_a1.2_dt0.0625": {
   "E_mix": -0.5005396240548017,
   "r_end": 1.3661277583203135,
   "r_mid": 1.4991191028827167,
   "invr_mid": 0.9976431393450691,
   "r2_mid": 2.9879369751044553,
   "P_mid": [
    0.014187005940874351,
    0.06542496297063587,
    0.11051245380687054,
    0.1321324896872952,
    0.13308348504586529,
    0.12098723121059007,
    0.1027409000616832,
    0.08309876802912469,
    0.06479661338533611,
    0.049102474383279276,
    0.03636413183149201,
    0.026424840495342855,
    0.018898241230245767,
    0.013331807670202462,
    0.009293538072875581,
    0.006410611160462792,
    0.004380492432032758,
    0.002967810672432962,
    0.0019950351537529123,
    0.0013314340326578233,
    0.0008825742025754668,
    0.0005813212871503938,
    0.0003805887795072785,
    0.0002477353264019849,
    0.00016036526847815688,
    0.00010325376252876449,
    6.613710202808533e-05,
    4.214916958701979e-05,
    2.6729506867975625e-05,
    1.6869370574079937e-05,
    1.059636276650416e-05,
    6.625309193927108e-06,
    4.123697205371306e-06,
    2.5552770305544388e-06,
    1.5765194227120631e-06,
    9.685255167741658e-07,
    5.925360304403352e-07,
    3.6103853288269254e-07,
    2.1911514753579915e-07,
    1.3247020274765053e-07,
    1.981001989541141e-07
   ],
   "E_eig": -0.4979728647771276,
   "E_mix_inf": -0.5005488966639485,
   "r_mid_inf": 1.5059166059159041,
   "invr_mid_inf": 0.9948802514765285,
   "r2_mid_inf": 3.021961284657994,
   "r_end_inf": 1.3662250225918315,
   "P_mid_inf": [
    0.014118773816501584,
    0.0651167187430739,
    0.1100157484991496,
    0.13158706967890446,
    0.13260739301105198,
    0.12064792648147431,
    0.10255958859530284,
    0.08306486681269161,
    0.06488231006249852,
    0.04927385696901262,
    0.03658835640410324,
    0.026673984316444122,
    0.019150793860714218,
    0.013572680270154425,
    0.009513271100936038,
    0.006604248940203686,
    0.0045464155000791585,
    0.0031066852037010062,
    0.002108949703029833,
    0.0014232386463355175,
    0.000955406287976669,
    0.0006382884052572072,
    0.0004245745207492548,
    0.00028129619070932127,
    0.00018569102703628538,
    0.00012216927285115445,
    8.012891444369628e-05,
    5.24049652634295e-05,
    3.418224103269741e-05,
    2.2240949784901972e-05,
    1.4437853302027503e-05,
    9.352188572509117e-06,
    6.045663497904638e-06,
    3.9007505029057495e-06,
    2.512317631248554e-06,
    1.615353567052794e-06,
    1.036974582512388e-06,
    6.646814761587081e-07,
    4.25440181792923e-07,
    2.719410439883743e-07,
    4.774451742804287e-07
   ]
  },
  "P_a0.8_dt0.125_T8": {
   "E_mix": -0.4984486054665611,
   "r_end": 1.6822990614899913,
   "r_mid": 1.5677382484459104,
   "invr_mid": 0.9668229627321562,
   "r2_mid": 3.323512557124964,
   "P_mid": [
    0.013295912773847497,
    0.06168091526907834,
    0.10497488553685856,
    0.12646838817381703,
    0.12845887781481027,
    0.11795832288767885,
    0.10138665925790073,
    0.08320915106313909,
    0.06602968239027507,
    0.05109099415074766,
    0.03877710469330942,
    0.028995792575151717,
    0.02143194339552508,
    0.015698718462213882,
    0.011418493037444463,
    0.008259906310449554,
    0.005949721223034165,
    0.004271586411550263,
    0.0030589562696504025,
    0.00218620699250321,
    0.001559991492356881,
    0.001111716396188009,
    0.0007913962922127325,
    0.0005628313233766566,
    0.0003999256228952863,
    0.0002839307327725374,
    0.00020141028991280425,
    0.00014275244629265247,
    0.00010109058706455354,
    7.15244001473307e-05,
    5.0559805124094484e-05,
    3.570729011787257e-05,
    2.519436487851828e-05,
    1.7759959231547648e-05,
    1.2507540215876422e-05,
    8.800246636108813e-06,
    6.186063429121815e-06,
    4.344459850672424e-06,
    3.048356884978505e-06,
    2.1370380285774303e-06,
    4.966603397829057e-06
   ],
   "E_eig": -0.49529226204370946,
   "E_mix_inf": -0.4989346203610058,
   "r_mid_inf": 1.5136223422030446,
   "invr_mid_inf": 0.9886745285725029,
   "r2_mid_inf": 3.050902741657489,
   "r_end_inf": 1.6745955963264247,
   "P_mid_inf": [
    0.013831399495495693,
    0.06411100230735525,
    0.10890849001108704,
    0.13079918732831713,
    0.13224348949908923,
    0.12065518423645685,
    0.10282487668915208,
    0.08347365694955029,
    0.06534412105360296,
    0.049727680736202345,
    0.03699896637968762,
    0.027025301556318333,
    0.019439346794937893,
    0.013802349149711363,
    0.009691547571356096,
    0.006739820790799742,
    0.004647757012847602,
    0.003181340900242017,
    0.0021632585621522427,
    0.0014623146735417442,
    0.0009832515903793423,
    0.0006579612003246144,
    0.0004383671376741872,
    0.00029089963299122585,
    0.00019233597186848916,
    0.00012674105064211484,
    8.325802462384903e-05,
    5.4536461167475987e-05,
    3.56278123274296e-05,
    2.3217355783489456e-05,
    1.5094884126376794e-05,
    9.792763888165588e-06,
    6.340130466370201e-06,
    4.09696345652667e-06,
    2.6426874849036275e-06,
    1.7017430844632704e-06,
    1.0940761978585536e-06,
    7.023347104220289e-07,
    4.502132868650347e-07,
    2.8820536110965706e-07,
    5.080622516700363e-07
   ]
  },
  "P_a0.8_dt0.125_T32": {
   "E_mix": -0.4989345669917637,
   "r_end": 1.6745965092034678,
   "r_mid": 1.5140803707252832,
   "invr_mid": 0.9885018461871629,
   "r2_mid": 3.053317402107152,
   "P_mid": [
    0.013827294942973026,
    0.06409232748701409,
    0.10887808265721073,
    0.13076534877023208,
    0.13221336236732215,
    0.12063296060115,
    0.10281201491238806,
    0.08346971080790755,
    0.06534758423090516,
    0.049736637203341115,
    0.03701151400556258,
    0.027039785497897446,
    0.019454456850100502,
    0.01381713102011638,
    0.009705366543890632,
    0.006752304363992263,
    0.004658733034242357,
    0.0031907804450321,
    0.0021712278362418175,
    0.001468937152250731,
    0.000988679875227894,
    0.0006623572420249887,
    0.0004418891936710902,
    0.000293694363472044,
    0.00019453427105839156,
    0.00012845646234939655,
    8.458684605272417e-05,
    5.555886804954268e-05,
    3.640952957781317e-05,
    2.3811549205993566e-05,
    1.554406342558768e-05,
    1.0130570928174608e-05,
    6.592945442709624e-06,
    4.285301158824516e-06,
    2.7823810774339965e-06,
    1.804927859459053e-06,
    1.1699937155090437e-06,
    7.579810045148046e-07,
    4.90855116809182e-07,
    3.1778705125765846e-07,
    5.842627591234253e-07
   ],
   "E_eig": -0.49529226204370946,
   "E_mix_inf": -0.4989346203610058,
   "r_mid_inf": 1.5136223422030446,
   "invr_mid_inf": 0.9886745285725029,
   "r2_mid_inf": 3.050902741657489,
   "r_end_inf": 1.6745955963264247,
   "P_mid_inf": [
    0.013831399495495693,
    0.06411100230735525,
    0.10890849001108704,
    0.13079918732831713,
    0.13224348949908923,
    0.12065518423645685,
    0.10282487668915208,
    0.08347365694955029,
    0.06534412105360296,
    0.049727680736202345,
    0.03699896637968762,
    0.027025301556318333,
    0.019439346794937893,
    0.013802349149711363,
    0.009691547571356096,
    0.006739820790799742,
    0.004647757012847602,
    0.003181340900242017,
    0.0021632585621522427,
    0.0014623146735417442,
    0.0009832515903793423,
    0.0006579612003246144,
    0.0004383671376741872,
    0.00029089963299122585,
    0.00019233597186848916,
    0.00012674105064211484,
    8.325802462384903e-05,
    5.4536461167475987e-05,
    3.56278123274296e-05,
    2.3217355783489456e-05,
    1.5094884126376794e-05,
    9.792763888165588e-06,
    6.340130466370201e-06,
    4.09696345652667e-06,
    2.6426874849036275e-06,
    1.7017430844632704e-06,
    1.0940761978585536e-06,
    7.023347104220289e-07,
    4.502132868650347e-07,
    2.8820536110965706e-07,
    5.080622516700363e-07
   ]
  },
  "R_a0.8_dt0.25_T32": {
   "E_mix": -0.4977713799521462,
   "r_end": 1.6839734954454249,
   "r_mid": 1.5301575130963458,
   "invr_mid": 0.9764219872453588,
   "r2_mid": 3.114684379627598,
   "P_mid": [
    0.013330647121861845,
    0.06215612808717471,
    0.10653782407238338,
    0.12903624621499332,
    0.13137606625868667,
    0.12058048805725868,
    0.1033142453162264,
    0.08429046161716197,
    0.06629576039571142,
    0.05068061355431904,
    0.03787346190732305,
    0.027782596146679314,
    0.020068273199201014,
    0.014308309793901054,
    0.01008850163469422,
    0.007044996355996324,
    0.004878478849135288,
    0.0033533464083068494,
    0.0022899789615484574,
    0.00155473284316735,
    0.0010500702669869408,
    0.0007059113620688467,
    0.00047255545248063173,
    0.00031514018472332935,
    0.0002094407068322512,
    0.00013876065281421258,
    9.167430653635652e-05,
    6.041181697422294e-05,
    3.971885159091256e-05,
    2.6059840094940206e-05,
    1.706633799524951e-05,
    1.1158101336544876e-05,
    7.284586942708042e-06,
    4.749673622803182e-06,
    3.0934506746519457e-06,
    2.0128756767984515e-06,
    1.3087495119624416e-06,
    8.504161603207552e-07,
    5.523441183963354e-07,
    3.586390211097704e-07,
    6.645881064606346e-07
   ],
   "E_eig": -0.4896498210058476,
   "E_mix_inf": -0.49777143864009915,
   "r_mid_inf": 1.529678970383396,
   "invr_mid_inf": 0.976598931374207,
   "r2_mid_inf": 3.112141779133764,
   "r_end_inf": 1.6839724826378506,
   "P_mid_inf": [
    0.013334764682528913,
    0.06217497789717298,
    0.10656881738498697,
    0.12907109000185515,
    0.13140741295880956,
    0.12060391354094237,
    0.10332811876318097,
    0.08429513255522438,
    0.06629270482466522,
    0.05067176525959078,
    0.03786076955877229,
    0.027767773864745056,
    0.020052691772591516,
    0.014292978351092089,
    0.010074100369041857,
    0.007031932764687284,
    0.0048669500200520886,
    0.003343397422818323,
    0.002281552633264088,
    0.001547709260447132,
    0.0010442964710965785,
    0.0007012224231271109,
    0.0004687885480906738,
    0.00031214328835521814,
    0.000207077319967277,
    0.000136911770638262,
    9.023855250550971e-05,
    5.930444904963835e-05,
    3.8870146403891166e-05,
    2.5413204093311725e-05,
    1.6576374285852794e-05,
    1.0788772347586022e-05,
    7.007550239441023e-06,
    4.542825483064274e-06,
    2.9396843327726053e-06,
    1.8990443202549982e-06,
    1.224814887284299e-06,
    7.887595217451074e-07,
    5.072154017664084e-07,
    3.2572124049310736e-07,
    5.791781433431606e-07
   ]
  },
  "R_a0.8_dt0.125_T32": {
   "E_mix": -0.4989345669917637,
   "r_end": 1.6745965092034678,
   "r_mid": 1.5140803707252832,
   "invr_mid": 0.9885018461871629,
   "r2_mid": 3.053317402107152,
   "P_mid": [
    0.013827294942973026,
    0.06409232748701409,
    0.10887808265721073,
    0.13076534877023208,
    0.13221336236732215,
    0.12063296060115,
    0.10281201491238806,
    0.08346971080790755,
    0.06534758423090516,
    0.049736637203341115,
    0.03701151400556258,
    0.027039785497897446,
    0.019454456850100502,
    0.01381713102011638,
    0.009705366543890632,
    0.006752304363992263,
    0.004658733034242357,
    0.0031907804450321,
    0.0021712278362418175,
    0.001468937152250731,
    0.000988679875227894,
    0.0006623572420249887,
    0.0004418891936710902,
    0.000293694363472044,
    0.00019453427105839156,
    0.00012845646234939655,
    8.458684605272417e-05,
    5.555886804954268e-05,
    3.640952957781317e-05,
    2.3811549205993566e-05,
    1.554406342558768e-05,
    1.0130570928174608e-05,
    6.592945442709624e-06,
    4.285301158824516e-06,
    2.7823810774339965e-06,
    1.804927859459053e-06,
    1.1699937155090437e-06,
    7.579810045148046e-07,
    4.90855116809182e-07,
    3.1778705125765846e-07,
    5.842627591234253e-07
   ],
   "E_eig": -0.49529226204370946,
   "E_mix_inf": -0.4989346203610058,
   "r_mid_inf": 1.5136223422030446,
   "invr_mid_inf": 0.9886745285725029,
   "r2_mid_inf": 3.050902741657489,
   "r_end_inf": 1.6745955963264247,
   "P_mid_inf": [
    0.013831399495495693,
    0.06411100230735525,
    0.10890849001108704,
    0.13079918732831713,
    0.13224348949908923,
    0.12065518423645685,
    0.10282487668915208,
    0.08347365694955029,
    0.06534412105360296,
    0.049727680736202345,
    0.03699896637968762,
    0.027025301556318333,
    0.019439346794937893,
    0.013802349149711363,
    0.009691547571356096,
    0.006739820790799742,
    0.004647757012847602,
    0.003181340900242017,
    0.0021632585621522427,
    0.0014623146735417442,
    0.0009832515903793423,
    0.0006579612003246144,
    0.0004383671376741872,
    0.00029089963299122585,
    0.00019233597186848916,
    0.00012674105064211484,
    8.325802462384903e-05,
    5.4536461167475987e-05,
    3.56278123274296e-05,
    2.3217355783489456e-05,
    1.5094884126376794e-05,
    9.792763888165588e-06,
    6.340130466370201e-06,
    4.09696345652667e-06,
    2.6426874849036275e-06,
    1.7017430844632704e-06,
    1.0940761978585536e-06,
    7.023347104220289e-07,
    4.502132868650347e-07,
    2.8820536110965706e-07,
    5.080622516700363e-07
   ]
  },
  "R_a0.8_dt0.0625_T32": {
   "E_mix": -0.49952285766765137,
   "r_end": 1.6701046389034024,
   "r_mid": 1.5063650571613518,
   "invr_mid": 0.9947095010279035,
   "r2_mid": 3.024316556587524,
   "P_mid": [
    0.014114663610358147,
    0.06509811417756617,
    0.10998563334532269,
    0.13155372360088682,
    0.1325778517978416,
    0.12062627304535246,
    0.10254720090686364,
    0.08306125477314184,
    0.06488595525477647,
    0.04928285371930962,
    0.03660082597952715,
    0.026688300708711383,
    0.01916567583062442,
    0.01358719940309106,
    0.009526813920571163,
    0.006616459108003659,
    0.004557132234557614,
    0.0031158868189873953,
    0.002116706319594603,
    0.001429675138920274,
    0.0009606748707062627,
    0.0006425494640844003,
    0.00042798405230612163,
    0.000283998259070615,
    0.00018781385133464625,
    0.00012382381393694514,
    8.140908364828606e-05,
    5.338880539705971e-05,
    3.493361816692569e-05,
    2.281144279774323e-05,
    1.4868640203426836e-05,
    9.675809981500762e-06,
    6.2876004640562664e-06,
    4.08079188185002e-06,
    2.6457163470339267e-06,
    1.7137853027212526e-06,
    1.109319826887116e-06,
    7.176547375077734e-07,
    4.640902400877021e-07,
    3.0004453488315426e-07,
    5.495910229203734e-07
   ],
   "E_eig": -0.4979728647771276,
   "E_mix_inf": -0.4995229086831193,
   "r_mid_inf": 1.5059166059159041,
   "invr_mid_inf": 0.9948802514765285,
   "r2_mid_inf": 3.021961284657994,
   "r_end_inf": 1.670103770236585,
   "P_mid_inf": [
    0.014118773816501584,
    0.0651167187430739,
    0.1100157484991496,
    0.13158706967890446,
    0.13260739301105198,
    0.12064792648147431,
    0.10255958859530284,
    0.08306486681269161,
    0.06488231006249852,
    0.04927385696901262,
    0.03658835640410324,
    0.026673984316444122,
    0.019150793860714218,
    0.013572680270154425,
    0.009513271100936038,
    0.006604248940203686,
    0.0045464155000791585,
    0.0031066852037010062,
    0.002108949703029833,
    0.0014232386463355175,
    0.000955406287976669,
    0.0006382884052572072,
    0.0004245745207492548,
    0.00028129619070932127,
    0.00018569102703628538,
    0.00012216927285115445,
    8.012891444369628e-05,
    5.24049652634295e-05,
    3.418224103269741e-05,
    2.2240949784901972e-05,
    1.4437853302027503e-05,
    9.352188572509117e-06,
    6.045663497904638e-06,
    3.9007505029057495e-06,
    2.512317631248554e-06,
    1.615353567052794e-06,
    1.036974582512388e-06,
    6.646814761587081e-07,
    4.25440181792923e-07,
    2.719410439883743e-07,
    4.774451742804287e-07
   ]
  }
 },
 "primitive_sweep": [
  {
   "eta": 0.3,
   "E_eig": -0.47091752780431884,
   "E_eig_m24": -0.47091752780431806
  },
  {
   "eta": 0.1,
   "E_eig": -0.5274265854490626,
   "E_eig_m24": -0.5274265854490618
  },
  {
   "eta": 0.03,
   "E_eig": -1.137217062745806,
   "E_eig_m24": -1.1372170627459763
  },
  {
   "eta": 0.01,
   "E_eig": -48.29642538188993,
   "E_eig_m24": -48.296425408996704
  },
  {
   "eta": 0.003,
   "E_eig": -266.79208260830825,
   "E_eig_m24": -266.7922463165891
  },
  {
   "eta": 0.001,
   "E_eig": -920.1755671324819,
   "E_eig_m24": -920.175567229439
  }
 ],
 "tableII": {
  "0.05": {
   "E_eig": -0.49846931567924024,
   "E_td": -0.4965279356335429
  },
  "0.025": {
   "E_eig": -0.49937601718846464,
   "E_td": -0.49855309667640874
  }
 }
}
===== END FILE =====

===== FILE: results/radial_reference.json =====
{
 "E": -0.4999999999951806,
 "r": 1.4999999999857916,
 "invr": 1.000000000008791,
 "r2": 2.99999999994477,
 "bins": [
  0.0,
  0.25,
  0.5,
  0.75,
  1.0,
  1.25,
  1.5,
  1.75,
  2.0,
  2.25,
  2.5,
  2.75,
  3.0,
  3.25,
  3.5,
  3.75,
  4.0,
  4.25,
  4.5,
  4.75,
  5.0,
  5.25,
  5.5,
  5.75,
  6.0,
  6.25,
  6.5,
  6.75,
  7.0,
  7.25,
  7.5,
  7.75,
  8.0,
  8.25,
  8.5,
  8.75,
  9.0,
  9.25,
  9.5,
  9.75,
  10.0
 ],
 "P_bin": [
  0.014387677967222904,
  0.06591371910556779,
  0.11085177239243084,
  0.13217041435714155,
  0.13286330030119933,
  0.1206230347567743,
  0.10234288226416417,
  0.08274389330763829,
  0.06452523464255822,
  0.048926051426079954,
  0.03627558712545221,
  0.026407627939386703,
  0.018932857517089903,
  0.013399783018036014,
  0.009379448823526116,
  0.006502747312403695,
  0.004470723407702142,
  0.003051049229597101,
  0.0020685620687727058,
  0.0013942373219175907,
  0.0009347797775329396,
  0.0006237426305990112,
  0.0004143946980735811,
  0.000274220559140338,
  0.00018080345312867013,
  0.00011881215029590929,
  7.783489308276585e-05,
  5.08448082377328e-05,
  3.3125808458361263e-05,
  2.152848861152437e-05,
  1.3959163690656515e-05,
  9.031684156907754e-06,
  5.83176714704524e-06,
  3.758434393730248e-06,
  2.417896490610379e-06,
  1.5528759672466127e-06,
  9.957374925632459e-07,
  6.375281556620434e-07,
  4.076005254797603e-07,
  2.6024520833889396e-07
 ]
}
===== END FILE =====

===== FILE: templates/CONVENTIONS.md =====
# Conventions — v1.5

Shared vocabulary for every prompt, answer, audit and log in this repository.
Both the solver and the auditor are given this file. Changing it means bumping
the version and recording the bump in each affected problem's `meta.yaml`.

---

## 1. Provenance tags

Every non-trivial claim, equation or step carries exactly one tag, written at
the start of the line or immediately after the equation number.

| Tag | Meaning | Requirement |
|-----|---------|-------------|
| `[D]` | Derived here, in this document, from premises stated here. | Nothing external is load-bearing. |
| `[S]` | Standard result invoked rather than re-derived. | Requires a locator (§2). |
| `[V]` | Claim checked against a source actually retrieved during this session. | Requires a locator and the retrieval note. |
| `[R]` | Recalled from training. No source retrieved, locator not confirmed. | Must also appear in the Risk register. |
| `[A]` | Assumption, ansatz, gauge choice, branch choice, convention. | Requires a justification and a note on what fails if it is wrong. |
| `[N]` | Numerical or symbolic computation. | See §1.1. |
| `[?]` | Step the solver is not confident in. | Flagged for the auditor by construction. |

Rules:

- A result may not rest on `[R]` alone unless the Risk register says so explicitly.
- `[S]` without a locator is not `[S]`. Downgrade it to `[R]` and say so. A
  missing citation declared honestly is acceptable; an invented one is a BLOCKER.
- Routine algebra does not need a tag. Anything a reader could dispute does.

## 1.1 What an `[N]` claim must carry

A computation is not an oracle. The code was written by the same party that
produced the derivation, so it can encode the same error and still report a
pass. `[N]` therefore carries more than a printout:

- The code verbatim, standalone and runnable from a clean interpreter, with a
  fixed seed and library versions noted.
- Its output verbatim, not paraphrased, for every run made — not only the ones
  that agreed.
- A **coverage note**: what this check would have caught, and what it would not.
  Both halves. A check with no stated blind spot has not been thought about.
- Every assumption the check relies on — positivity, reality, a branch, a
  principal value, a sign convention — restated as an `[A]` in the text. An
  assumption that lives only inside a `simplify` call is a laundered assumption
  and counts as a defect even when the result is right.
- Where the quantities in the check came from. A check whose inputs are
  intermediate results of the derivation it is checking is circular; a check
  that recomputes from the problem statement is not.

Failing a check is a normal outcome and is reported as such. Editing the check
so that it passes, without saying so, is the most damaging thing that can happen
in this workflow, because it converts an error into a logged verification.

## 2. Citation locators

A general reference is not a citation. The locator must let a reader find the
claim in under a minute.

- Books: `Author, Title, edition, §section, eq. (n)` or `p. n`.
  Acceptable: `Jackson, Classical Electrodynamics, 3rd ed., §3.3, eq. (3.33)`.
  Not acceptable: `Jackson, chapter 3` or `Jackson`.
- Papers: `Author et al., Journal vol, page (year), eq. (n)` plus DOI or arXiv id.
- Lecture notes and theses: author, title, year, section, and a URL.

Every citation carries a verification status:

- `{ver: tool}` — retrieved this session; the locator was read and confirmed.
- `{ver: human}` — the user confirmed it.
- `{ver: no}` — from memory. The claim may be right and the locator wrong.

## 3. Used vs consulted

The Sources section is split in two and the split is not optional.

- **Used** — the result would change if this source were removed or wrong.
- **Consulted** — background, notation, orientation. Did not affect the result.

## 4. Severity levels (audit findings)

| Level | Meaning |
|-------|---------|
| `BLOCKER` | The final result is wrong, or a step is invalid in a way that changes it. |
| `MAJOR` | The result may survive, but the text as written does not establish it: a gap, a circularity, an unjustified step, a load-bearing unverified citation. |
| `MINOR` | Correct but incomplete or imprecise: a missing intermediate step, an unstated domain of validity, inconsistent notation. |
| `NIT` | Presentation only. |
| `QUESTION` | The auditor is unsure and is asking, not asserting. |

## 5. Verdicts

- `ACCEPT` — no BLOCKER, no MAJOR, no open QUESTION.
- `ACCEPT-WITH-FIXES` — only MINOR and NIT remain; one more pass closes them.
- `REVISE` — at least one MAJOR.
- `REJECT` — at least one BLOCKER, or the answer does not address the problem.

## 6. Loop control

- **Before the loop.** Record your own attempt first, in whatever form it
  actually exists: a scan or photo of handwritten pages, loose notes, a markdown
  file, or an honest "did not start". Recommended, not required — nothing fails
  for want of it. What gives it its value is that it predates the model's
  answer, so if it was written or tidied up afterwards, say so in `meta.yaml`
  rather than letting it look like a prior.
- **After the loop.** Write your own account of how the model behaved while
  being corrected, in the problem's `README.md`. Not a test, not a gate, and
  nothing else in the method produces it: whether a concession was persuasion or
  just the cooperative move is a judgement only the person in the conversation
  can make, and it is gone a week later. One honest paragraph, or nothing if
  there was nothing to say.
- **Ground truth.** Where an external check exists — a professor's correction,
  an answer key, a measurement — record it in `meta.yaml` along with *when* it
  arrived relative to the loop. Ground truth that arrived mid-loop shaped the
  later rounds and cannot also be used to validate them.
- **Stopping rule.** Stop when a full audit round returns no BLOCKER and no MAJOR.
- **Escalation.** At round 4, stop and hand the problem to a human regardless of
  verdict. A loop that has not converged in three rounds is not converging.
- **Thrash detector.** If a finding reappears that was recorded as resolved two
  rounds earlier, halt the loop and log it. Recurrence means the two models
  disagree about a fact, and no further rounds will settle it.
- **Frozen list.** Each audit publishes the sections it verified as correct.
  Those may not be rewritten in the next round without a new finding against them.

## 7. Writing conventions for the final document

- Natural prose. No `\emph`, no bolded keyword openers, no bulleted summaries
  standing in for argument.
- Intermediate algebraic steps are written out even when they are easy. The
  reader should never have to reconstruct a line.
- Every symbol is defined at first use, and a symbol table appears at the front.
- Equations that are referred to later are numbered.

## 8. Identifiers

- Problems: `P007`, folder `problems/P007-short-slug/`.
- Rounds: `k = 1, 2, 3, …`; `answer-1.md` is the first answer, audited by
  `audit-report-1.md`, which produces `corrector-prompt-1.md`, which produces
  `answer-2.md`.
- Findings: `F<round>.<n>`, e.g. `F2.3`. Finding ids are stable across the whole
  problem so that a rebuttal in round 3 can refer to `F1.4`.
===== END FILE =====
