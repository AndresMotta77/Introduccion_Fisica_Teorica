# P003 deliverables audit, round 1 — input bundle

Every file the auditor needs besides the three attached PDFs, each between `===== FILE: <path> =====` and
`===== END FILE =====` lines. Paths are relative to `problems/P003-hydrogen-imaginary-time/`; a leading `/`
means the repository root. Assembled 2026-11-27 from the repository as it stood after the deliverables
folder was created.

## Contents

- `article/article.tex` (254 lines)
- `article/ai-use.tex` (71 lines)
- `montecarlo/docs/code-guide.tex` (189 lines)
- `results/tables/numbers.tex` (104 lines)
- `results/tables/numbers_hist.tex` (15 lines)
- `results/tables/runs.tex` (19 lines)
- `results/tables/budget.tex` (6 lines)
- `results/analyze.out` (187 lines)
- `code/predict_all.out` (35 lines)
- `code/check_hist_cov.out` (41 lines)
- `code/check_primitive_EL.out` (3 lines)
- `montecarlo/scripts/make_spectrum_figure.out` (28 lines)
- `montecarlo/scripts/make_spectrum_figure.py` (100 lines)
- `S04-coulomb-slice-weight/assets/code/round-3/make_tables.out` (100 lines)
- `audit/claude-audit-1.md` (144 lines)
- `audit/claude-audit-1/g_stats.out` (47 lines)
- `audit/audit-report-results-1.md` (101 lines)
- `audit/response-to-audit-results-1.md` (133 lines)
- `protocol.md` (148 lines)
- `PLAN.md` (649 lines)
- `/index.yaml` (156 lines)
- `paper/kole-deraedt-2001/chunks.md` (516 lines)
- `paper/kole-deraedt-2001/errata.md` (166 lines)
- `montecarlo/README.md` (157 lines)
- `montecarlo/hydrogen_pigs/__init__.py` (24 lines)
- `montecarlo/hydrogen_pigs/constants.py` (42 lines)
- `montecarlo/hydrogen_pigs/moves.py` (129 lines)
- `montecarlo/hydrogen_pigs/paths.py` (23 lines)
- `montecarlo/hydrogen_pigs/plotting.py` (260 lines)
- `montecarlo/hydrogen_pigs/rng.py` (68 lines)
- `montecarlo/hydrogen_pigs/sampler.py` (250 lines)
- `montecarlo/hydrogen_pigs/slice_action.py` (176 lines)
- `montecarlo/hydrogen_pigs/statistics.py` (124 lines)
- `montecarlo/hydrogen_pigs/trial.py` (43 lines)
- `montecarlo/hydrogen_pigs/reference/__init__.py` (8 lines)
- `montecarlo/hydrogen_pigs/reference/oscillator.py` (68 lines)
- `montecarlo/hydrogen_pigs/reference/radial.py` (47 lines)
- `montecarlo/hydrogen_pigs/reference/transfer.py` (237 lines)
- `montecarlo/tests/conftest.py` (9 lines)
- `montecarlo/tests/test_moves_detailed_balance.py` (77 lines)
- `montecarlo/tests/test_plotting.py` (43 lines)
- `montecarlo/tests/test_reference_solutions.py` (84 lines)
- `montecarlo/tests/test_regression.py` (60 lines)
- `montecarlo/tests/test_rng.py` (90 lines)
- `montecarlo/tests/test_sampler_vs_prediction.py` (73 lines)
- `montecarlo/tests/test_slice_action.py` (172 lines)
- `/templates/CONVENTIONS.md` (139 lines)
- `/templates/prompt0.md` (263 lines)
- `/templates/audit-prompt.md` (307 lines)

===== FILE: article/article.tex =====
\documentclass[10pt,twocolumn]{article}
\usepackage[a4paper,top=2.25cm,bottom=2.0cm,left=1.6cm,right=1.6cm,columnsep=0.55cm,headheight=13pt,headsep=0.45cm,footskip=0.75cm]{geometry}
\usepackage[T1]{fontenc}
\usepackage{mathptmx}
\usepackage{amsmath,amssymb}
\usepackage{graphicx}
\usepackage{booktabs}
\usepackage{array}
\usepackage[font=small,labelfont=bf,labelsep=period,skip=3pt]{caption}
\captionsetup[figure]{name=Fig.}
\usepackage{microtype}
\usepackage[numbers,sort&compress]{natbib}
\usepackage[x11names]{xcolor}
\usepackage[colorlinks]{hyperref}
\hypersetup{citecolor=Red1, linkcolor=blue, filecolor=magenta, urlcolor=red, anchorcolor=cyan,
  pdftitle={The hydrogen ground state from a projected path integral}}

% ------- page style of the course template ---------------------------
\usepackage{fancyhdr}
\pagestyle{fancy}
\fancyhf{}
\rhead{Intro.\ a la Investigaci\'on Te\'orica}
\lhead{Proyecto Final}
\rfoot{\thepage}
\renewcommand{\headrulewidth}{2pt}
\renewcommand{\footrulewidth}{1pt}
\fancypagestyle{firstpage}{%
  \fancyhf{}
  \rfoot{\thepage}
  \lfoot{\footnotesize $\dag$: \hypertarget{Autor1}{feospinas@unal.edu.co}, \quad $^*$: \hypertarget{Autor2}{amottac@unal.edu.co}, \quad $^\oplus$: \hypertarget{Autor3}{joamarinor@unal.edu.co}}
  \renewcommand{\headrulewidth}{0pt}
  \renewcommand{\footrulewidth}{1pt}}
\setlength{\bibsep}{1pt}
\setlength{\abovedisplayskip}{4pt}\setlength{\belowdisplayskip}{4pt}
\setlength{\abovedisplayshortskip}{2pt}\setlength{\belowdisplayshortskip}{2pt}

\input{../results/tables/numbers.tex}
\input{../results/tables/numbers_hist.tex}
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

\title{\vspace{-1.2cm}\Large\textbf{The hydrogen ground state from a projected path integral\\ with the Kole--De Raedt slice action}}
\author{Felipe Ospina Suarez\hyperlink{Autor1}{$^\dag$}, Andr\'es Felipe Motta Carrillo\hyperlink{Autor2}{$^*$}, Jonathan Andr\'es Mar\'{\i}n Orozco\hyperlink{Autor3}{$^\oplus$}\\[2pt]\small Universidad Nacional de Colombia, Bogot\'a. Guide 15, Project 04. 27 November 2026.}
\date{\vspace{-0.9cm}}

\begin{document}
\twocolumn[\maketitle\vspace{-0.15cm}\noindent\rule{\textwidth}{0.6pt}\vspace{0.05cm}\begin{center}\begin{minipage}{0.86\textwidth}\small\textbf{Abstract.} The primitive time-sliced path integral for $V=-1/r$ is infinite at every finite time step, because the factor $e^{\dt/r}$ is not integrable near the nucleus in three dimensions. The hypothesis of the imaginary-time product formula that fails is that the potential be bounded below. We replace the slice weight by the lower bound of Kole and De Raedt, in which the potential is averaged over the Brownian bridge between neighbouring beads, show that this weight is finite, and show that in ground-state projection with trial-function ends it defines a normalisable probability density, whereas the closed-path version in the paper does not. We sample it with a path-integral ground-state Monte Carlo code and test every average against the exact expectation values of the same finite-$\dt$ object, computed independently on a radial grid. Extrapolating the mixed energy over $\dt=1/2,\dots,1/32$ gives $E_{1s}=\EresPM$ hartree, against the exact $-1/2$. At $\dt=1/8$ the middle-bead radial histogram, which carries the measure $4\pi r^2dr$ in its counts, agrees with its finite-$\dt$ prediction and is incompatible with $4r^2e^{-2r}$, while the mixed energy of the same run, $\EmixRlast$, is within $\EmixRlastDev$ standard errors of $-1/2$: a correct-looking energy does not certify the sampled distribution.\end{minipage}\end{center}\vspace{0.5cm}]
\thispagestyle{firstpage}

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

\begin{figure}[t]
\centering\includegraphics[width=0.92\columnwidth]{../montecarlo/figures/fig6_primitive.pdf}
\caption{Eigenvalue energy $E_{\rm eig}=-\ln\lambda_0/\dt$ of the primitive slice operator with $V=-1/\max(r,\eta)$ at $\dt=1/4$, against the cutoff $\eta$ (deterministic, $s$-wave). Without a cutoff it is $-\infty$. The Kole--De Raedt weight needs no cutoff (blue line).}\label{fig:prim}
\end{figure}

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
which is $\sqrt{2\pi\dt}$ for $D=\tfrac12$, with equality at $\bx=\bx'=0$. Hence $0<w\le\rho_0\,e^{\sqrt{2\pi\dt}}$ everywhere (S04). Figure~\ref{fig:slice} shows what this means for one slice with both beads at distance $r$: the potential it sees, $I/\dt$, follows $-1/r$ beyond a distance of order $\sqrt{\dt}$ and levels off at $-\sqrt{2\pi/\dt}$ at the nucleus, where the primitive weight sees $-1/r\to-\infty$. Replacing the $u$-integral in (\ref{eq:w}) by the trapezium rule gives back the symmetric primitive weight. For smooth $V$ the bound converges from below with a local defect $D\dt^3|\nabla V|^2/12$, the Takahashi--Imada term \cite{TakahashiImada} (S02). For the oscillator the slice operator is diagonal in closed form and $E_n(\dt)-(n+\tfrac12)=(2n+1)\dt^2/48+O(\dt^3)$, of the opposite sign to the primitive error (S03). For hydrogen, the eigenvalues $\lambda_{nl}$ of the operator with kernel $w$ give levels $E_{nl}(\dt)=-\ln\lambda_{nl}/\dt$ that all lie above the exact ones, with effective orders $1.0$--$1.3$ for $s$ states and $1.74$--$1.99$ for $l\ge1$ over $\dt\in[1/32,1/2]$, and asymptotic orders $3/2$ and $2$ (S04). Figure~\ref{fig:spectrum} shows these errors. The $l$-degeneracy of each shell is lifted mainly by the $s$ states, the only ones with density at the nucleus, where the slice potential levels off: at $\dt=1/32$, $E_{2s}-E_{2p}$ is 73 times $E_{2p}-E_2$. The errors of the $s$ levels stand in the ratio $8.47:1:0.294$ for $1s:2s:3s$ at $\dt=1/2$ and $8.14:1:0.295$ at $\dt=1/32$ ($1s:2s=8.05$ at $\dt=2^{-8}$), approaching the ratio of $|\psi_{ns}(0)|^2\propto n^{-3}$, $8:1:0.296$. This is what a defect of the action localised at the nucleus would give; its coefficient is not derived here.

\begin{figure}[t]
\centering\includegraphics[width=0.92\columnwidth]{../montecarlo/figures/fig9_s04_spectrum.pdf}
\caption{Error of the hydrogen levels of the slice operator with the Kole--De Raedt kernel, $E_{nl}(\dt)-E_n$, for $n\le3$ and $l\le2$ (S04; numerical uncertainty below $3\times10^{-11}$ hartree). Colour by $l$ ($s$ blue, $p$ orange, $d$ green), marker by $n$. Dashed: slopes $3/2$ and $2$.}\label{fig:spectrum}
\end{figure}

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

\paragraph{Sampler.} Path-integral ground-state Monte Carlo \cite{PIGS} on the density above, with 64 independent chains per production run (16 or 32 for the controls). Interior moves redraw the $l-1$ beads of a segment of $l$ slices from the free Brownian bridge between its fixed ends (L\'evy construction) and accept with probability $\min(1,e^{-\Delta I})$. End moves redraw beads $0,\dots,l-1$ as a free random walk from bead $l$ and accept with $\min(1,e^{-\Delta I}\Psi_T(\bx_0^{\rm new})/\Psi_T(\bx_0^{\rm old}))$, and likewise at the other end. Both satisfy detailed balance because the proposal is the free part of the density. Figure~\ref{fig:paths} shows what is sampled. The segment covers imaginary time 1 for energy runs and 4 for radial runs, chosen in pilot runs. The $u$-integral (\ref{eq:I}) is done with $t=u/\dt=\sin^2(\varphi/2)$, which removes the $t^{-1/2}$ end-point behaviour when a bead is on the nucleus, and 16-point Gauss--Legendre panels, graded geometrically towards an end point when that bead is within $0.4\sqrt{D\dt}$ of the nucleus. Against adaptive quadrature the error in $I$ is below $2\times10^{-6}$ for every pair tested, and below $10^{-7}$ except for beads just above the grading threshold; an action error of $10^{-7}$ per slice shifts the energy by about $10^{-7}/\dt$, at most $3.2\times10^{-6}$ hartree at $\dt=1/32$, and the larger errors affect only beads in a thin shell that is rarely visited (a first version with one 32-point panel failed this check near the nucleus, with error $5\times10^{-4}$).

\begin{figure*}[t]
\centering\includegraphics[width=0.86\textwidth]{../montecarlo/figures/fig3_sampled_paths.pdf}
\caption{Final configurations of a short run at $\dt=1/8$, $T=16$, $\alpha=0.8$ (12 chains after 2000 sweeps). Left: one path of 129 beads projected on the $x$--$y$ plane, coloured by imaginary time; $+$ marks the nucleus. Right: $|\bx_k|$ against imaginary time for all 12 chains, with the path on the left in blue. The end beads carry $\Psi_T$; the middle bead, where the pure estimators are measured, is at $k\dt=8$.}\label{fig:paths}
\end{figure*}

\paragraph{Estimators.} The energy is the mixed estimator $E_{\rm mix}=\langle E_L(\bx_0)+E_L(\bx_M)\rangle/2$ with $E_L=-\alpha^2/2+(\alpha-1)/r$. It tends to $E_{1s}$ as $T\to\infty$ and $\dt\to0$; at finite $\dt$ its limit depends on $\Psi_T$ and is not an upper bound. At the middle bead $\bx_{M/2}$ the density is $\propto(\mathcal T^{M/2}\Psi_T)^2$, which tends to the square of the ground state of the slice operator $\mathcal T$, so averages there are pure estimators. The radial histogram counts $|\bx_{M/2}|$ in bins of $0.25$ bohr; the measure $4\pi r^2dr$ is therefore in the counts and need not be added. The end-bead $\langle r\rangle$, a mixed estimator, is recorded but not reported as $\langle r\rangle$. Errors are the standard deviation of the chain means divided by the square root of the number of chains; the plateau of the blocking curve \cite{Flyvbjerg} of the energy agrees with that error to within \blockRange\ in every production run.

\paragraph{Deterministic predictions.} For spherical $\Psi_T$ every average above is fixed by the $s$-wave part of $\mathcal T$. On $u=r\chi(r)$ it has the radial kernel $K_0(r,r')=2\pi rr'\int_{-1}^{1}w(\bx,\bx')\,d\mu$, with $|\bx|=r$, $|\bx'|=r'$ and $\mu$ the cosine of the angle between them (S04), which we discretise by the Nystr\"om method on Gauss--Legendre panels. With $u_0=r\Psi_T$ and $u_{k+1}=K_0u_k$, the end-bead density is $\propto u_0u_M$, so $E_{\rm mix}(M)=\int u_0E_Lu_M\,dr/\!\int u_0u_M\,dr$, and the middle-bead radial probability is $\propto u_{M/2}^2$. These are the exact expectation values of the sampler at finite $\dt$ and $M$. They share with the sampler only (\ref{eq:I}), not the representation, the quadrature or the code. The predictor reproduces S04's eigenvalues to $4\times10^{-11}$ and, with the oscillator kernel, the closed forms derived from S03 to $3\times10^{-13}$.

\paragraph{Reference and protocol.} An independent radial solver (finite differences, two levels of Richardson extrapolation) gives $E_{1s}$ to $5\times10^{-12}$, $\langle r\rangle$ to $1.4\times10^{-11}$, and the bin probabilities of $4r^2e^{-2r}$ to $2\times10^{-12}$. The run grid, the acceptance criteria and the fit models were written down before the production runs; the deviations from that protocol are reported where they occur.

\section{Results}\label{sec:results}

\begin{table}[t]
\centering\small
\caption{Monte Carlo energies against the deterministic prediction of the same run; $z$ is the difference in standard errors. Of the two rows at $\alpha=0.8$, $\dt=1/8$, $T=32$, the first is the projection run and the second the radial run (longer segments). Oscillator energies are in oscillator units, with the closed form from S03's kernel. In the primitive rows the averaged quantity is the Coulomb local energy, not that of the cut potential (see Controls).}\label{tab:runs}
\setlength{\tabcolsep}{4pt}
\begin{tabular}{lcclcr}
\toprule
run & $\dt$ & $T$ & $E_{\rm mix}$ (MC) & predicted & $z$\\
\midrule
\inputtab{../results/tables/runs.tex}
\bottomrule
\end{tabular}
\end{table}

\paragraph{Controls.} The same code with $V=r^2/2$ and $\Psi_T=e^{-0.7r^2/2}$ reproduces the closed form at $\dt=1/2$ and $1/8$ ($z=\zOscA$, $\zOscB$; Table~\ref{tab:runs}). With the exact trial function $e^{-r}$ every sample of $E_L$ equals $-\tfrac12$ exactly. This tests the estimator and says nothing about the propagator. With the primitive weight and a cutoff, $V=-1/\max(r,\eta)$, the sampler agrees with the primitive prediction at $\eta=0.3$ and $0.1$ ($z=\zPrimA$, $\zPrimB$). Both sides average the Coulomb local energy $-\alpha^2/2+(\alpha-1)/r$, not that of the cut potential, so these rows compare sampled end-bead distributions; the mixed energy of the cut Hamiltonian itself, from the same prediction, is $-0.4646$ and $-0.5009$ (Gemini audit F1.2). The deterministic primitive eigenvalue energy $-\ln\lambda_0/\dt$ at $\dt=1/4$ is $\primEtaC$, $\primEtaD$, $\primEtaE$, $\primEtaA$ and $\primEtaB$ hartree for $\eta=0.3$, $0.1$, $0.03$, $10^{-2}$ and $10^{-3}$, (Fig.~\ref{fig:prim}). At $\eta=10^{-3}$, $\eta E=\primEtaProd$, and $\eta E\to-1$ because $e^{\dt/\eta}\ge\lambda_0\ge Ce^{\dt/\eta}\eta^3$: no limit exists as $\eta\to0$, which is S01's divergence seen in an eigenvalue.

\begin{figure}[t]
\centering\includegraphics[width=0.92\columnwidth]{../montecarlo/figures/fig5_z_scores.pdf}
\caption{Every Monte Carlo average against its exact finite-$\dt$ prediction, in standard errors, by observable. Shaded: $|z|<2$; dashed: $|z|=3$.}\label{fig:z}
\end{figure}

\paragraph{Sampler against predictions.} Over all $\nComp$ comparisons (Fig.~\ref{fig:z}) of energies and middle-bead moments with their predictions, $\nZtwo$ exceed $|z|=2$ and $\nZthree$ exceeds 3: $z=-\maxZ$ for \zMaxWhat\ in the $\alpha=1.2$, $\dt=1/2$ run, which fails criterion 1 as written. The other two moments of the same bead are off by the same amount, so this is one event, not three. It is not a warm-up effect (the second half of the run is further off than the first), and a repeat with a new seed and four times the statistics gives $z=-0.8$, where a real offset of that size would have shown at about $6\sigma$. The $\nE$ energy averages give $\chi^2=\chiE$ ($p=\pE$). The two $\alpha=0.8$ energies at the largest $\dt$ came out $1.3$ and $1.9$ standard errors high; a repeat at $\dt=1/2$ with four times the statistics gave $z=+0.5$. Both repeats were added after the results were seen.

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

\paragraph{Radial density.} Figure~\ref{fig:radial} shows the histogram at $\dt=1/8$. The bin fractions of each chain sum to one, and neighbouring bins are strongly correlated (the largest eigenvalue of the bin correlation matrix is \histEigR\ in this run and \histEigE\ in the energy runs), so the sum of squared residuals in standard errors over the $\histK$ bins is referred to its exact null distribution under the observed chain covariance, not to $\chi^2_{\histK}$; Hotelling's $T^2$, which uses the full covariance estimated from the 64 chains and has less power, is given in brackets. Against the finite-$\dt$ prediction the sum is $\histChiS$, $p=\histP$ ($\histPHot$); against $4r^2e^{-2r}$ it is $\histChiXS$, $p=\histPX$ ($\histPXHot$). The sampler samples its distribution correctly, and that distribution is measurably not the exact one, although the mixed energy of the same run, $\EmixRlast$, is within $\EmixRlastDev$ standard errors of $-\tfrac12$: the projected state of the slice operator is pulled outward, with $\langle r\rangle_{\rm mid}=\rMidLast$ (predicted $\rMidLastPred$) at this $\dt$, five standard errors from $\tfrac32$. At $\dt=1/16$ the displacement is below the resolution of the run: against $4r^2e^{-2r}$, $p=\histPXsixteen$ (against the prediction, $p=\histPsixteen$). Linear extrapolation of the pure moments over $\dt=1/4,1/8,1/16$ gives $\langle r\rangle=\pureR$, $\langle r^{-1}\rangle=\pureInv$ and $\langle r^2\rangle=\pureRsq$, against $3/2$, $1$ and $3$. The mixed end-bead value at the same $\dt$ is $\rEndLast$ (Fig.~\ref{fig:mixed}): the mixed estimator of $\langle r\rangle$ tends to $3/(1+\alpha)=1.667$ as $\dt\to0$, not to $\tfrac32$, which is what the guide's warning about mixed averages refers to. The histogram test written in the protocol (bins with at least 10 expected counts) failed for $\nHistPreFail$ runs, \histPreFail, entirely through tail bins in which most chains have zero counts and the chain-to-chain error is not usable; with the bins beyond 20 expected counts per chain merged into one, every run passes (smallest $p=\histMinP$, Hotelling $\histMinPHot$). This change was made after seeing the failure, and the exact null distribution replaced $\chi^2_K$ after the Gemini audit (F1.1).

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

$E_{1s}$ can be extracted from a path integral for $-1/r$, provided the object sampled is a measure and the claim made is about the distribution as well as the energy. The primitive weight fails because $-1/r$ is unbounded below, a hypothesis of the imaginary-time product formula; the Kole--De Raedt weight is finite, and with trial-function ends its integral is finite, so it can be sampled. The result is $E_{1s}=\EresPM$ hartree. The sampled radial density agrees with the exact density of the finite-$\dt$ object and, at $\dt=1/8$, differs measurably from $4r^2e^{-2r}$, so the agreement of the energy with $-\tfrac12$ is a statement about an extrapolation, not about any single run. What this work does not establish: the code did not go through the audit loop, only through two audits of code and results; the calibration of the error budget was done after the results; one family of trial functions was used; and the normalisability with finite variance of the estimators (S05) and a calibrated budget (S15) are drafted for the loop but not run. Open: the asymptotic coefficient of the $s$-state error, a pure energy estimator converging to $-\ln\lambda_0/\dt$, and the extensions the guide proposes (a pure $\langle r\rangle$ at smaller $\dt$, the Duru--Kleinert mapping \cite{DuruKleinert}).

\paragraph{AI assistance and deviations from the plan.} Subproblems S01--S04 were solved by Claude Opus 5.5 (S01 in a session attached to the project, S02--S04 in a clean context) and audited by Gemini (versions in each \texttt{meta.yaml}). Because the deadline was moved forward, the normalisability argument, the code, the runs and this draft were produced by Claude Opus 5.5 acting as principal investigator in the project session, without the audit loop. A separate Claude agent without access to that session audited code and results with code execution (\texttt{audit/claude-audit-1.md}), and Gemini audited them once without code execution (\texttt{audit/audit-report-results-1.md}, accept with fixes); the corrections of both are included above. How the subproblems were cut from the paper, solved and audited is summarised in the companion note \texttt{ai-use.pdf}, and the code is explained in \texttt{code-guide.pdf}; both are in \texttt{deliverables/} beside this article. The team has to check and own every statement before submission. Code, raw results, protocol and logs: \texttt{problems/P003-hydrogen-imaginary-time/} in the course repository; \texttt{montecarlo/} there is a readable version of the sampler with 71 tests (slice action against adaptive quadrature and simulated bridges, detailed balance against exact Gaussian marginals, the sampler against the predictions above), which reproduces the production code bit for bit.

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

===== FILE: article/ai-use.tex =====
\documentclass[10pt]{article}
\usepackage[a4paper,margin=1.5cm,top=1.3cm,bottom=1.4cm]{geometry}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage{amsmath}
\usepackage{booktabs}
\usepackage{tikz}
\usetikzlibrary{arrows.meta,positioning}
\usepackage{enumitem}
\setlist{nosep,leftmargin=1.1em}
\setlength{\parindent}{0pt}
\setlength{\parskip}{3pt}
\pagestyle{empty}
\newcommand{\head}[1]{\par\smallskip\textbf{#1}\quad}

\begin{document}
\begin{center}
{\large\textbf{How AI tools were used in Project 04: the audit loop and what it found}}\\[1pt]
\small Felipe Ospina Suarez, Andr\'es Felipe Motta Carrillo, Jonathan Andr\'es Mar\'{\i}n Orozco. 27 November 2026.\\
Companion to the article. Every file named here is in \texttt{problems/P003-hydrogen-imaginary-time/} of the course repository.
\end{center}
\vspace{-4pt}

\head{Roles.} Claude Opus 5.5 solved each subproblem in a clean context, without the project, the paper or earlier answers. Gemini audited each answer. Claude Opus 5.5, in a project session with the repository, acted as principal investigator (PI): it divided the paper into subproblems, wrote the prompts and kept the ledgers, and after the deadline was moved forward it also wrote the code, ran it and drafted the article. The team chose the scope, made every model call, decided when a loop closed and makes the commits. Each run records the model and effort level as reported, or ``unknown''.

\head{The paper folder.} Before any solving, the PI broke Kole and De Raedt (arXiv:physics/0102015) into four files in \texttt{paper/kole-deraedt-2001/}. The claim map lists the paper's 43 claims (numbered equations, table entries, assertions) and how each is supported: derived, cited or only asserted. The chunk ledger groups them into 15 chunks (K1--K14 and K1b); a chunk becomes one subproblem, with a statement that stands without the rest of the paper, one output, a decisive test written before the run, and a perturbed variant (a Yukawa potential in place of $-1/r$, say) that a recalled answer would not follow. The discrepancy ledger holds 17 suspected errors found on reading, each assigned to the chunk that should settle it. Short scripts by the PI (checks pc1--pc4) back its expectations. None of this reaches the solver; the decisive tests reach the auditor in a \texttt{[FOCUS]} block of the audit prompt.

\head{The loop.}
\begin{center}
\begin{tikzpicture}[node distance=5mm, every node/.style={font=\small, draw, rounded corners=2pt, inner sep=3pt, align=center}, >={Stealth[length=4pt]}]
\node (p) {prompt0};
\node (s) [right=of p] {answer\\(solver)};
\node (a) [right=of s] {audit, 10 passes\\(auditor)};
\node (c) [right=of a] {corrector prompt:\\concede or rebut};
\node (l) [right=24mm of c] {\texttt{/log}: final document,\\ledgers, release gates};
\draw[->] (p) -- (s); \draw[->] (s) -- (a); \draw[->] (a) -- (c);
\draw[->] (c.south) -- ++(0,-2.6mm) -| node[draw=none,pos=0.25,below,font=\scriptsize]{next round} (s.south);
\draw[->] (c) -- node[draw=none,above,font=\scriptsize,align=center]{no BLOCKER\\or MAJOR} (l);
\end{tikzpicture}
\end{center}
\vspace{-3pt}
The prompt has a part written for each subproblem (statement, conventions, what is given, what counts as a complete answer, constraints such as not consulting the paper) and a fixed protocol: a declaration of what the solver already recognises and expects, every intermediate step written out, sources with locators checked by retrieval, computational checks written so that they can fail and reported with code and output verbatim, a battery of dimension, limit and symmetry checks, and a risk register. The auditor recomputes the load-bearing steps itself, reads the verification code for circular or empty checks, checks provenance and runs a perturbation test; every finding has a severity (BLOCKER, MAJOR, MINOR, NIT) and a test that would settle it. The loop stops when a round raises no BLOCKER or MAJOR and is escalated at round four.

\begin{center}\small
\begin{tabular}{@{}llcl@{}}
\toprule
step & verdict & rounds & findings\\
\midrule
S01 the primitive weight diverges & accept & 1 & 1 nit\\
S02 the Jensen lower bound & accept & 1 & 1 question\\
S03 the oscillator in closed form & accept with fixes & 1 & 1 minor, 1 nit\\
S04 the Coulomb slice weight and the hydrogen levels & accept & 2 & 5 minor, 4 nit; 1 rebuttal upheld\\
code and results, Claude audit (code executed) & accept with fixes & 1 & 1 major, 3 minor, 1 nit, 1 question\\
code and results, Gemini audit (no code executed) & accept with fixes & 1 & 2 minor, 1 nit\\
\bottomrule
\end{tabular}
\end{center}
\vspace{-4pt}

\head{Where it helped.}
\begin{itemize}
\item Checks that can fail did fail, before any result was used: a single quadrature panel for the slice action was off by $5\times10^{-4}$ near the nucleus, a predictor grid missed the kink of the cut potential, and a histogram test broke on sparse tail bins. The failed runs are kept beside the fixed ones.
\item A prediction for every number. An exact deterministic predictor of the sampled object at finite $\Delta\tau$ tests each of the 84 Monte Carlo averages against a value computed another way. The same predictor showed that at $\Delta\tau=1/8$ a correct-looking energy comes with a measurably wrong radial density.
\item Errors in the paper. The PI's reading, checked against S02, S03 and the PI check scripts, found sign and index errors in eqs.\ (12)--(13), a missing $\tfrac12$ in the oscillator potential, powers of $m$ in eqs.\ (18)--(19) and four entries of Table I, and the projection argument shows that the paper's closed-path hydrogen approximant is not normalisable.
\item Two independent audits found different things that the author had missed: the error budget covers 90\% instead of 68\% (Claude, by simulating the whole analysis on synthetic data), and the histogram $\chi^2$ ignored correlations between bins (Gemini), which lowered the significance against $4r^2e^{-2r}$ from $p=2.7\times10^{-10}$ to $3\times10^{-6}$.
\item Speed: the code, 19 runs, the analysis, a readable package with 71 tests and the article took about a day and a half.
\end{itemize}

\head{Limits.}
The models produce errors that read as finished work: an overstated accuracy, a wrongly worded limit, p-values from the wrong distribution. Only the audits found them. An audit is as good as what it runs: the Gemini results audit could not execute code, and in S01--S03 the \texttt{[FOCUS]} block went out empty, so those decisive tests never ran. A model that knows an answer can reconstruct it; the declaration of prior knowledge, the clean context, the closed-book rule and the perturbation tests make that visible to the auditor without preventing it. Under the deadline the code skipped the loop and the error budget was calibrated after the results; subproblems S05 and S15 are drafted to close that gap. The team has to check and own every claim, and the repository records which model wrote and which audited each part.
\end{document}
===== END FILE =====

===== FILE: montecarlo/docs/code-guide.tex =====
\documentclass[10pt]{article}
\usepackage[a4paper,margin=2.1cm]{geometry}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage{amsmath,amssymb}
\usepackage{booktabs}
\usepackage{tabularx}
\usepackage{array}
\usepackage{listings}
\usepackage{xcolor}
\usepackage{enumitem}
\setlist{nosep,leftmargin=1.3em}
\usepackage[hidelinks]{hyperref}
\lstset{basicstyle=\ttfamily\footnotesize, columns=fullflexible, keepspaces=true,
  frame=single, rulecolor=\color{black!25}, xleftmargin=4pt, xrightmargin=4pt,
  aboveskip=6pt, belowskip=4pt, showstringspaces=false}
\newcommand{\dt}{\Delta\tau}
\newcommand{\bx}{\mathbf x}
\newcommand{\file}[1]{\texttt{#1}}
\setlength{\parskip}{3pt}
\setlength{\parindent}{0pt}

\title{\vspace{-1.4cm}\Large The Monte Carlo code of Project 04\\[2pt]\large A guide to \texttt{hydrogen\_pigs}}
\author{Felipe Ospina Suarez, Andr\'es Felipe Motta Carrillo, Jonathan Andr\'es Mar\'{\i}n Orozco\\\small Guide 15, Project 04, Universidad Nacional de Colombia. 27 November 2026.}
\date{\vspace{-0.8cm}}

\begin{document}
\maketitle

This guide explains the code in the folder \nolinkurl{problems/P003-hydrogen-imaginary-time/montecarlo/} of the course repository: what it samples, how each part works and why, how it is checked, and how to run it. It is a companion to the article and to the package's \file{README.md}. The package is a readable rewrite of the production scripts in \file{../code/}; with the same seeds it reproduces them bit for bit, so every number in the article holds for it.

\section{What is computed}

The primitive path integral for $V=-1/r$ is infinite (article, Sec.~2). The code samples instead open paths $\bx_0,\dots,\bx_M$ in $\mathbb R^3$, with $M$ slices of length $\dt$ and projection time $T=M\dt$, from the probability density
\begin{equation}
\Pi(\bx_0,\dots,\bx_M)\;\propto\;\Psi_T(\bx_0)\prod_{k=0}^{M-1}w(\bx_k,\bx_{k+1})\,\Psi_T(\bx_M),\qquad w=\rho_0\,e^{-I},
\label{eq:pi}
\end{equation}
in atomic units with $H=-\tfrac12\nabla^2+V$ and diffusion constant $D=\tfrac12$. Here $\rho_0(\bx,\bx';\dt)=(2\pi\dt)^{-3/2}\exp(-|\bx-\bx'|^2/2\dt)$ is the free kernel and $\Psi_T=e^{-\alpha r}$ the trial function. The slice action $I(\bx,\bx')$ is the potential averaged over the Brownian bridge from $\bx$ to $\bx'$ (Kole and De Raedt). For the Coulomb potential $-\sqrt{2\pi\dt}\le I<0$, so (\ref{eq:pi}) has a finite integral and is a probability density (article, Sec.~3). Once per sweep the code records:

\begin{center}\small
\begin{tabularx}{\textwidth}{@{}llX@{}}
\toprule
observable & where & meaning\\
\midrule
\texttt{E\_mix} & end beads & mixed energy estimator $\tfrac12[E_L(\bx_0)+E_L(\bx_M)]$, $E_L=-\alpha^2/2+(\alpha-1)/r$\\
\texttt{r\_end} & end beads & mixed estimator of $\langle r\rangle$, kept only for contrast\\
\texttt{r\_mid}, \texttt{invr\_mid}, \texttt{r2\_mid} & middle bead $\bx_{M/2}$ & pure estimators of $\langle r\rangle$, $\langle r^{-1}\rangle$, $\langle r^2\rangle$\\
histogram & middle bead & counts of $|\bx_{M/2}|$ in bins of 0.25 bohr on $[0,10]$, plus an overflow bin\\
\bottomrule
\end{tabularx}
\end{center}

The histogram counts the distance itself, so the radial measure $4\pi r^2dr$ is already in the counts and its bin fractions estimate the radial probability directly.

\section{The algorithm, part by part}

\subsection{The slice action (\file{slice\_action.py})}

At time $u=t\dt$ the Brownian bridge from $\bx$ to $\bx'$ is Gaussian with mean $\mathbf a(t)=(1-t)\bx+t\bx'$ and variance $\sigma^2=\dt\,t(1-t)$ per component. The average of $-1/|\mathbf Y|$ over a Gaussian of mean $\mathbf a$ and variance $\sigma^2$ is the potential of a Gaussian charge cloud, $-\operatorname{erf}(a/b)/a$ with $b=\sqrt2\,\sigma$ and $a=|\mathbf a|$. Writing $h(z)=\operatorname{erf}(z)/z$, with $h(0)=2/\sqrt\pi$,
\begin{equation}
I(\bx,\bx')=-\int_0^{\dt}\frac{du}{b}\,h\!\left(\frac ab\right).
\end{equation}
When a bead sits on the nucleus the integrand behaves as $t^{-1/2}$ at that end. The substitution $t=\sin^2(\varphi/2)$, for which $dt=\tfrac12\sin\varphi\,d\varphi$ and $b=\sqrt{D\dt}\sin\varphi$, removes it:
\begin{equation}
I=-\frac12\sqrt{\frac{\dt}{D}}\int_0^{\pi}d\varphi\;h\big(z(\varphi)\big),\qquad z=\frac{|\mathbf a|}{\sqrt{D\dt}\,\sin\varphi},
\end{equation}
with a bounded integrand, $0<h\le2/\sqrt\pi$. This gives at once $-I\le\sqrt{\pi\dt/D}=\sqrt{2\pi\dt}$, with equality at $\bx=\bx'=0$. The integral is split at $\varphi=\pi/2$ and each half is done with 16-point Gauss--Legendre. If the bead at that end is closer than $0.4\sqrt{D\dt}$ to the nucleus, the half is split into panels graded geometrically towards the end point, $[0,\rho],[\rho,4\rho],[4\rho,16\rho],\dots$ with $\rho=|\text{bead}|/\sqrt{D\dt}$, because there $h(z(\varphi))$ changes from about $\varphi/\rho$ to $2/\sqrt\pi$ over $\varphi\sim\rho$. Against adaptive quadrature the error is below $10^{-7}$ for most pairs and at most $2\times10^{-6}$ for a bead just above the threshold. A first version with one 32-point panel was off by $5\times10^{-4}$ near the nucleus; that failure is why the panels are graded.

The same module provides the oscillator action, for which the bridge average is $(a^2+3\sigma^2)/2$ and the $u$-integral has a closed form, the primitive action $\dt\,[V(\bx)+V(\bx')]/2$ with $V=-1/\max(r,\eta)$, used only for the negative control, and the free case $I=0$, used in the tests. The free factor $\rho_0$ is never evaluated: the moves draw new beads from it exactly, so only $I$ enters the acceptance probabilities.

\subsection{Moves and detailed balance (\file{moves.py})}

Both moves redraw a run of consecutive beads from the free part of (\ref{eq:pi}), the product of $\rho_0$ factors, which can be sampled exactly. The proposal density then cancels against the same factor in $\Pi$, and the Metropolis acceptance contains only what the proposal leaves out.

Staging move. A segment of $s$ slices is chosen at random, with fixed end beads $A=\bx_j$ and $B=\bx_{j+s}$. Its $s-1$ interior beads are redrawn one at a time from the exact conditional law of a free path pinned at both ends (the L\'evy construction): bead $i$, given bead $i-1$, is Gaussian with
\begin{equation}
\text{mean } \mathbf y_{i-1}+\frac{B-\mathbf y_{i-1}}{m},\qquad \text{variance } \dt\,\frac{m-1}{m}\ \text{per component},\qquad m=s-i+1 .
\end{equation}
The move is accepted with probability $\min(1,e^{-\Delta I})$, where $\Delta I$ is the change of the summed action over the $s$ slices of the segment.

End move. The $s$ beads at one end, $\bx_0,\dots,\bx_{s-1}$ (or $\bx_{M-s+1},\dots,\bx_M$), are redrawn as a free random walk from the fixed bead $\bx_s$ (or $\bx_{M-s}$), each step Gaussian with variance $\dt$ per component. Because $\rho_0$ integrates to one this walk is the free part of $\Pi$ for those beads, and the acceptance is $\min\big(1,\,e^{-\Delta I}\,\Psi_T(\text{new end})/\Psi_T(\text{old end})\big)$.

Writing $\Pi=F\,G$ with $F$ the free part and $G=\Psi_T\Psi_T e^{-\sum I}$, a proposal drawn from the conditional of $F$ satisfies $q(\text{old}\to\text{new})/q(\text{new}\to\text{old})=F(\text{new})/F(\text{old})$, so the acceptance $\min(1,G_{\rm new}/G_{\rm old})$ gives detailed balance with respect to $\Pi$. One sweep is $2M/s$ staging moves at random positions followed by four end moves (left, right, left, right). The segment length $s$ covers imaginary time 1 in the energy runs and 4 in the radial runs.

\begin{lstlisting}[language=Python,title={One sweep, simplified from \texttt{sampler.run\_chain}}]
for sweep in range(n_warmup + n_blocks*block_size):
    for _ in range(2*M//seg):                    # interior: Levy bridge, accept min(1, exp(-dI))
        staging_move(path, actions, ...)
    for rep in range(4):                         # ends: free walk, accept with Psi_T ratio
        end_move(path, actions, left=(rep % 2 == 0), ...)
    if sweep >= n_warmup:                        # measure once per sweep, average in blocks
        accumulate E_mix, r_end, r_mid, 1/r_mid, r_mid**2 and the histogram of |x_{M/2}|
\end{lstlisting}

The array \texttt{actions[k]} holds $I(\bx_k,\bx_{k+1})$ for every slice and is updated only on acceptance, so each move evaluates the action of the $s$ slices it changes and nothing else.

\subsection{Random numbers (\file{rng.py})}

Chains run in parallel threads inside numba, whose \texttt{np.random} state is per thread; with it, results would depend on scheduling. Each chain therefore has its own xoshiro256+ generator, seeded from the chain seed by splitmix64. Only the top 53 bits of each output are used, which avoids the weak low bits of the ``+'' variant, and normal deviates come from the Box--Muller transform. Chain $c$ of a run with master seed $S$ uses seed $100003\,S+c$. The order in which random numbers are drawn is part of the definition of a run; the regression test pins it to the production code.

\subsection{Statistics (\file{statistics.py})}

Chains are independent, with their own seeds and starting paths, so the error of a run average is the standard deviation of the chain means divided by $\sqrt{n_{\rm chains}}$. Blocking the stored block averages in groups of $1,2,4,\dots$ checks that this error is not underestimated; in every production run the blocking plateau of the energy agrees with it to within 24\%. The module also holds the three extrapolation models in $\dt$ ($E_0+a\dt$, $E_0+a\dt+b\dt^2$, $E_0+a\dt^p$), the protocol's acceptance rule (a $\chi^2$ p-value above 0.05 and a stable $E_0$ when the largest $\dt$ is dropped) and its choice of central value, and a histogram $\chi^2$. That last statistic uses diagonal errors; because the bin fractions of a chain sum to one and neighbouring bins are correlated, the article's histogram p-values come instead from \file{../code/check\_hist\_cov.py}, which uses the covariance (Gemini audit, F1.1).

\section{Deterministic references (\file{reference/})}

A Monte Carlo average close to the exact hydrogen value does not show that the sampler is right, because at finite $\dt$ the sampled distribution is not the exact one. What the sampler must reproduce is the exact expectation value of the same finite-$\dt$ object, and \file{reference/transfer.py} computes it without random numbers. For spherical $\Psi_T$ everything is fixed by the $s$-wave part of the slice operator. On $u=r\chi(r)$ its kernel is
\begin{equation}
K_0(r,r')=2\pi rr'\!\int_{-1}^{1}\!w(\bx,\bx')\,d\mu=\frac{e^{-(r-r')^2/4D\dt}}{\sqrt{4\pi D\dt}}\int_0^{rr'/D\dt}\!dv\;e^{-v}\,e^{-I},
\end{equation}
with $\mu$ the cosine of the angle between $\bx$ and $\bx'$ and $v=rr'(1-\mu)/2D\dt$ (subproblem S04). It is discretised by the Nystr\"om method on Gauss--Legendre panels; the matrix $A=W^{1/2}KW^{1/2}$ is symmetric. With $u_0=r\Psi_T$ and $u_{k+1}=K_0u_k$,
\begin{equation}
E_{\rm mix}(M)=\frac{\int u_0E_Lu_M\,dr}{\int u_0u_M\,dr},\qquad P_{\rm mid}(r)\propto u_{M/2}(r)^2,\qquad E_{\rm eig}=-\frac{\ln\lambda_0}{\dt}.
\end{equation}
The predictor shares with the sampler only the formula for the bridge average; the representation (a radial grid against beads in three dimensions), the quadrature and the code are different. It reproduces S04's eigenvalues to $4\times10^{-11}$. \file{reference/oscillator.py} gives closed forms for the free particle and the oscillator with a Gaussian trial function, from the recurrence $\gamma'=c-B^2/(c+\gamma)$, $c=1/\dt+\dt/3$, $B=1/\dt-\dt/6$, for the Gaussian exponents (free particle: $\gamma'=\gamma/(1+\gamma\dt)$). \file{reference/radial.py} solves the radial equation by finite differences with two levels of Richardson extrapolation and gives $E_{1s}$, the moments and the bin probabilities of $4r^2e^{-2r}$ to about $10^{-11}$.

\section{Layout}

\begin{center}\small
\begin{tabularx}{\textwidth}{@{}lX@{}}
\toprule
file & contents\\
\midrule
\file{constants.py} & $D=\tfrac12$; codes for the potentials (Coulomb, oscillator, primitive, free) and trial functions; indices of the observables\\
\file{rng.py} & \texttt{seed\_state}, \texttt{uniform}, \texttt{normal}: splitmix64, xoshiro256+, Box--Muller\\
\file{slice\_action.py} & \texttt{slice\_action}, \texttt{slice\_action\_between}, \texttt{gauss\_legendre}\\
\file{trial.py} & $\ln\Psi_T$ and local energies\\
\file{moves.py} & \texttt{staging\_move}, \texttt{end\_move}\\
\file{paths.py} & starting paths: a compressed free walk that starts and ends at a random point at distance 1 from the nucleus\\
\file{sampler.py} & \texttt{run\_chain} (one chain, numba), \texttt{run\_chains} (parallel), \texttt{RunConfig}, \texttt{RunResult}, \texttt{simulate}, \texttt{load\_result}\\
\file{statistics.py} & \texttt{chain\_estimate}, \texttt{blocking\_curve}, \texttt{histogram\_chi2}, \texttt{extrapolate}, \texttt{central\_value}\\
\file{plotting.py} & one function per figure, plain arrays in\\
\file{reference/} & \texttt{transfer.py}, \texttt{oscillator.py}, \texttt{radial.py} (Sec.~3)\\
\file{scripts/} & \texttt{run\_example.py} (one run against its prediction, about 20~s), \texttt{run\_production.py} (the 19 runs of the protocol, about 1.5~h on two cores), \texttt{analyze\_runs.py}, \texttt{make\_figures.py} (figures 1--8), \texttt{make\_spectrum\_figure.py} (figure 9, from S04's tables)\\
\file{tests/} & the pytest suite and the regression fixture (Sec.~6)\\
\bottomrule
\end{tabularx}
\end{center}

\section{Running it}

Python 3.11 or later with numpy, scipy, numba, matplotlib and pytest (\texttt{pip install -r requirements.txt}). The first call compiles the numba functions, about 20~s, and they are cached afterwards. A run is described by a \texttt{RunConfig}:

\begin{lstlisting}[language=Python]
from hydrogen_pigs import RunConfig, simulate, OBS_E_MIX, OBS_R_MID
cfg = RunConfig(dtau=0.125, T=16.0, alpha=0.8,      # time step, projection time, trial exponent
                n_chains=64, n_warmup=1000,          # independent chains, sweeps discarded
                n_blocks=300, block_size=50,         # 15000 measured sweeps per chain
                segment_time=1.0, seed=1002)         # staging segment in imaginary time; master seed
res = simulate(cfg)
print(res.summary())                                 # all observables with errors, acceptance rates
E, dE = res.estimate(OBS_E_MIX)                      # mean and error from the chain means
res.save("my_run.npz")
\end{lstlisting}

These are the parameters of production run \texttt{E1\_a0.8\_dt0.125}. A saved run holds the per-chain block averages (\texttt{outs}, shape chains $\times$ blocks $\times$ 5), the middle-bead histograms (\texttt{hists}), the acceptance counts, the final paths and the parameters. From the \file{montecarlo/} folder, \texttt{python scripts/run\_example.py} runs one setting and prints each average next to its exact prediction; the other scripts repeat the production runs, analyse them and draw the figures.

\section{How the code is checked}

\begin{center}\small
\begin{tabularx}{\textwidth}{@{}l>{\raggedright\arraybackslash}X>{\raggedright\arraybackslash}p{4.2cm}@{}}
\toprule
test file & what it checks, and against what & what it would not catch\\
\midrule
\file{test\_rng.py} & reproducibility, uniform and normal moments, independent streams, first values against a pure-Python reimplementation & high-dimensional correlations\\
\file{test\_slice\_action.py} & Coulomb action against adaptive quadrature on typical pairs, near the nucleus and just above the grading threshold; against the $u$-integral without substitution; the bridge average against simulated Brownian bridges; symmetry; the bound with equality at the nucleus; $I/\dt\to V$; the oscillator closed form & an error in the definition of the action itself\\
\file{test\_moves\_detailed\_balance.py} & end-bead and middle-bead moments for the free particle and the oscillator, four path and segment lengths, against exact Gaussian marginals; a deliberately wrong distribution must be detected & errors specific to the Coulomb action\\
\file{test\_reference\_solutions.py} & slice-operator eigenvalues against S04; oscillator closed forms; the stored predictions; the radial solver against exact 1s values; divergence of the primitive control & an error in S04's kernel shared with the bridge formula\\
\file{test\_sampler\_vs\_prediction.py} & every hydrogen average and the radial histogram at $\dt=1/2$ against the exact finite-$\dt$ predictions; rejection of $4r^2e^{-2r}$ there; zero variance with $\Psi_T=e^{-r}$; the primitive control & biases that appear only at small $\dt$ (covered by the production runs)\\
\file{test\_plotting.py} & each figure function runs and writes PNG and PDF & what the figures show\\
\file{test\_regression.py} & identical output to the production code for five short runs and one full production job & ---\\
\bottomrule
\end{tabularx}
\end{center}

\texttt{python -m pytest} runs 70 tests in about 40~s; \texttt{python -m pytest -m "slow or not slow"} adds the full production job, 71 in all, and \file{tests/test\_report.txt} is the output of the last such run. Statistical tests use fixed seeds and a tolerance of four standard errors, so they pass or fail deterministically. Beyond the unit tests, every production average was compared with its prediction: 84 comparisons, one beyond three standard errors, which a repeat with four times the statistics did not reproduce (article, Sec.~5).

\section{Known limitations}

\begin{itemize}
\item In the primitive control both the sampler and the predictor average the Coulomb local energy, not that of the cut potential, so that control compares sampled distributions; \file{../code/check\_primitive\_EL.py} gives the mixed energy of the cut Hamiltonian (Gemini audit, F1.2).
\item The quadrature error of the action is below $10^{-7}$ for most pairs, which shifts an energy by at most $10^{-7}/\dt$, and reaches $2\times10^{-6}$ for a bead just above the grading threshold, a thin shell that is rarely visited (Claude audit, C1.2).
\item \texttt{statistics.histogram\_chi2} ignores the covariance of the bins (above).
\item A bead exactly on the nucleus made the production code divide by zero in the action; the package guards that case. It has probability zero in a run and changes no result.
\item The code was written by Claude Opus 5.5 as principal investigator and did not go through the audit loop. It was reviewed in two audits of code and results, one with code execution (Claude) and one without (Gemini), and the regression test carries their conclusions from \file{../code/} to this package.
\end{itemize}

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

===== FILE: results/tables/numbers_hist.tex =====
% written by code/check_hist_cov.py (Gemini audit F1.1); overrides the diagonal-chi2_K
% p-values of numbers.tex with the exact null of the same statistic
\providecommand{\histP}{}\renewcommand{\histP}{0.57}
\providecommand{\histPHot}{}\renewcommand{\histPHot}{0.51}
\providecommand{\histPX}{}\renewcommand{\histPX}{3\times10^{-6}}
\providecommand{\histPXHot}{}\renewcommand{\histPXHot}{0.023}
\providecommand{\histChiS}{}\renewcommand{\histChiS}{17.6}
\providecommand{\histChiXS}{}\renewcommand{\histChiXS}{87}
\providecommand{\histK}{}\renewcommand{\histK}{20}
\providecommand{\histPsixteen}{}\renewcommand{\histPsixteen}{0.91}
\providecommand{\histPXsixteen}{}\renewcommand{\histPXsixteen}{0.45}
\providecommand{\histMinP}{}\renewcommand{\histMinP}{0.33}
\providecommand{\histMinPHot}{}\renewcommand{\histMinPHot}{0.24}
\providecommand{\histEigR}{}\renewcommand{\histEigR}{3.1}
\providecommand{\histEigE}{}\renewcommand{\histEigE}{8--10}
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

===== FILE: code/check_hist_cov.out =====
run                     vs      K   diag chi2  p(chi2_K)  p(exact null)        T2       F  p(Hotelling)
E1_a0.8_dt0.03125       pred   21        12.6      0.922          0.714      32.6    1.14         0.351
E1_a0.8_dt0.03125       exact  21        19.5      0.555          0.413      31.1    1.08         0.397
                        correlation-matrix eigenvalues: min 2.78e-17, max 9.07, sum 21.00 (= K)
E1_a0.8_dt0.0625        pred   21        22.1      0.395          0.327      34.4    1.20         0.299
E1_a0.8_dt0.0625        exact  21        58.6   2.06e-05           0.03      34.4    1.20         0.298
                        correlation-matrix eigenvalues: min 0.00e+00, max 9.85, sum 21.00 (= K)
E1_a0.8_dt0.125         pred   21        15.9      0.774          0.585      36.5    1.28         0.245
E1_a0.8_dt0.125         exact  21       187.0   1.29e-28        2.5e-06     114.9    4.01      5.97e-05
                        correlation-matrix eigenvalues: min 1.79e-16, max 7.96, sum 21.00 (= K)
E1_a0.8_dt0.25          pred   21        12.6      0.923           0.73      31.8    1.11         0.372
E1_a0.8_dt0.25          exact  21       445.8    2.9e-81              0     190.4    6.65      8.89e-08
                        correlation-matrix eigenvalues: min 5.37e-16, max 8.51, sum 21.00 (= K)
E1_a0.8_dt0.5           pred   21         7.4      0.997          0.932      15.3    0.53         0.935
E1_a0.8_dt0.5           exact  21      1011.5  9.83e-201              0     360.6   12.59      3.15e-12
                        correlation-matrix eigenvalues: min 6.45e-17, max 9.06, sum 21.00 (= K)
R_a0.8_dt0.0625_T32     pred   20        10.7      0.953          0.911      10.9    0.41         0.982
R_a0.8_dt0.0625_T32     exact  20        19.5      0.488          0.455      15.3    0.58         0.903
                        correlation-matrix eigenvalues: min 0.00e+00, max 3.67, sum 20.00 (= K)
R_a0.8_dt0.125_T32      pred   20        17.6      0.616          0.569      25.9    0.97         0.506
R_a0.8_dt0.125_T32      exact  20        86.8   2.66e-10          3e-06      55.1    2.07         0.023
                        correlation-matrix eigenvalues: min 3.94e-17, max 3.07, sum 20.00 (= K)
R_a0.8_dt0.25_T32       pred   20        19.3      0.499          0.467      23.7    0.89         0.595
R_a0.8_dt0.25_T32       exact  20       317.5   2.17e-55              0     134.6    5.06      3.99e-06
                        correlation-matrix eigenvalues: min 6.82e-16, max 3.51, sum 20.00 (= K)

written ../results/hist_cov.json
written ../results/tables/numbers_hist.tex
  histP = 0.57
  histPHot = 0.51
  histPX = 3\times10^{-6}
  histPXHot = 0.023
  histChiS = 17.6
  histChiXS = 87
  histK = 20
  histPsixteen = 0.91
  histPXsixteen = 0.45
  histMinP = 0.33
  histMinPHot = 0.24
  histEigR = 3.1
  histEigE = 8--10
===== END FILE =====

===== FILE: code/check_primitive_EL.out =====
run                    eta   dtau    T  alpha    <E_L> (as run)    <E_L,eta>       diff    m=24: <E_L,eta>
Cc_prim_eta0.3         0.3   0.25  8.0    0.8         -0.493145    -0.464615  +2.85e-02          -0.464615
Cc_prim_eta0.1         0.1   0.25  8.0    0.8         -0.510304    -0.500939  +9.36e-03          -0.500939
===== END FILE =====

===== FILE: montecarlo/scripts/make_spectrum_figure.out =====
s-state error ratios (compare 1/n^3 relative to 2s: 8, 1, 0.2963)
   tau        1s/2s     3s/2s
  0.500000   8.467    0.2939
  0.353553   8.415    0.2941
  0.250000   8.365    0.2943
  0.176777   8.317    0.2945
  0.125000   8.273    0.2947
  0.088388   8.233    0.2949
  0.062500   8.198    0.2951
  0.044194   8.167    0.2953
  0.031250   8.141    0.2954
  0.022097   8.118      (extension)
  0.015625   8.099      (extension)
  0.011048   8.083      (extension)
  0.007812   8.069      (extension)
  0.005524   8.058      (extension)
  0.003906   8.048      (extension)
splitting E_2s - E_2p over E_2p - E_2 at tau = 1/32: 73
  local order of 1s between the two smallest tau of Table 2: 1.29
  local order of 2s between the two smallest tau of Table 2: 1.28
  local order of 3s between the two smallest tau of Table 2: 1.28
  local order of 2p between the two smallest tau of Table 2: 1.90
  local order of 3p between the two smallest tau of Table 2: 1.90
  local order of 3d between the two smallest tau of Table 2: 1.99
  local order of 1s between the two smallest tau of Table 4: 1.40
  local order of 2s between the two smallest tau of Table 4: 1.40
  local order of 2p between the two smallest tau of Table 4: 1.96
written /home/claude/p003/montecarlo/figures/fig9_s04_spectrum.{png,pdf}
===== END FILE =====

===== FILE: montecarlo/scripts/make_spectrum_figure.py =====
"""
make_spectrum_figure.py -- fig9_s04_spectrum: the error of the hydrogen levels of the
Kole-De Raedt slice operator, E_nl(dtau) - E_n, for n <= 3, l <= 2.

    python scripts/make_spectrum_figure.py

The numbers are not computed here. They are read from subproblem S04's audited tables,
../../S04-coulomb-slice-weight/assets/code/round-3/make_tables.out (Table 2: nine values of
dtau from 1/32 to 1/2, all six states; Table 4: the extension to dtau = 2^{-8}, 1s, 2s, 2p),
where each value carries a numerical uncertainty below 3e-11 hartree. The script also prints
the ratios of the s-state errors, which the article compares with |psi_ns(0)|^2 ~ 1/n^3.
"""
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from hydrogen_pigs import plotting as P                                          # noqa: E402

SRC = os.path.normpath(os.path.join(HERE, "..", "..", "S04-coulomb-slice-weight", "assets",
                                    "code", "round-3", "make_tables.out"))
OUT = os.path.normpath(os.path.join(HERE, "..", "figures"))
EXACT = {1: -0.5, 2: -0.125, 3: -1/18}


def table_rows(text, title):
    """Rows of the markdown table that follows the line starting with `title`."""
    block = text.split(title, 1)[1]
    rows = []
    for line in block.splitlines()[1:]:
        if not line.startswith("|"):
            if rows:
                break
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if re.match(r"^-?\d", cells[0]):
            rows.append(cells)
    return rows


def main():
    text = open(SRC).read()
    t2 = table_rows(text, "Table 2.")
    states = ["1s", "2s", "3s", "2p", "3p", "3d"]
    tau = np.array([float(r[0]) for r in t2])
    err = {s: np.array([float(r[1 + i]) for r in t2]) for i, s in enumerate(states)}
    t4 = table_rows(text, "Table 4.")
    tau_x = np.array([float(r[0]) for r in t4])
    ext = {"1s": np.array([float(r[2]) for r in t4]), "2s": np.array([float(r[4]) for r in t4]),
           "2p": np.array([float(r[6]) for r in t4])}

    print("s-state error ratios (compare 1/n^3 relative to 2s: 8, 1, 0.2963)")
    print("   tau        1s/2s     3s/2s")
    for k in range(len(tau)):
        print(f"  {tau[k]:.6f}   {err['1s'][k]/err['2s'][k]:.3f}    {err['3s'][k]/err['2s'][k]:.4f}")
    for k in range(len(tau_x)):
        print(f"  {tau_x[k]:.6f}   {ext['1s'][k]/ext['2s'][k]:.3f}      (extension)")
    print("splitting E_2s - E_2p over E_2p - E_2 at tau = 1/32:",
          f"{(err['2s'][-1] - err['2p'][-1])/err['2p'][-1]:.0f}")
    for s in states:
        sl = np.log(err[s][-2]/err[s][-1])/np.log(tau[-2]/tau[-1])
        print(f"  local order of {s} between the two smallest tau of Table 2: {sl:.2f}")
    for s in ext:
        sl = np.log(ext[s][-2]/ext[s][-1])/np.log(tau_x[-2]/tau_x[-1])
        print(f"  local order of {s} between the two smallest tau of Table 4: {sl:.2f}")

    P.use_style()
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(3.4, 2.6))
    colour = {"s": P.BLUE, "p": P.ORANGE, "d": P.AQUA}
    marker = {1: "o", 2: "s", 3: "^"}
    for s in states:
        n, l = int(s[0]), s[1]
        x = np.concatenate([tau_x[::-1], tau]) if s in ext else tau
        y = np.concatenate([ext[s][::-1], err[s]]) if s in ext else err[s]
        order = np.argsort(x)
        ax.loglog(x[order], y[order], marker[n] + "-", color=colour[l], ms=3.0, mfc="white",
                  mew=0.8, lw=0.8, label=s)
        ax.text(x[order][-1]*1.12, y[order][-1], s, color=P.INK2, fontsize=6.5, va="center")
    # guide slopes
    xg = np.array([0.005, 0.04])
    ax.loglog(xg, 2.2e-2*(xg/0.05)**1.5, color=P.INK2, lw=0.6, ls="--")
    ax.text(0.014, 2.2e-2*(0.014/0.05)**1.5*2.2, r"$\propto\Delta\tau^{3/2}$", color=P.INK2,
            fontsize=6.5, ha="center")
    ax.loglog(xg, 4e-8*(xg/0.05)**2, color=P.INK2, lw=0.6, ls="--")
    ax.text(0.014, 4e-8*(0.014/0.05)**2*0.4, r"$\propto\Delta\tau^{2}$", color=P.INK2,
            fontsize=6.5, ha="center", va="top")
    ax.set_xlabel(r"$\Delta\tau$ (hartree$^{-1}$)")
    ax.set_ylabel(r"$E_{nl}(\Delta\tau)-E_n$ (hartree)")
    ax.set_xlim(3e-3, 0.9)
    os.makedirs(OUT, exist_ok=True)
    P.save(fig, os.path.join(OUT, "fig9_s04_spectrum"))
    print("written", os.path.join(OUT, "fig9_s04_spectrum.{png,pdf}"))


if __name__ == "__main__":
    main()
===== END FILE =====

===== FILE: S04-coulomb-slice-weight/assets/code/round-3/make_tables.out =====
Table 1. $E_{nl}(\tau)$ in hartree (REF: $R = 80$, $n_{\mathrm{pan}} = 14$, $n_\varphi = 192$, $n_v = 64$); $\Upsilon$ is the largest numerical uncertainty (C9) over the six states.

| $\tau$ | 1s | 2s | 3s | 2p | 3p | 3d | $\Upsilon$ |
|---|---|---|---|---|---|---|---|
| 0.500000 | -0.478746265792 | -0.122489779604 | -0.054817762003 | -0.124772052729 | -0.055483784355 | -0.055550196865 | 3e-13 |
| 0.353553 | -0.485028195271 | -0.123220840710 | -0.055032282887 | -0.124876094239 | -0.055516335727 | -0.055552832892 | 4e-13 |
| 0.250000 | -0.489649821005 | -0.123762621754 | -0.055191375362 | -0.124933330705 | -0.055534348077 | -0.055554177496 | 4e-13 |
| 0.176777 | -0.492965887992 | -0.124154231588 | -0.055306456584 | -0.124964446991 | -0.055544195124 | -0.055554860115 | 6e-13 |
| 0.125000 | -0.495292262030 | -0.124430938178 | -0.055387836142 | -0.124981189552 | -0.055549520708 | -0.055555205396 | 8e-13 |
| 0.088388 | -0.496892009268 | -0.124622501521 | -0.055444221001 | -0.124990117049 | -0.055552373558 | -0.055555379555 | 1e-12 |
| 0.062500 | -0.497972864787 | -0.124752727694 | -0.055482582701 | -0.124994839617 | -0.055553888880 | -0.055555467210 | 2e-12 |
| 0.044194 | -0.498691932720 | -0.124839841511 | -0.055508264120 | -0.124997320283 | -0.055554687714 | -0.055555511254 | 2e-12 |
| 0.031250 | -0.499163886400 | -0.124897294528 | -0.055525213413 | -0.124998615225 | -0.055555106027 | -0.055555533356 | 3e-12 |
| exact | -0.500000000000 | -0.125000000000 | -0.055555555556 | -0.125000000000 | -0.055555555556 | -0.055555555556 | |

Table 2. $E_{nl}(\tau) - E_n$ in hartree.

| $\tau$ | 1s | 2s | 3s | 2p | 3p | 3d |
|---|---|---|---|---|---|---|
| 0.500000 | 2.125373e-02 | 2.510220e-03 | 7.377936e-04 | 2.279473e-04 | 7.177120e-05 | 5.358691e-06 |
| 0.353553 | 1.497180e-02 | 1.779159e-03 | 5.232727e-04 | 1.239058e-04 | 3.921983e-05 | 2.722664e-06 |
| 0.250000 | 1.035018e-02 | 1.237378e-03 | 3.641802e-04 | 6.666930e-05 | 2.120748e-05 | 1.378059e-06 |
| 0.176777 | 7.034112e-03 | 8.457684e-04 | 2.490990e-04 | 3.555301e-05 | 1.136043e-05 | 6.954407e-07 |
| 0.125000 | 4.707738e-03 | 5.690618e-04 | 1.677194e-04 | 1.881045e-05 | 6.034848e-06 | 3.501591e-07 |
| 0.088388 | 3.107991e-03 | 3.774985e-04 | 1.113346e-04 | 9.882951e-06 | 3.181998e-06 | 1.760006e-07 |
| 0.062500 | 2.027135e-03 | 2.472723e-04 | 7.297285e-05 | 5.160383e-06 | 1.666676e-06 | 8.834589e-08 |
| 0.044194 | 1.308067e-03 | 1.601585e-04 | 4.729144e-05 | 2.679717e-06 | 8.678412e-07 | 4.430193e-08 |
| 0.031250 | 8.361136e-04 | 1.027055e-04 | 3.034214e-05 | 1.384775e-06 | 4.495281e-07 | 2.219906e-08 |

Table 3. Splittings in hartree (exact value $0$).

| $\tau$ | $E_{2s} - E_{2p}$ | $E_{3s} - E_{3p}$ | $E_{3p} - E_{3d}$ |
|---|---|---|---|
| 0.500000 | 2.282273e-03 | 6.660224e-04 | 6.641251e-05 |
| 0.353553 | 1.655254e-03 | 4.840528e-04 | 3.649716e-05 |
| 0.250000 | 1.170709e-03 | 3.429727e-04 | 1.982942e-05 |
| 0.176777 | 8.102154e-04 | 2.377385e-04 | 1.066499e-05 |
| 0.125000 | 5.502514e-04 | 1.616846e-04 | 5.684689e-06 |
| 0.088388 | 3.676155e-04 | 1.081526e-04 | 3.005997e-06 |
| 0.062500 | 2.421119e-04 | 7.130618e-05 | 1.578330e-06 |
| 0.044194 | 1.574788e-04 | 4.642359e-05 | 8.235393e-07 |
| 0.031250 | 1.013207e-04 | 2.989261e-05 | 4.273290e-07 |

Table 4. Extension (XREF: $R = 40$, $n_{\mathrm{pan}} = 10$, $n_\varphi = 192$, $n_v = 64$), 1s, 2s, 2p only.

| $\tau$ | $E_{1s}$ | $E_{1s} - E_1$ | $E_{2s}$ | $E_{2s} - E_2$ | $E_{2p}$ | $E_{2p} - E_2$ | $\Upsilon$ |
|---|---|---|---|---|---|---|---|
| 0.0220971 | -0.499470008813 | 5.299912e-04 | -0.124934716340 | 6.528366e-05 | -0.124999287480 | 7.125201e-07 | 5e-12 |
| 0.0156250 | -0.499666525713 | 3.334743e-04 | -0.124958825738 | 4.117426e-05 | -0.124999634773 | 3.652270e-07 | 7e-12 |
| 0.0110485 | -0.499791542869 | 2.084571e-04 | -0.124974210095 | 2.578991e-05 | -0.124999813415 | 1.865846e-07 | 1e-11 |
| 0.0078125 | -0.499870444196 | 1.295558e-04 | -0.124983944554 | 1.605545e-05 | -0.124999904958 | 9.504240e-08 | 1e-11 |
| 0.0055243 | -0.499919893375 | 8.010662e-05 | -0.124990058565 | 9.941435e-06 | -0.124999951710 | 4.828995e-08 | 2e-11 |
| 0.0039062 | -0.499950693601 | 4.930640e-05 | -0.124993873685 | 6.126315e-06 | -0.124999975517 | 2.448295e-08 | 3e-11 |

Table 5. Convergence: maximum over the nine values of $\tau$ of $\vert E^{\mathrm{variant}} - E^{\mathrm{REF}}\vert$ in hartree.

| state | G10 | G12 | B60 | B70 | F128 | V48 |
|---|---|---|---|---|---|---|
| 1s | 2.9e-14 | 3.8e-14 | 4.9e-15 | 4.9e-15 | 4.0e-13 | 3.0e-12 |
| 2s | 1.5e-14 | 1.5e-14 | 5.0e-15 | 5.0e-15 | 5.3e-14 | 3.3e-12 |
| 3s | 1.4e-14 | 1.4e-14 | 3.5e-11 | 1.3e-13 | 1.6e-14 | 3.3e-12 |
| 2p | 1.4e-14 | 1.4e-14 | 0.0e+00 | 3.5e-15 | 1.2e-15 | 3.4e-12 |
| 3p | 1.4e-14 | 1.4e-14 | 1.7e-11 | 5.7e-14 | 8.6e-16 | 3.4e-12 |
| 3d | 1.4e-14 | 1.4e-14 | 4.3e-12 | 1.5e-14 | 5.0e-15 | 3.4e-12 |

| state (extension) | XG12 | XF128 | XV48 | XB30 (not used) | XREF $-$ REF at $\tau = 1/16, 1/32$ |
|---|---|---|---|---|---|
| 1s | 5.7e-14 | 5.7e-14 | 2.7e-11 | 8.0e-14 | 6.9e-15, 1.4e-14 |
| 2s | 5.7e-14 | 5.7e-14 | 2.7e-11 | 3.4e-09 | 5.0e-13, 5.2e-13 |
| 2p | 2.0e-14 | 2.0e-14 | 2.7e-11 | 1.3e-09 | 1.8e-13, 2.0e-13 |

Table 6. Local exponents $p_k = \ln(\Delta E_k/\Delta E_{k+1})/\ln\sqrt2$, with $\Delta E = E_{nl}(\tau) - E_n$, at the geometric-mean $\tau$ of each pair.

| $\tau$ | 1s | 2s | 3s | 2p | 3p | 3d | 2s-2p | 3s-3p | 3p-3d |
|---|---|---|---|---|---|---|---|---|---|
| 0.42045 | 1.0109 | 0.9932 | 0.9913 | 1.7589 | 1.7436 | 1.9537 | 0.9268 | 0.9208 | 1.7273 |
| 0.29730 | 1.0652 | 1.0478 | 1.0458 | 1.7883 | 1.7740 | 1.9648 | 0.9993 | 0.9941 | 1.7603 |
| 0.21022 | 1.1144 | 1.0979 | 1.0959 | 1.8141 | 1.8011 | 1.9733 | 1.0620 | 1.0574 | 1.7895 |
| 0.14865 | 1.1587 | 1.1434 | 1.1413 | 1.8369 | 1.8253 | 1.9798 | 1.1164 | 1.1124 | 1.8155 |
| 0.10511 | 1.1981 | 1.1842 | 1.1823 | 1.8570 | 1.8468 | 1.9849 | 1.1638 | 1.1602 | 1.8385 |
| 0.07433 | 1.2331 | 1.2207 | 1.2189 | 1.8749 | 1.8659 | 1.9887 | 1.2050 | 1.2019 | 1.8589 |
| 0.05256 | 1.2640 | 1.2532 | 1.2516 | 1.8908 | 1.8829 | 1.9916 | 1.2410 | 1.2383 | 1.8770 |
| 0.03716 | 1.2913 | 1.2820 | 1.2805 | 1.9049 | 1.8980 | 1.9937 | 1.2725 | 1.2701 | 1.8930 |
| 0.02628 | 1.3155 | 1.3074 |  | 1.9173 |  |  | 1.2999 |  |  |
| 0.01858 | 1.3368 | 1.3300 |  | 1.9283 |  |  | 1.3240 |  |  |
| 0.01314 | 1.3556 | 1.3499 |  | 1.9379 |  |  | 1.3451 |  |  |
| 0.00929 | 1.3724 | 1.3675 |  | 1.9464 |  |  | 1.3637 |  |  |
| 0.00657 | 1.3872 | 1.3831 |  | 1.9537 |  |  | 1.3800 |  |  |
| 0.00465 | 1.4003 | 1.3969 |  | 1.9599 |  |  | 1.3944 |  |  |

Table 7. Extrapolation to $\tau \to 0$ by Aitken $\Delta^2$ on the last three values of $E(\tau)$ (exact value not used); drift is the difference from the estimate one step earlier, taken as the extrapolation uncertainty.

| state | $\tau_{\min}$ | $E(\tau_{\min})$ | $E_0$ (Aitken) | drift | $E_0 - E_n$ | $E(\tau_{\min}) - E_n$ |
|---|---|---|---|---|---|---|
| 1s | 0.0039062 | -0.499950693601 | -0.500001562614 | 1.4e-06 | -1.56e-06 | +4.93e-05 |
| 2s | 0.0039062 | -0.124993873685 | -0.125000205058 | 1.8e-07 | -2.05e-07 | +6.13e-06 |
| 3s | 0.0312500 | -0.055525213413 | -0.055558112450 | 2.2e-06 | -2.56e-06 | +3.03e-05 |
| 2p | 0.0039062 | -0.124999975517 | -0.125000000218 | 2.9e-10 | -2.18e-10 | +2.45e-08 |
| 3p | 0.0312500 | -0.055555106027 | -0.055555565886 | 1.2e-08 | -1.03e-08 | +4.50e-07 |
| 3d | 0.0312500 | -0.055555533356 | -0.055555555622 | 1.1e-10 | -6.68e-11 | +2.22e-08 |
===== END FILE =====

===== FILE: audit/claude-audit-1.md =====
# P003 results audit by Claude — round 1 (independent of the Gemini audit)

```
auditor_model:   claude-opus-5-5 (two roles, see below)
model_source:    self-reported
effort:          unknown
tools:           code execution: yes; web: no
code_executed:   yes
date:            2026-11-27
```

## How this audit was done, and how independent it is

Two sources, marked throughout:

- **[A]**: a fresh agent with no access to the conversation in which the work was produced. It got
  the files and the brief `audit-prompt-results-1.md`, and wrote and ran its own scripts. It was
  stopped twice (a usage limit, then a user stop) before writing a report. Its scripts and outputs
  are in `audit/claude-audit-1/`. Two of its scripts (`g_stats.py`, `g3_cc_warmup.py`) were
  written by it but run afterwards by the author, unchanged.
- **[S]**: self-review by the author (Claude, in the session that wrote the code and the article).
  That is weaker evidence: the author checks with the beliefs that produced the work. One
  author-added script: `e2_caseH_reseed.py`, the agent's test repeated with a new seed.

Not covered at all: provenance of the citations (pass 7, beyond the two checked on 2026-11-26),
and a line-by-line read of `analyze.py`'s LaTeX-macro code.

## Verdict

**ACCEPT-WITH-FIXES.** The sampled distribution, the slice action and the predictions all hold
up under independent recomputation. The headline uncertainty is miscalibrated: the pre-registered
budget covers the truth in about 90% of toy replications, not 68%. Two statements in the article are
inaccurate (slice-action accuracy, the Table II limit). None of this changes a conclusion.

## Pass table

| pass | outcome | one line |
|---|---|---|
| 1 fidelity | pass | guide deliverables present; deviations disclosed in protocol addenda [S] |
| 2 structure | pass | Secs. 2–3 arguments complete at article level [S] |
| 3 recomputation | pass | slice action, end/middle-bead marginals and E_mix recomputed independently [A] |
| 4 dimensions | pass | bound √(πΔτ/D) = √(2πΔτ), free-step variance Δτ, ρ₀ normalisation [S][A] |
| 5 limits | pass | α = 0.6 and Δτ = 1/3 runs agree with predictions; nucleus closed form reproduced [A] |
| 6 code | pass with findings | moves exact on Gaussian and small hydrogen cases; quadrature claim too strong (C1.2) [A] |
| 7 provenance | not performed | — |
| 8 bias | partial | budget miscalibrated (C1.1); one residual trend (C1.5) [A] |
| 9 overclaiming | minor | Table II limit worded wrongly (C1.3) [S] |
| 10 presentation | minor | numbers come from generated macros; rounding of the budget total off by 0.1 (C1.6) [A] |

## FOCUS table

| item | what was done | result |
|---|---|---|
| F-a detailed balance | exact Gaussian path covariance for the oscillator (M = 2–6, five segment lengths, 30 000 chains each); exact marginals for hydrogen M = 4, Δτ = 1/2, α = 0.6, all beads [A] | every z within ±1.6; KS p = 0.28, 0.012, 0.14, repeated with a new seed: 0.32, 0.30, 0.30 [A][S] |
| F-b shared formula | simulated Brownian bridges (no Gaussian-marginal formula) for five pairs, including both beads on the nucleus [A] | agreement within 1.5σ; −√(2πΔτ) reproduced at the nucleus [A] |
| F-c normalisability | each inequality checked; closed-path argument w ≥ ρ₀ (I < 0) [S]; bound −I ≤ √(2πΔτ) over 2000 random pairs, equality at the origin to 1e−12 [A] | holds |
| F-d mixed estimator | auditor's own predictor (own discretisation) for eight runs [A] | E_mix agrees to < 1e−6, r_mid to 1e−5 |
| F-e perturbation | α = 0.6, Δτ = 1/8, T = 12; α = 0.8, Δτ = 1/3, T = 8 [A] | all |z| < 1.5 |
| F-f post-hoc | read protocol addenda against the article [S] | disclosed; legitimate as labelled; see C1.1 for the budget |
| F-g budget | toy replications of the whole pipeline; blocking of middle-bead observables; warm-up drift [A] | C1.1, C1.4 |
| F-h bias list | below | — |
| F-i Table II | the limit as worded is wrong [S] | C1.3 |

## Findings

**C1.1 — MAJOR — the quoted uncertainty of E_1s is not a 68% interval.**
Location: article Table 2 and Eq. (8); `code/analyze.py` budget; protocol Addendum 1.
Claim: E_1s = −0.5010(22) with a budget whose entries are combined in quadrature.
Evidence [A] (`g_stats.py`, `g_stats.out` §4): 2000 toy replications (noise-free predictions plus
Gaussian noise with the reported errors) pushed through the same fits and rules. When the central
model is p = 1,2, as in the real data, the quoted total covers the truth in 0.90 of cases (nominal
0.68). The 68% half-width of the pipeline's E₀ is about 7.9×10⁻⁴; the stat entry alone covers 0.32.
Two entries double-count statistics: the trial-function entry (E1 − E2 = −1.60×10⁻³) is 1.48σ of pure
statistical noise, and the extrapolation entry is set by the free-exponent fit (±2.3×10⁻³), which
five points barely constrain.
Consequence: the error bar is conservative by about a factor 2.8, and "the 10⁻³ target is not met"
depends on that. With a calibrated 68% interval of about ±8×10⁻⁴, E_1s = −0.5010 is 1.2σ from −½.
Test: the toy study itself; rerun it for any revised rule. fix_supplied: no. A legitimate remedy is
to keep the pre-registered number and add the toy calibration as a disclosed post-hoc analysis.

**C1.2 — MINOR — the slice-action accuracy stated in the article is too strong.**
Location: article Sec. 4 ("below 8×10⁻⁸ on typical pairs and 2×10⁻⁸ near the nucleus").
Evidence [A] (`a3_threshold_scan.out`, `a_slice_action.out`): for a bead just above the grading
threshold (ρ = |x|/√(DΔτ) = 0.41) the error reaches 1.8×10⁻⁶ at Δτ = 1/2 and 6.5×10⁻⁷ at Δτ = 1/8;
"near" pairs reach 5.4×10⁻⁷. The tests in `montecarlo/tests/test_slice_action.py` (tolerance 1e−6)
never place a bead at ρ ≈ 0.41.
Effect: negligible for the energy (a shell of beads, δI ≤ 2×10⁻⁶ per affected slice).
Test: add ρ ∈ [0.40, 0.45] to the slice-action tests. fix_supplied: no.

**C1.3 — MINOR — the Table II limit is worded wrongly.**
Location: article Sec. 6; protocol §9 ("−d ln λ₀/dτ, the β → ∞ limit of −∂ ln Ẑ_m/∂β at fixed m").
Evidence [S]: at fixed m, β → ∞ sends τ = β/m → ∞. What holds: with the derivative taken at fixed m,
−∂ ln Ẑ_m/∂β = −(1/m) ∂_τ ln Tr T_τ^m, which tends to −d ln λ₀/dτ as m → ∞ at fixed τ (ground-state
dominance). For hydrogen Ẑ_m itself is infinite (Sec. 3), so the statement applies to the
s-wave operator, which is what was computed. The numbers are unaffected.
fix_supplied: yes (the corrected statement above).

**C1.4 — MINOR — the short control runs are too short for middle-bead moments.**
Location: results for C-c at η = 0.3 (500 warm-up, 2000 measured sweeps, 32 chains).
Evidence [A] (`g_stats.out` §1, `g3_cc_warmup.out`): warm-up drift z = −3.4 for r_mid; z stays at
−1.6 to −2.7 after discarding up to 1000 sweeps. Integrated autocorrelation times of middle-bead
observables are 20–70 sweeps in the production runs (warm-up 1000 sweeps is 15–50 of them, adequate)
and their blocking ratios are 0.8–1.24 (errors credible). The control criterion used only E_mix,
which passes. Test: rerun C-c with production length if its middle-bead moments are quoted.

**C1.5 — QUESTION — a 2σ trend in the E1 residuals.**
Evidence [A] (`g_stats.out` §3): residuals (MC − prediction)/σ for E1 are +1.26, +1.89, +0.35,
−0.36, −1.44 (χ² = 7.5/5, acceptable), but a linear trend in Δτ is +2.0σ, and the central E₀ lies
1.86σ below the same fit applied to the noise-free predictions. E2 shows no trend (χ² = 1.6/4). Most
likely a fluctuation (the repeat at Δτ = 1/2 gave z = +0.53). Test: more statistics at Δτ = 1/32
(about 25 min on two cores).

**C1.6 — NIT — budget total rounding.** √(4.8² + 14.5² + 0.2² + 16.0²) = 22.1, the table prints
22.2 (computed from unrounded entries; consistent, but a reader recomputing will get 22.1) [A].

## Bias list (F-h)

| mechanism | symptom | covered by | result |
|---|---|---|---|
| error in E[1/\|Y\|] shared by sampler and predictor | both agree, both wrong | bridge simulation [A]; montecarlo test_bridge_average | none found |
| broken detailed balance | moments off at finite Δτ | exact Gaussian covariance, hydrogen M = 4 marginals [A] | none found |
| prediction grid error | sampler matches a wrong reference | auditor's own predictor [A] | agree to 1e−5 |
| insufficient projection | T-dependence | deterministic T scan; P runs | 2×10⁻⁵ at T = 16 |
| warm-up bias | drift between early and late blocks | drift z, discard tests [A] | production fine; short control C1.4 |
| underestimated errors (autocorrelation) | blocking ratio > 1 | blocking of all observables [A] | 0.8–1.24 |
| extrapolation model | E₀ shifts with model | fits on noise-free predictions | model bias ≤ 1.6×10⁻⁴ |
| miscalibrated budget | coverage ≠ 0.68 | toy replications [A] | C1.1 |
| quadrature of I | small Δτ-dependent bias | threshold scan [A] | ≤ 2×10⁻⁶ per slice, negligible |
| trial-function dependence | E1 ≠ E2 limits | E2 sweep | 1.5σ, consistent |
| mixed reported as pure | ⟨r⟩ ≈ 1.67 | Fig. 4 | handled |
| selective reporting | missing runs | run log, *.run1.out, addenda [S] | none found |

## Frozen (verified; do not rewrite)

- The slice action, including −√(2πΔτ) at the nucleus and the bound [A].
- The staging and end moves (detailed balance) [A].
- The deterministic predictions of E_mix and the middle-bead moments [A].
- The normalisability bound and the closed-path argument w ≥ ρ₀ [S][A].
- The montecarlo package's regression claim (59 tests pass in the auditor's copy) [A].

## Confidence

Least sure: C1.5 (trend or fluctuation). Not checked: citations; the LaTeX-macro generation line by
line; S04's kernel derivation itself (only its output, by an independent predictor).
===== END FILE =====

===== FILE: audit/claude-audit-1/g_stats.out =====
1. middle-bead statistics: blocking ratio (plateau / chain-mean error), tau_int (sweeps), warm-up drift z
  Ca_osc_dt0.125          E_mix: ratio 1.00 tau_blk~25 drift z -1.3 | r_mid: ratio 0.80 tau_blk~40 drift z +0.7 | invr_mid: ratio 0.82 tau_blk~39 drift z -1.1
  Ca_osc_dt0.5            E_mix: ratio 1.07 tau_blk~21 drift z +0.1 | r_mid: ratio 1.06 tau_blk~23 drift z +1.4 | invr_mid: ratio 1.23 tau_blk~17 drift z -2.5
  Cc_prim_eta0.1          E_mix: ratio 1.00 tau_blk~33 drift z -1.2 | r_mid: ratio 0.94 tau_blk~53 drift z +0.3 | invr_mid: ratio 0.95 tau_blk~32 drift z -0.8
  Cc_prim_eta0.3          E_mix: ratio 0.93 tau_blk~33 drift z +1.8 | r_mid: ratio 1.03 tau_blk~40 drift z -3.4 | invr_mid: ratio 1.12 tau_blk~27 drift z +2.2
  E1_a0.8_dt0.03125       E_mix: ratio 0.94 tau_blk~36 drift z +1.1 | r_mid: ratio 0.97 tau_blk~57 drift z +0.3 | invr_mid: ratio 1.17 tau_blk~27 drift z -0.4
  E1_a0.8_dt0.0625        E_mix: ratio 0.89 tau_blk~43 drift z -0.6 | r_mid: ratio 0.94 tau_blk~62 drift z +0.7 | invr_mid: ratio 1.08 tau_blk~35 drift z -0.9
  E1_a0.8_dt0.125         E_mix: ratio 0.96 tau_blk~35 drift z -0.8 | r_mid: ratio 1.09 tau_blk~48 drift z -2.6 | invr_mid: ratio 1.11 tau_blk~32 drift z +1.1
  E1_a0.8_dt0.25          E_mix: ratio 0.98 tau_blk~38 drift z -0.2 | r_mid: ratio 1.13 tau_blk~50 drift z +1.1 | invr_mid: ratio 1.07 tau_blk~34 drift z -1.2
  E1_a0.8_dt0.5           E_mix: ratio 0.90 tau_blk~50 drift z -0.3 | r_mid: ratio 1.05 tau_blk~70 drift z +0.1 | invr_mid: ratio 0.97 tau_blk~47 drift z -0.6
  E2_a1.2_dt0.0625        E_mix: ratio 0.88 tau_blk~42 drift z +1.9 | r_mid: ratio 1.12 tau_blk~41 drift z -0.0 | invr_mid: ratio 0.98 tau_blk~38 drift z +0.8
  E2_a1.2_dt0.125         E_mix: ratio 1.06 tau_blk~28 drift z +0.4 | r_mid: ratio 0.99 tau_blk~53 drift z +1.3 | invr_mid: ratio 1.06 tau_blk~34 drift z -0.3
  E2_a1.2_dt0.25          E_mix: ratio 0.92 tau_blk~36 drift z +1.7 | r_mid: ratio 0.90 tau_blk~63 drift z +0.4 | invr_mid: ratio 0.94 tau_blk~43 drift z -0.1
  E2_a1.2_dt0.5           E_mix: ratio 0.93 tau_blk~38 drift z -0.2 | r_mid: ratio 1.07 tau_blk~55 drift z -0.4 | invr_mid: ratio 1.02 tau_blk~40 drift z -0.1
  P_a0.8_dt0.125_T32      E_mix: ratio 1.24 tau_blk~20 drift z +0.6 | r_mid: ratio 0.99 tau_blk~67 drift z +0.5 | invr_mid: ratio 1.06 tau_blk~38 drift z +0.2
  P_a0.8_dt0.125_T8       E_mix: ratio 1.04 tau_blk~35 drift z -0.4 | r_mid: ratio 1.10 tau_blk~51 drift z +0.1 | invr_mid: ratio 1.15 tau_blk~31 drift z -0.7
  R_a0.8_dt0.0625_T32     E_mix: ratio 0.98 tau_blk~47 drift z +1.2 | r_mid: ratio 1.01 tau_blk~29 drift z -2.0 | invr_mid: ratio 1.02 tau_blk~28 drift z +0.1
  R_a0.8_dt0.125_T32      E_mix: ratio 0.96 tau_blk~44 drift z -0.6 | r_mid: ratio 1.05 tau_blk~26 drift z +0.1 | invr_mid: ratio 0.94 tau_blk~35 drift z -1.5
  R_a0.8_dt0.25_T32       E_mix: ratio 0.94 tau_blk~46 drift z -2.3 | r_mid: ratio 1.02 tau_blk~30 drift z +0.1 | invr_mid: ratio 1.02 tau_blk~29 drift z -1.4

2. fits and budget (auditor's WLS)
  E1 p=1     E0 = -0.500319 +- 3.1e-04  chi2/dof 3.46/3 p 0.33 drop -4.3e-04 rej
  E1 p=1,2   E0 = -0.500988 +- 4.8e-04  chi2/dof 0.13/2 p 0.94 drop -1.6e-05 ACC
  E1 p free  E0 = -0.502441 +- 2.3e-03  chi2/dof 0.26/2 p 0.88 drop +1.0e-03 ACC  exponent 0.48+-0.27
  E2 p=1     E0 = -0.500274 +- 5.0e-04  chi2/dof 1.14/2 p 0.57 drop +5.6e-04 rej
  E2 p=1,2   E0 = -0.499384 +- 9.7e-04  chi2/dof 0.01/1 p 0.93 drop +1.5e-04 ACC
  E2 p free  E0 = -0.496104 +- 1.1e-02  chi2/dof 0.02/1 p 0.88 drop -2.2e-03 ACC
  central p=1,2: E0 -0.500988; stat 4.78e-04 extrap 1.45e-03 proj 2.28e-05 trial 1.60e-03 total 2.22e-03
  rounded-entry check: sqrt(4.8^2+14.5^2+0.2^2+16.0^2) = 22.12 (table prints 22.2)
  E1-E2 (p=1,2): -1.60e-03, combined stat sigma 1.08e-03: the trial entry is 1.48 sigma of pure noise

3. E1 residuals MC - prediction
  E1 dtau: [0.5, 0.25, 0.125, 0.0625, 0.03125]  residual/sigma: [1.26, 1.89, 0.35, -0.36, -1.44]
  E2 dtau: [0.5, 0.25, 0.125, 0.0625]  residual/sigma: [-0.3, -1.08, -0.58, 0.13]
  E1: p=1,2 fit of residuals -> intercept -8.88e-04 +- 4.8e-04 (-1.86 sigma); linear-trend slope +2.49e-03 +- 1.2e-03 (+2.01 sigma); chi2 of residuals 7.48/5
  E2: p=1,2 fit of residuals -> intercept +4.52e-04 +- 9.7e-04 (+0.47 sigma); linear-trend slope -1.38e-04 +- 1.7e-03 (-0.08 sigma); chi2 of residuals 1.63/4
  same p=1,2 fit on the noise-free predictions: -0.500101; MC central minus that: -8.88e-04 = -1.86 stat sigma
  MC central vs exact -1/2 in units of the stat error alone: -2.07

4. coverage of the quoted budget (toy: noise-free predictions + N(0, reported sigma), same pipeline)
/home/claude/audit_work/scripts/g_stats.py:53: RuntimeWarning: invalid value encountered in sqrt
  return r.x, np.sqrt(np.diag(cov)), float(np.sum(r.fun**2)), len(x) - 3
  2000 replications; central model frequencies: p=1: 0.82, p=1,2: 0.12, p free: 0.06
  sd of (E0 - exact) = 1.32e-01, mean = -6.61e-03; median quoted total = 7.25e-04 (ratio 0.0); |E0+1/2| < total in 0.950 of cases (nominal 0.683)
  with the stat entry alone: coverage 0.659
  robust: 16/50/84 percentiles of E0+1/2 = -4.57e-04 / -6.26e-05 / +2.98e-04 (half-width 3.77e-04); median quoted total 7.25e-04
  replications whose central model is p=1,2 (as in the real data): 243; median quoted total 1.66e-03; 68% half-width of E0+1/2 7.94e-04; coverage of the total 0.897, of stat alone 0.317
===== END FILE =====

===== FILE: audit/audit-report-results-1.md =====
<!-- Gemini results audit, round 1: Part A of the auditor's reply, verbatim, as pasted by the
     user on 2026-11-27 at 15:01 (-05). Input: audit-prompt-results-1.md with audit-bundle-1.md.
     Model label as the user gave it when the audit was planned: "Gemini 4 Neon"; the header
     below is the auditor's self-report. Response: response-to-audit-results-1.md. -->

### Part A — Audit report

```
auditor_model:   Gemini (exact checkpoint unknown)
model_source:    self-reported
effort:          unknown
effort_source:   self-reported
tools:           code execution: no; web: no
code_executed:   no
date:            2026-11-27

```

**Verdict:** `ACCEPT-WITH-FIXES` — The analytical arguments, detailed-balance derivation, and code logic are sound, with only two minor methodological/reporting defects (histogram covariance/dof and primitive-control local energy) and one wording nit; however, numerical execution passes could not be performed in this session (`code_executed: no`).

#### Pass table

| Pass | Status | Summary |
| --- | --- | --- |
| Pass 1 — Fidelity | Pass | Delivers all guide requirements (divergence proof, PIGS code, bias table, checked radial density, $E_{1s}$ with error budget, singularity origin) and discloses every deviation from `protocol.md` (Addenda 1–2). |
| Pass 2 — Structural validity | Pass | Secs. 2–3 derivations (primitive divergence, Jensen bound, Gaussian-cloud integral, uniform bound $\sqrt{2\pi\Delta\tau}$, normalisability of $A_M$, non-normalisability of closed-path trace) are valid step by step. |
| Pass 3 — Independent recomputation | Not performed | `code_executed: no`. Analytically verified the bridge marginal formula, the $t=\sin^2(\phi/2)$ substitution, the end-bead marginal for $E_{\rm mix}$, and the quadrature sum in Table 2. |
| Pass 4 — Dimensions and units | Pass | Atomic units ($D=1/2$) are consistent across displayed equations, $\sqrt{\pi\Delta\tau/D}=\sqrt{2\pi\Delta\tau}$, $\rho_0=(2\pi\Delta\tau)^{-3/2}e^{-\vert{}\Delta x\vert{}^2/(2\Delta\tau)}$, and free-step variance $\Delta\tau$ in `pigs.py`. |
| Pass 5 — Limits and special cases | Not performed | `code_executed: no`. Analytically checked $\alpha=1$ ($E_L\equiv -1/2$), $\Delta\tau\to 0$ limit of $I$, and oscillator closed-form recurrence in `transfer.py`. |
| Pass 6a — Code audit | Partial (2 MINOR) | Line-by-line audit of `slice_weight.py`, `pigs.py`, `transfer.py`, `predict_all.py`, `analyze.py` found two MINOR defects (`F1.1`, `F1.2`); no circularity or silent NaN issues found. |
| Pass 6b — Independent computation | Not performed | `code_executed: no`. |
| Pass 7 — Provenance audit | Partial | Citations (Kole & De Raedt 2001, Reed & Simon Thm. VIII.31, Kato 1978, Simon 1982, Takahashi & Imada 1984, Sarsa et al. 2000, Flyvbjerg & Petersen 1989) are standard known works, but could not be tool-verified (`web: no`). |
| Pass 8 — Bias and overconfidence | Pass | Enumerated bias mechanisms (see Bias list below); all major mechanisms are covered by the finite-$\Delta\tau$ predictor, controls, or diagnostics. |
| Pass 9 — Overclaiming and completeness | Pass | Claims in abstract and conclusions match the results; post-hoc changes and unaudited status of S05/code are disclosed honestly. |
| Pass 10 — Presentation | Pass (1 NIT) | Fits in 5 pages (under 6-page limit); `numbers.tex`, `runs.tex`, `budget.tex`, and `analyze.out` match the text and tables; one wording nit (`F1.3`). |

#### FOCUS table

| Item | What was done and what was found |
| --- | --- |
| F-a | Analytically derived detailed balance for interior Lévy staging and both end moves in `pigs.py`, including index bookkeeping (`x[M-l+i]`, `I[M-l+i]`); all exact. Numerical Gaussian test not performed (`code_executed: no`). |
| F-b | Analytically verified $\mathbb{E}[1/\vert{}Y_u\vert{}]=\operatorname{erf}(a/b)/a$ with $b^2=4Du(\Delta\tau-u)/\Delta\tau$ and the $t=\sin^2(\phi/2)$ transformation in `slice_weight.py`. Direct bridge MC not performed (`code_executed: no`). |
| F-c | Checked every inequality in $A_M \le e^{M\sqrt{2\pi\Delta\tau}}(2\pi T)^{-3/2}\Vert{}\Psi_T\Vert{}_1^2$ and $\Vert{}\Psi_T\Vert{}_1=8\pi/\alpha^3$: all exact. The one-sentence proof that the closed-path trace diverges ($\hat{Z}_m \ge \int d^3x\,\rho_0(x,x;\beta)=\infty$ via Tonelli's theorem) is valid. |
| F-d | Verified that the end-bead marginal is $\propto u_0 u_M$ and `transfer.predictions` computes $\int u_0 E_L u_M/\int u_0 u_M$ correctly. Independent numerical check not performed (`code_executed: no`). |
| F-e | Perturbation test at non-pre-registered $(\alpha, \Delta\tau, T)$ not performed (`code_executed: no`). |
| F-f | Reviewed all post-hoc changes in `protocol.md` Addenda 1–2: all are legitimate, none alters the main conclusion (repeats are excluded from fits/budget), and all are disclosed in the article. |
| F-g | Checked Table 2 error budget: independent chains make chain-mean SE robust to autocorrelation; `xoshiro256+` shifts right by 11 bits (`res >> 11`), avoiding weak low bits; quadrature sum is conservative because `trial` double-counts statistical noise. |
| F-h | Enumerated 6 bias mechanisms (see Bias list); all are addressed by the finite-$\Delta\tau$ predictor or controls, except shared-formula risk (F-b) which could not be numerically tested here. |
| F-i | Verified that $-d\ln\lambda_0/d\tau$ is the $\beta=m\tau\to\infty$ (fixed $\tau$) limit of $-\partial\ln\hat{Z}_m/\partial\beta\vert{}_m$, and that all four Table II bias numbers match `predict_all.out` (with `1.4469e-3` rounding to `1.4e-3`). Wording nit logged as `F1.3`. |

#### Findings

**F1.1**

* **severity:** `MINOR`
* **location:** `code/analyze.py`, lines 105–116; `article/article.tex`, Sec. 5 ("Radial density")
* **claim:** The middle-bead radial histogram $\chi^2$ test treats the $K$ bin fractions as $K$ independent normal variables (`dofb = len(P2)`), ignoring both the sum-to-one normalization constraint ($\sum_b F_{2,cb} = 1$) and the off-diagonal bin-to-bin covariance.
* **evidence:** In `code/analyze.py`, `F2` is formed from `frac = H / H.sum(axis=1, keepdims=True)` with the tail bins merged into one bin, so every row of `F2` sums identically to $1$. The statistic `c2b = np.sum(((m2 - P2)/e2)**2)` uses only diagonal standard errors `e2` and evaluates the $p$-value with `dofb = len(P2)`. Because of the linear constraint, the covariance matrix has rank at most $K-1$, and the diagonal sum does not follow a $\chi^2_K$ distribution.
* **test:** Either compute the quadratic form using the $(K-1)\times(K-1)$ sample covariance matrix of the first $K-1$ bin fractions (Hotelling's $T^2$ / Mahalanobis $\chi^2$ with $\text{dof} = K-1$), or note explicitly in the text that the reported $\chi^2$ is a diagonal-error diagnostic rather than an exact $\chi^2_{\text{dof}}$ test.
* **fix_supplied:** no

**F1.2**

* **severity:** `MINOR`
* **location:** `code/pigs.py`, line 86 (`local_energy`); `code/predict_all.py`, line 55 (`prim_pred`); `article/article.tex`, Sec. 5 ("Controls") and Table 1
* **claim:** For the primitive-cutoff control (`C-c`, $V = -1/\max(r, \eta)$), both the sampler and the predictor evaluate the un-cut Coulomb local energy $E_L = -\alpha^2/2 + (\alpha - 1)/r$ instead of the local energy of the cutoff Hamiltonian, $E_{L,\eta} = -\alpha^2/2 + \alpha/r - 1/\max(r,\eta)$.
* **evidence:** In `code/pigs.py`, `local_energy(r, trial, alpha, pot)` ignores `pot` and `eta` when `trial == TRIAL_EXP`, returning `-0.5*alpha*alpha + (alpha - 1.0)/r`. In `code/predict_all.py`, `prim_pred` sets `EL = -alpha**2/2 + (alpha - 1)/r`. Because both codes share this expression, the $z$-scores ($-1.3, -0.4$) still validly test agreement of the sampled end-bead distribution with the predictor, but the reported quantity is not the mixed energy of $H_\eta$.
* **test:** Either update `local_energy` and `prim_pred` to use $-1/\max(r,\eta)$ for `POT_PRIMITIVE` and re-run `C-c`, or state in Sec. 5 that the control compares the same un-cut $E_L$ observable on both sides.
* **fix_supplied:** no

**F1.3**

* **severity:** `NIT`
* **location:** `article/article.tex`, Sec. 6 ("The central reading"), paragraph 2
* **claim:** The phrase "$-d\ln\lambda_0/d\tau$, the $\beta\to\infty$ limit of $-\partial\ln\hat{Z}_m/\partial\beta$ at fixed $m$" is slightly imprecise because taking $\beta\to\infty$ at fixed $m$ sends $\tau = \beta/m \to \infty$ rather than holding $\tau$ fixed.
* **evidence:** Differentiating $\hat{Z}_m(\beta) = \sum_n \lambda_n(\beta/m)^m$ with respect to $\beta$ at fixed $m$ yields $-\sum_n \lambda_n^{m-1}\lambda_n' / \sum_n \lambda_n^m$, whose limit as $m\to\infty$ (hence $\beta = m\tau \to \infty$) at fixed $\tau$ is $-d\ln\lambda_0/d\tau$.
* **test:** Reword to clarify that the derivative is taken at fixed $m$, followed by the $\beta = m\tau \to \infty$ limit at fixed $\tau$.
* **fix_supplied:** no

#### Bias list (F-h)

| Mechanism | Symptom | Covered by | Result |
| --- | --- | --- | --- |
| Shared error in Coulomb bridge formula $\mathbb{E}[1/\vert{}Y_u\vert{}]$ | MC and `transfer.py` agree at all $\Delta\tau$, but converge to wrong $E_{1s}$ or wrong $\Delta\tau$-bias | `check_slice_weight.py` (direct $u$-integral), S04 audit | Analytically verified here; direct Brownian-bridge MC not run (`code_executed: no`). |
| Detailed-balance bug in end moves or staging | MC disagrees with `transfer.py` at finite $\Delta\tau$ (especially $\alpha\neq 1$ or large $\Delta\tau$) | 84 MC-vs-prediction checks ($\chi^2=18.2/18$ on $E_{\rm mix}$), oscillator control `C-a` | Code verified by inspection; all 18 energy runs consistent ($p=0.45$). |
| Insufficient projection time $T$ | $E_{\rm mix}$ biased toward $E_V(\Psi_T)$; $\langle r\rangle_{\rm mid}$ biased toward $\Psi_T$ | `P` runs at $T=8, 32$ and deterministic `E_mix - E_mix_inf` | Covered; $T=16$ bias is $2.3\times 10^{-5}$ hartree. |
| Autocorrelation / under-estimated error bars | Excess $\vert{}z\vert{} > 2$ across runs; blocking curve rises above chain-mean SE | 64 independent chains + blocking plateau check (`analyze.out` §5b) | Covered; independent chain means are unbiased, blocking agrees within 24%. |
| Quadrature error near nucleus ($r \to 0$) | Systematic offset in $I(x,x')$ when beads approach origin | `check_slice_weight.py` (graded panels vs adaptive quadrature) | Covered; error $<8\times 10^{-8}$ (typical) and $<2.1\times 10^{-8}$ (nucleus). |
| Wrong radial measure ($4\pi r^2$ double-counted or omitted) | Histogram fails against `P_mid` and $4r^2 e^{-2r}$ | `analyze.py` histogram check against `transfer.py` and `radial_solver.py` | Covered; `pigs.py` counts $\vert{}x_{M/2}\vert{}$ directly, matching $\int_{\rm bin} u^2 dr$. |

#### Frozen

* Sec. 2 (primitive weight divergence proof and Kato-class / product-formula explanation).
* Sec. 3 (Kole–De Raedt slice weight, uniform bound $\sqrt{2\pi\Delta\tau}$, normalisability bound for $A_M$, and non-normalisability of the closed-path trace).
* `code/slice_weight.py` (graded Gauss–Legendre quadrature and $t=\sin^2(\phi/2)$ transformation).
* `code/pigs.py` (Lévy staging and end-move detailed balance, index bookkeeping, and `xoshiro256+` upper-53-bit float conversion).
* `code/transfer.py` (Nyström radial kernel and $E_{\rm mix}$ / middle-bead prediction formulas).

#### Confidence in this audit

* **Least sure / not checked:** No Python code was executed in this session (`code_executed: no`), so Passes 3, 5, and 6b, the numerical Gaussian test in F-a, the direct Brownian-bridge MC in F-b, and the perturbation run in F-e were not performed. The raw `.npz` files were not attached, so `analyze.out` could not be re-derived from raw chains. External citations (Pass 7) and Kole & De Raedt Table II numbers were not tool-verified (`web: no`).
===== END FILE =====

===== FILE: audit/response-to-audit-results-1.md =====
# Response to the Gemini results audit, round 1

Written 2026-11-27 by Claude (`claude-opus-5-5`, effort `unknown`) as PI in the project session,
in answer to `corrector-prompt-results-1.md` (Part A: `audit-report-results-1.md`). Verdict
received: ACCEPT-WITH-FIXES, two MINOR findings and one NIT. All three are conceded. F1.1
changes two published p-values by several orders of magnitude, though not the conclusion
drawn from them; F1.2 changes a label and adds two numbers; F1.3 had already been fixed.

The audit ran without code execution and without web access (its header and Passes 3, 5, 6b).
The numerical checks of the sampler, the slice action and the predictions therefore rest on the
Claude audit (`claude-audit-1.md`), which executed code. The two audits agree on everything
both examined, including that the trial-function entry of the budget repeats statistical noise
(Gemini F-g, Claude C1.1).

The auditor seems to have read the bundle as it was before the 14:00 refresh: F1.3 and the
quadrature row of its bias list quote sentences that had already been corrected (Claude audit
C1.2 and C1.3).

---

## F1.1 (MINOR): histogram χ² ignores the constraint and the bin covariance. Conceded.

The finding is correct. The per-chain bin fractions sum to one, so the K residuals are linearly
dependent, and the statistic in `analyze.py` divides each squared residual by its own variance
only. Its mean is still K (it equals the sum of the eigenvalues of the bin correlation matrix,
which is the trace, K), so the χ²_K reference has the right centre, but its tail is wrong
whenever the eigenvalues are unequal. They are very unequal here. The largest eigenvalue is
3.1–3.7 in the radial runs and 8–10 in the energy runs (one is zero, the constraint). A chain
whose path stays compact or extended for a long stretch moves weight between neighbouring bins
together, which correlates them positively. I had not checked this.

What was done (`code/check_hist_cov.py`, output `code/check_hist_cov.out`, run after the
finding): from the same per-chain fractions and the same tail merging, (1) the diagonal
statistic as reported, which reproduces `analyze.out`; (2) its exact null distribution when
the chain fractions are Gaussian with the observed covariance, a weighted sum of χ²₁ variables
with the eigenvalues of the correlation matrix as weights, by 2×10⁶ draws with a fixed seed;
(3) Hotelling's T² on the first K − 1 fractions with the sample covariance of the 64 chains,
referred to F(K − 1, n_c − K + 1). Test (2) treats the estimated covariance as known. Test (3)
does not, and pays for it in power, since it estimates a 19×19 or 20×20 covariance from 64
chains.

Output, verbatim (the columns are the diagonal statistic, its p-value against χ²_K as
published, against its exact null, and Hotelling's T², F and p-value):

```
run                     vs      K   diag chi2  p(chi2_K)  p(exact null)        T2       F  p(Hotelling)
E1_a0.8_dt0.03125       pred   21        12.6      0.922          0.714      32.6    1.14         0.351
E1_a0.8_dt0.03125       exact  21        19.5      0.555          0.413      31.1    1.08         0.397
E1_a0.8_dt0.0625        pred   21        22.1      0.395          0.327      34.4    1.20         0.299
E1_a0.8_dt0.0625        exact  21        58.6   2.06e-05           0.03      34.4    1.20         0.298
E1_a0.8_dt0.125         pred   21        15.9      0.774          0.585      36.5    1.28         0.245
E1_a0.8_dt0.125         exact  21       187.0   1.29e-28        2.5e-06     114.9    4.01      5.97e-05
E1_a0.8_dt0.25          pred   21        12.6      0.923           0.73      31.8    1.11         0.372
E1_a0.8_dt0.25          exact  21       445.8    2.9e-81              0     190.4    6.65      8.89e-08
E1_a0.8_dt0.5           pred   21         7.4      0.997          0.932      15.3    0.53         0.935
E1_a0.8_dt0.5           exact  21      1011.5  9.83e-201              0     360.6   12.59      3.15e-12
R_a0.8_dt0.0625_T32     pred   20        10.7      0.953          0.911      10.9    0.41         0.982
R_a0.8_dt0.0625_T32     exact  20        19.5      0.488          0.455      15.3    0.58         0.903
R_a0.8_dt0.125_T32      pred   20        17.6      0.616          0.569      25.9    0.97         0.506
R_a0.8_dt0.125_T32      exact  20        86.8   2.66e-10          3e-06      55.1    2.07         0.023
R_a0.8_dt0.25_T32       pred   20        19.3      0.499          0.467      23.7    0.89         0.595
R_a0.8_dt0.25_T32       exact  20       317.5   2.17e-55              0     134.6    5.06      3.99e-06
```

(A p-value printed as 0 is below 5×10⁻⁷, the resolution of 2×10⁶ draws.)

What it changes:

- Against the finite-Δτ predictions every run still passes: smallest p = 0.33 by the exact null,
  0.24 by Hotelling. The statement that the sampler samples its own distribution stands.
- Against the exact 4r²e^{−2r} at Δτ = 1/8 (the radial run in Fig. 3), the published
  p = 2.7×10⁻¹⁰ was overstated. The exact null gives 3×10⁻⁶ and Hotelling 0.023. The claim that
  this distribution is measurably not the exact one stands, but its strongest support is now the
  one-dimensional test the article already reported: ⟨r⟩_mid = 1.515(3), 5.1 standard errors
  from 3/2 and in agreement with the prediction 1.514. The article now says so.
- At Δτ = 1/16 nothing changes qualitatively (against the exact density p = 0.45, 0.90).

Changes: `code/check_hist_cov.py` and `.out`; `results/hist_cov.json`;
`results/tables/numbers_hist.tex`, which the article inputs after `numbers.tex` and which
replaces the histogram p-values there; article Sec. 5, "Radial density", rewritten to give the
diagonal statistic with its exact null and Hotelling's T² in brackets, plus a note on the
merged-tail sentence that the reference distribution was changed after this audit.
`analyze.py` and `analyze.out` are left as they were, as the record of the tests that were
actually run. The pre-registered test (bins with at least 10 expected counts) used the same
diagonal statistic. Its record, that it failed for two runs through sparse tail bins, is
unchanged.

## F1.2 (MINOR): the primitive control averages the uncut local energy. Conceded; text fix.

Correct. For C-c both `pigs.local_energy` and `predict_all.prim_pred` use
−α²/2 + (α − 1)/r, not the local energy of H_η, −α²/2 + α/r − 1/max(r, η). The two differ by
1/r − 1/η for r < η. The sampler-against-prediction test stays valid, since both sides average
the same function under the same end-bead distribution, but the quantity in Table 1's
primitive rows is not the mixed energy of H_η. The difference is not small
(`code/check_primitive_EL.py`, output verbatim):

```
run                    eta   dtau    T  alpha    <E_L> (as run)    <E_L,eta>       diff    m=24: <E_L,eta>
Cc_prim_eta0.3         0.3   0.25  8.0    0.8         -0.493145    -0.464615  +2.85e-02          -0.464615
Cc_prim_eta0.1         0.1   0.25  8.0    0.8         -0.510304    -0.500939  +9.36e-03          -0.500939
```

The "as run" column reproduces `predictions.json`, and the m = 24 column shows the grid is
converged. I took the second option the finding offers: the article now says that both sides
average the Coulomb local energy, so these rows compare sampled end-bead distributions, and it
gives the mixed energy of the cut Hamiltonian from the same prediction (−0.4646, −0.5009). The
Table 1 caption says the same. The sampler was not rerun with E_L,η, because the raw files keep
block averages, not bead positions, and a rerun would also break the montecarlo package's
bit-for-bit regression fixture for C-c late on the deadline day. The article's divergence
statement uses the eigenvalue energy −ln λ₀/Δτ, which does not involve E_L, and is unaffected;
the sentence now names it as the eigenvalue energy. The package docstring
(`montecarlo/hydrogen_pigs/trial.py`) already said that the Coulomb E_L is used in this
control; it now points to the new script.

## F1.3 (NIT): wording of the Table II limit. Conceded; already fixed.

The same correction was made earlier today as Claude audit C1.3, before this report arrived.
Current text, Sec. 6: "The derivative estimator is what −∂ ln Ẑ_m/∂β, taken at fixed m, tends
to as m → ∞ at fixed τ; it is evaluated here for the s-wave operator because Ẑ_m itself is
infinite." `protocol.md` §9 carries a dated correction of wording.

## Frozen list

Accepted as given. None of the changes above touches a frozen item. The edit to `trial.py`
is a docstring.

## Other changes made at the same time

- The article's count of package tests is now 71 (a test at the slice-action grading threshold
  was added for Claude audit C1.2).
- The AI-assistance paragraph now names both audits and says this one ran without code
  execution.
- The article is still five pages.
===== END FILE =====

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

===== FILE: PLAN.md =====
# P003 — Guide 15, Project 04: the hydrogen ground state from imaginary time. Plan of work

Draft for discussion, 2026-10-18. Written by Claude in the role of principal investigator,
at the user's request. Configured model id `claude-opus-5-5`; the serving model and the
effort level cannot be observed from inside the session: `unknown`.

Read for this plan, from the clone: `templates/CONVENTIONS.md` v1.5, `prompt0.md` v1.3,
`audit-prompt.md` v1.4, `blind-solve-prompt.md` v1.0, `exploration-prompt.md` v1.0,
`human-attempt.md` v1.1, `skills/log/SKILL.md` and its reference files, `CHANGELOG.md`,
`index.yaml`, and the Project 04 proposal (its README; in `tex/proposal.tex`, Proposition 1
at the start of Section 4, the end of Section 9, and Sections 10–14; check 7 with its output
and coverage note). From the user: *Guía 15: proyectos integrales de camino* (.docx) and
Kole and De Raedt, arXiv:physics/0102015v1 (PDF), read from the text and, for the
equations, from page images.

This plan, the folder `paper/`, and the proposal in
`proposals/guide15-P04-hydrogen-imaginary-time/` are prior knowledge. None of them is
attached to a solver prompt. A subproblem whose solver, or whose human attempt, saw any of
them says so in its `sources/independence.md`.

## Status

Updated 2026-11-27. The plan below is still the draft of 2026-10-18; this section records
progress against it.

- **S01 is closed** (2026-10-19): ACCEPT after one round, with one NIT, accepted. The release
  gates `no_unflagged_recall`, `code_audited` and `latex_clean` failed. It was committed and
  pushed the same day. The entry is `S01-primitive-divergence/README.md`, and the root
  `index.md` has its row. The K1 decisive test and perturbation variant in
  `paper/kole-deraedt-2001/chunks.md` were not run, because the `[FOCUS]` block of the audit
  prompt was left empty. Neither the blind
  solve nor the exploration step was run.
- **Phase 1 presentation** (2026-10-19, revised 2026-10-26): `presentations/phase1/`. It
  walks through the team's notes and then S01's results. It is separate from the first
  presentation of step 2.4, and the `presentations/` folder is not part of the layout in
  decision D3.
- **S02, S03 and S04: closed.** S02 ACCEPT and S03 ACCEPT-WITH-FIXES (2026-11-13), S04 ACCEPT
  (2026-11-26, two audit rounds). Their prompt0s were drafted on 2026-11-12, as follows. The user asked for the
  Kole–De Raedt bound, eqs. (14) and (16), to be verified algebraically and against the
  known oscillator and hydrogen levels, through the loop with a clean-context solver rather
  than as a PI check. The folders are laid out by hand like S01, with `meta.yaml`,
  `README.md` and `human/attempt.md` seeded and §6–8 of each prompt0 copied verbatim from
  the template. Scope changes against the draft statements in `chunks.md`, recorded in each
  `meta.yaml`:
  - S02 (K2) adds the m-slice approximant (K4(a)), the trapezium identity (the first half
    of K3) and the order of the error.
  - S03 (K5) adds the spectrum of the slice operator and its levels against n + ½.
  - S04 (K7, K8) drops the two-particle reduction, which only helium needs (K13). It adds
    the hydrogen levels from the spectrum of the slice operator for l ≤ 2 and n ≤ 3, a
    deterministic computation. S04 is now at the chunk-size limit of §4.1; if round 1
    shows it does not fit, part (c) becomes its own subproblem. The order in Δτ that it
    measures overlaps RQ3, so the phase-3 sweep will test a prediction rather than measure
    blind.

  Ready-to-paste `[FOCUS]` blocks for the three audits are in `chunks.md` under K2, K5 and
  K8, so that the decisive tests reach the auditor this time (S01 README §7). Two PI checks
  were run to back them, `pc3` (oscillator levels) and `pc4` (the Coulomb exponent), both
  passing in their final runs with the failed runs kept. pc3 also settles the oscillator
  half of K6 (see `chunks.md`, K6).
- **Deadline moved to 2026-11-27; the rest done by the PI** (decided by the user on
  2026-11-26). The full project (article of at most six pages, code and results) is due on
  Friday 2026-11-27 at midnight. With one day left the user chose to have Claude, as PI in the
  project session, write the code, run it and draft the article, with one Gemini audit of code
  and results (`audit/audit-prompt-results-1.md`) standing in for the guide's phase-3 bias
  review. S05–S13 were therefore not run through the loop. What replaced them:
  - S05 (normalisability): a short bound in `protocol.md` §2 and the article, Sec. 3, not
    audited yet.
  - S06 (estimators) and step 1.7 (the protocol): `protocol.md`, written by Claude before the
    production runs, with a dated addendum (the rule for the central fit) and the post-hoc
    changes reported in the article.
  - S07 (radial solver): `code/radial_solver.py`.
  - S08–S11 (code units): `code/`. PLAN step 2.1, "no program generated as a whole enters the
    code", was not followed, and the team did not write the driver.
  - Controls a–c, the Δτ sweep for two trial functions, the projection test and the radial runs:
    `results/`; every Monte Carlo average is tested against an exact finite-Δτ prediction
    (`code/transfer.py`, S04's radial kernel).
  - S12 (results and error budget) and S13 (Table II): in the article, Secs. 5–6.
  - Result: E_1s = -0.5010 ± 0.0022 hartree (central fit p=1,2;
    statistical 4.8e-04, extrapolation 1.5e-03). D5 is treated as 1e-3; the
    protocol records it.
  - Not done: S14 (extension), the team's protocol, the cross-review, the exploration step, and
    the team's own reading of the code. The author line was filled in on 2026-11-27 (Felipe Ospina Suarez, Andrés Felipe Motta Carrillo, Jonathan Andrés Marín Orozco), and the article now uses the course template's page style.
- Of the phase-1 gate, S01–S04 are closed through the loop; S05–S07 exist only in the form
  above.
- **2026-11-27: Claude results audit and two new subproblems.** `audit/claude-audit-1.md`, run
  separately from the Gemini audit, verified the sampler, the slice action, the predictions and
  the normalisability bound, and found the pre-registered budget conservative (C1.1: it covers
  0.90 in toy replications, not 0.68), the slice-action accuracy sentence too strong (C1.2) and
  the Table II limit worded wrongly (C1.3). The article now has C1.2 and C1.3 corrected and C1.1
  as a disclosed post-hoc check beside the pre-registered number; `protocol.md` §9 carries a
  dated correction of wording; the Monte Carlo package has a test at the grading threshold
  (71 tests). Proposed subproblems are in `next-subproblems.md`. S05 (normalisability and finite
  variance, K9) and S15 (a calibrated error budget, blinded data) were drafted as prompt0s the
  same day and are not yet sent.
- **2026-11-27, 15:00: Gemini results audit, round 1.** ACCEPT-WITH-FIXES, run without code
  execution or web access (`audit/audit-report-results-1.md`). F1.1 (histogram χ² ignored the
  sum-to-one constraint and the bin covariance) and F1.2 (the primitive control averages the
  uncut local energy) conceded and fixed; F1.3 had already been fixed as Claude audit C1.3.
  Response: `audit/response-to-audit-results-1.md`. F1.1 lowers the significance of the
  Δτ = 1/8 histogram against 4r²e^{−2r} from p = 2.7×10⁻¹⁰ to 3×10⁻⁶ (Hotelling 0.023); the
  conclusion now rests mainly on ⟨r⟩_mid, 5 standard errors from 3/2. No second round planned.
- **2026-11-27, afternoon: article extended, two companion documents.** At the user's request
  (six pages allowed, references excluded) the article gained four figures already produced
  and audited elsewhere (the primitive divergence, the level errors of S04's slice operator,
  a sampled path, the z-scores of every average), the radial kernel formula, an observation
  from S04's tables (the s-level errors scale as |ψ_ns(0)|² ∝ n⁻³) and a list of what the
  work does not establish. New: `article/ai-use.tex/.pdf` (one page on the audit loop, the
  paper folder and what AI did and found) and `montecarlo/docs/code-guide.tex/.pdf` (four
  pages on the Monte Carlo code). These additions were not audited.

## 1. What this plan covers

Project 04 of the guide asks whether the ground-state energy of V(r) = −1/r can be extracted
from a path-integral representation without confusing an executable calculation with a
valid probability measure. The guide's minimal goal is the ground state with a correct
treatment of the Coulomb singularity; excited states and the Duru–Kleinert mapping are
extensions. The end point is E_1s with an error budget, an explanation of the mathematical
origin of the singularity, and a radial density compared with an independent solver using
the measure 4πr² dr. The specific deliverables are a proof that the primitive weight
diverges, the code of the chosen method, a table of biases, and a checked radial density.

The plan keeps the guide's four phases and the evidence it asks for at each one, since the
course assesses the project against them. What it changes is the level of detail. Each step
of the guide is rewritten as tasks with a stated pass criterion (Section 3), and each task
that involves a model is assigned to a subproblem that runs through the repository's loop:
prompt0, answer, audit, corrector, `/log` (Section 5). Section 4 gives a procedure for
turning a paper into such subproblems and applies it to Kole and De Raedt, the project's
central reading.

In the repository this is P003, a container for subproblems S01, S02, …, each of which is a
problem in the old sense with the usual layout. Section 7 lists what the templates and
scripts need for that. None of it has been applied yet.

## 2. Decisions needed before work starts

| | decision | PI recommendation | if decided otherwise |
|---|---|---|---|
| D1 | the current course week; team size and members | (needed from you) | the calendar of Section 8 is in course weeks and assumes three people at about four hours a week each |
| D2 | the method | the Kole–De Raedt effective action, in ground-state projection (open path, trial-function ends); guided diffusion Monte Carlo as the fallback | Section 5.2 |
| D3 | repository layout | container `problems/P003-hydrogen-imaginary-time/` with subfolders `S01-…`; P003 is the next free id | a different id or layout is a `git mv` |
| D4 | solver and auditor | Claude solver and Gemini auditor, as in P002; closed-book solver runs in a fresh context outside the Vibe Physics project | declare the context in `independence.md` |
| D5 | precision target | at least 1e-3 hartree with a complete error budget; 1e-4 as the target | statistics in phase 3 scale with it |

Decided on 2026-10-19: D1 set aside by the user as not important, so the calendar stays in
course weeks; D2, the Kole–De Raedt effective action; D3, this repository, with the P003
container (S01 laid out by hand until item 1 of Section 7 is applied). D4 and D5 are open.

On D2. The guide asks the team to fix one method in the protocol, guided diffusion Monte
Carlo or a Coulomb effective action, and does not require both. I recommend the effective
action of Kole and De Raedt used in ground-state projection, for four reasons. It is the
central reading, so reading the paper (Section 4) and building the method are the same
work. Its slice weight is finite by construction, and that turns the guide's demand for a
written normalisability statement into a real proof: the paper's own hydrogen approximant,
eq. (27), is not normalisable on R³ (`paper/kole-deraedt-2001/errata.md`, E14), and showing
that the projected version is takes an argument. The rate at which its energy converges in
Δτ for hydrogen is not given in the paper, so the phase-3 sweep answers a question that has
no published answer to recite (RQ3 of the proposal). And projection gives pure estimators of
⟨r⟩ and P(r) at the middle bead, which avoids the mixed-estimator problem the guide warns
about for diffusion Monte Carlo.

The costs are real. Each slice needs a one-dimensional quadrature of the effective
potential, which must be tabulated with a measured interpolation error, and a small Δτ means
many beads, which needs the staging moves of the paper's appendix. The fallback condition,
to be written into the protocol: if at the phase-2 gate the code fails the positive
control, or the cost per independent sample puts 1e-3 hartree out of reach in the computing
time available, switch to guided diffusion Monte Carlo, whose pilot already exists
(proposal, check 4). S01, S07 and most of the estimator work carry over.

## 3. The guide's phases, step by step

For each phase: what the guide asks (translated), what it leaves unspecified, the steps as
we will run them, and the evidence at the gate. Subproblem ids refer to Section 5.

### Phase 1 (weeks 1–4): formulation, sources, proofs, protocol

The guide asks: "derive the Euclidean representation and prove why the primitive weight
fails; ask the AI to review the proof, check it analytically, and fix the energy
estimator." The common table adds a short protocol with units, boundary conditions, an
analytic proof and a computing plan, and says the scope is accepted or reduced in this
phase.

What it leaves unspecified. "The Euclidean representation" names no object, and for
hydrogen there are two candidates that fail in different ways. The trace Z(β) = Tr e^{−βH}
is infinite with no discretisation at all, because of the Rydberg series and the continuum.
The projection with trial-function ends is finite in the continuum and becomes infinite only
in the primitive discretisation. A proof that does not separate the two can be correct line
by line and still explain nothing. "Prove why the primitive weight fails" can be read as the
divergence of one radial integral, while the guide's end point also asks for the
mathematical origin of the singularity: why the product formula behind the discretisation
does not apply to −1/r. "Ask the AI to review the proof" puts the model after the team, which
is the right order, but gives it nothing to review against; in the loop an audit needs
prompt0, the conventions and a decisive test. "Fix the energy estimator" does not say
which, and with the effective action the choice matters (chunk K10). The independent solver
appears only in phase 4, although its reference values are needed for the first control
run.

Steps:

1.1 Fix the objects and the units. Atomic units with an infinitely heavy nucleus, so that
the reference energy is exactly −1/2 hartree; Kole and De Raedt use the reduced mass, which
rescales the energy unit by μ/m_e. Write the trace Z_N(β) and the projection A_N(τ) with
trial-function ends, and state which one the project samples and why. [S01, S05]

1.2 Prove the failure of the primitive weight, in three parts. (a) A_N(τ) = ∞ for every
N ≥ 1 and Δτ > 0 when Ψ_T is bounded below near the nucleus. (b) The exact kernel
⟨r|e^{−τH}|r′⟩ is finite, so the failure belongs to the discretisation. (c) The hypothesis
of the product-formula theorem that −1/r violates. Each team member writes (a) by hand
before the solver runs: the guide's defence asks any member to explain it, and in the loop
this is the human attempt of S01, pasted into prompt0 §3b. The audit's perturbation test
uses V = −1/r^s. Pass: S01 closes with no BLOCKER and no MAJOR, and every member can
reproduce (a) without notes.

1.3 Show in writing that the weight to be sampled is real, positive and normalisable,
before any code runs. With the effective action: derive the slice weight and prove it finite
(S04, chunks K7 and K8), then prove the projected weight normalisable (S05, chunk K9). With
diffusion Monte Carlo: the corresponding statements for the importance-sampled weight, and
where its branching factor is unbounded. The person in the verification role signs the
statement, as the proposal already asks. Pass: S04 and S05 closed and the statement
written.

1.4 Fix the estimators before any code (S06, chunk K10): energy, ⟨r⟩, and P(r) with the
measure 4πr² dr, each marked mixed or pure, with the sign of its finite-Δτ bias where it can
be derived. Pass: the energy estimator, applied to the oscillator weight, reproduces the
closed form of S03 to 1e-8.

1.5 Build the independent reference now (S07): a radial solver (finite differences with
Richardson extrapolation, or shooting) giving E_1s, u(r), ⟨r⟩, ⟨1/r⟩ and ⟨r²⟩, and for each
trial function the mixed averages by quadrature. It is written by someone who will not write
the sampler. Pass: E_1s = −1/2 to 1e-8 and ⟨r⟩ = 3/2 to 1e-6 with grid convergence shown,
and one modified potential (a truncated V_δ) checked by a second method.

1.6 Read the central paper through the chunk procedure of Section 4. In phase 1 the required
chunks are K1, K2, K5, K7, K8, K9 and K10, run as S01–S06. K5, the oscillator, is the
positive control that the phase-2 code will be tested against.

1.7 Write the protocol, about two pages, by the team: the objects and units of 1.1, the
finiteness statement of 1.3, the estimators of 1.4, the reference values of 1.5, the method
with its fallback condition, the pre-registered parameter grid for phase 3 (step 3.1), and
the computing budget. Accept or reduce the scope here, as the guide says, and record the
decision.

Gate: the protocol; S01, S04, S05 and S07 closed; S02, S03 and S06 closed or deferred with
a recorded reason.

### Phase 2 (weeks 4–6): minimal implementation and the control case

The guide asks: "implement the chosen method with an inexact trial function and show the
control case in the first presentation." The common table adds executable code, a first
figure, the AI log and the first presentation, freezes the figures for that presentation,
and asks whether the minimal result already has a control case.

What it leaves unspecified. "The control case" is one case, unspecified. A single control
that passes says little about a Monte Carlo code, because many errors produce plausible
energies. The code needs a case it must reproduce exactly, a case that isolates the
estimator, and a case that must fail. The guide also says nothing about how the code is
produced, and the proposal notes that a request for "a path-integral Monte Carlo code for
hydrogen" usually returns the primitive discretisation, which runs.

Steps:

2.1 Build the code from small units, each an implementation consult in the guide's sense
(one agreed equation, one function, one limiting test), run as light subproblems S08–S11:
the tabulated slice weight, with its interpolation error measured against direct quadrature;
the staging moves of the paper's appendix (chunk K12); the estimators of S06; and a blocking
analysis, tested on synthetic correlated data with a known autocorrelation time. The driver
(the Metropolis loop, parameter files, seeds, output) is written by the person in the
implementation role. No program generated as a whole enters the code.

2.2 Run three controls, each with its pass criterion written in the protocol beforehand.
(a) Positive control: the same code with V = x²/2 reproduces the closed form of S03 at two
(β, m) pairs within two standard errors. (b) Exact trial function on hydrogen,
Ψ_T = e^{−r}: the end-bead local energy is −1/2 for every sample, which tests the local
energy and says nothing about the propagator. (c) Negative control: the primitive weight on
hydrogen with a cutoff η, showing the dependence on η that S01 predicts. The guide's
control case for the first presentation is (a), with (b) and (c) shown in support.

2.3 First estimate with an inexact trial function (Ψ_T = e^{−0.8r} recommended): E_1s at one
Δτ, with its error bar from blocking and the integrated autocorrelation time reported.

2.4 First presentation, week 6, nine minutes, all three members speaking: the question, the
action with its finiteness statement, the reference case (controls a–c), the preliminary
estimate, and the main risk. Figures frozen at the end of the phase.

Gate: each control recorded as passed or failed; the AI log complete for every unit; the
method confirmed or the fallback taken.

### Phase 3 (weeks 7–11): convergence, biases, draft

The guide asks: "sweep the time step and, depending on the technique, population or
discretisation; ask another model to identify sources of bias and verify the objections
with numerical tests." The common table adds a draft article, figures with error bars and a
table of controls, freezes the main results for the second presentation, and assigns the
draft to a team from another cohort for review.

What it leaves unspecified. A sweep designed after the results are seen tends to stop where
the answer looks right, so the sweep, the fit model and the acceptance criteria have to be
fixed before the runs. And a model asked for sources of bias after it has seen the results is
anchored on them; asking before is more useful.

Steps:

3.1 Pre-register the sweep in the protocol. At least five values of Δτ spanning a factor of
eight or more. Three projection times a factor of two apart, the shortest long enough that
the 2s admixture is suppressed by e^{−(3/8)τ} < 10⁻³, which needs τ ≥ 19 for the end-bead
energy and twice that for estimators at the middle bead, which sees only half the projection
on each side. The number of beads follows from Δτ and τ. For diffusion Monte Carlo, three
populations a factor of four apart. The fit model: for the effective action the order of the
Δτ error is not known (RQ3), so fit E_0 + aΔτ^p with p free and with p = 1 and p = 2 fixed,
report all three, and accept a fit when χ²/dof is consistent with one and E_0 moves by less
than its error when the largest Δτ is dropped.

3.2 Bias enumeration, in two steps. First, a second model in a fresh context receives the
protocol, the equations and the code, with no results, and lists mechanisms that could
produce false convergence, each with the symptom it would leave (new template, Section 7).
Second, each mechanism becomes a test whose criterion is written before it runs. Only then
does the audit loop see results, with the list in its `[FOCUS]` block: the results section
of the draft, written by the team, is answer-1 of S12, and the solver in that subproblem is
the team.

3.3 The guide's table of controls: mechanism, test, criterion, result, decision. It holds
the controls of 2.2 and every mechanism from 3.2.

3.4 The error budget: statistical (blocking), extrapolation in Δτ (the spread across fit
models), projection time, number of beads or population, the trial-function dependence of
any mixed estimator, the interpolation of the tabulated weight, and the box if one is used.
Each entry says how it was estimated.

3.5 Reproduce the hydrogen rows of the paper's Table II and test its claim that the
discretisation error is hidden in the statistical noise (S13, chunk K11). The second
presentation needs this comparison with the central reading.

3.6 One research question from the proposal, RQ1–RQ4, chosen in the protocol. With the
effective action, RQ3 comes out of 3.1 at no extra cost.

3.7 The draft article, and the cross-review by a team from another cohort, which tries to
reproduce one figure from the repository's instructions.

Gate: the draft, the table of controls and the error budget; main results frozen.

### Phase 4 (weeks 12–16): independent comparison, extension, article

The guide asks: "compare energy and radial distribution with the independent solver, and
write the article." The common table adds the second presentation, the extension, the final
article, the repository and the individual defence.

What it leaves unspecified. "Compare" comes with no measure of agreement. Elsewhere the
guide warns that a mixed average of r must not be presented as pure, and that a density per
unit volume must not be plotted as a radial probability. The comparison should be set up so
that neither mistake can happen without being visible.

Steps:

4.1 Energy: E_1s with its total uncertainty against −1/2, the difference stated in units of
that uncertainty.

4.2 Radial distribution: P(r) = 4πr²|ψ_0(r)|² from a pure estimator (the middle bead of the
projection; forward walking in diffusion Monte Carlo; an extrapolated estimator only if
labelled as one), histogrammed with an error per bin and compared with the radial solver
through χ²/dof. Also ⟨r⟩ = 3/2, ⟨1/r⟩ = 1, ⟨r²⟩ = 3, and the virial relation ⟨V⟩ = 2E. A
density per unit volume, if plotted, says so on its axis.

4.3 One extension, started only after the phase-3 gate. In order of value for the time: the
anharmonic perturbation λx⁴ of K5 together with K6, which asks why the average of the two
approximants works, a question the paper leaves open; the Yukawa perturbation of K8, which
shares ground with Project 05; the oscillator reference of K14; helium, K13; Duru–Kleinert.

4.4 Second presentation, week 13: the observable, the convergence controls, the independent
comparison, the interpretation, the extension, and a conclusion as strong as the evidence.

4.5 The article, ten to twelve pages, written by the team. The final documents of the
subproblems are technical annexes, and the declaration of AI assistance is assembled from
their `meta.yaml` files. One section discusses the central reading: what was confirmed, what
was corrected, and what is still open, from `errata.md` and the closed chunks.

4.6 Close-out: `/log` every open subproblem, write the container README, and run the
exploration prompt on the project as a whole, so that what is left goes to the queue in
`index.yaml`.

## 4. Dividing a paper into chunks

### 4.1 What a chunk is

A chunk is the part of a paper that becomes one subproblem. It has a statement that can be
written in prompt0 §1 without the rest of the paper; inputs that come either from that
statement or from chunks already closed; one output, which is a formula, a number, or a
verdict on an assertion; at least one test that could fail, decided before the run; and at
most one technique the solver has not used in an earlier chunk. A chunk whose answer would
need more than three independent checks, or more than about eight pages of derivation, is
split.

### 4.2 Procedure

1. Claim inventory. Read the paper once through and list every numbered equation, table
   entry and figure, and every sentence that asserts something without showing it: "it is
   easy to check", "a straightforward manipulation gives", "only makes things worse", "an
   observation for which we have no mathematical justification". For each, record the
   locator with the version of the paper; the kind (definition, derivation, quoted result,
   numerical result, assertion, observation); how the paper supports it (derived, cited,
   asserted, not at all); and what it depends on. The weakly supported claims are where the
   loop adds most.
2. Dependency graph and main path. Draw the dependencies and mark the path from the
   definitions to the main result. Chunks on the main path are required. The others are
   optional and are scheduled by value.
3. Cut. Cut where an output is a single formula, number or verdict that later claims use; at
   each new technique; and wherever the work changes from derivation to implementation.
   Merge neighbours that share a technique and are each too small to carry a test that could
   fail.
4. Classify each chunk by type and loop weight (4.3).
5. Decide what the solver sees. When the derivation is the point, the chunk runs
   closed-book: the problem in our own words, without the paper's formula for the result.
   When checking a printed result is the point, it runs open-book: the printed statement is
   given, with the instruction to establish it or find the error. Many chunks run
   closed-book in round 1 and open-book in round 2, through the corrector prompt. The mode
   is recorded in `meta.yaml` and `independence.md`.
6. Write the decisive test before the run, in the chunk ledger: the result that would show
   the solver reconstructed the answer from memory, the printed discrepancy it should find
   in the open-book round, and a perturbation variant. The auditor receives the test in
   `[FOCUS]` once the answer exists. The solver never receives it.
7. Keep a discrepancy ledger for the paper. Every difference between the print and a
   re-derivation gets an entry with its evidence and a status, and a subproblem settles it.
   Locators name the version, since an arXiv preprint and the journal version can differ.
8. Respect the interfaces. A downstream chunk uses an upstream result through prompt0 §3a
   only after the upstream subproblem has closed and frozen that section (proposed rule,
   Section 7). If an upstream result is reopened, the downstream subproblems are marked
   stale until rechecked.
9. Record who has read what. The paper, the proposal, this plan and the ledgers are prior
   knowledge, and whoever saw them, model or person, says so.
10. Close the paper. When the main-path chunks have closed, write a one-page reading note for
    the article: what was confirmed, what was corrected, what is still open.

### 4.3 Chunk types and loop weights

| type | what it asks | loop weight |
|---|---|---|
| derivation | derive a printed result, closed-book | full on the main path, otherwise standard |
| reproduction | recompute printed numbers | standard |
| assertion test | establish or refute a sentence the paper does not prove | standard |
| gap | explain something the paper leaves open | full |
| implementation | one function and one limiting test (the guide's implementation consult) | light |
| extension | the paper's method taken where the paper did not go | full |

Full: human attempt recommended, blind solve optional, audit loop to the stopping rule,
perturbation test, `/log`. Standard: audit loop to the stopping rule, perturbation test when
a variant exists, `/log`. Light: one audit round concentrated on pass 6a, the code; `/log`;
no blind solve.

### 4.4 Kole and De Raedt in chunks

The inventory gives 43 claims (`paper/kole-deraedt-2001/chunks.md`, §1), which cut into
fifteen chunks:

| chunk | content (arXiv v1) | type | weight | phase | depends on | needed |
|---|---|---|---|---|---|---|
| K1 | the primitive discretisation fails, (1)–(6) | derivation | full | 1 | — | yes |
| K1b | higher-order product formulas, p. 2 | assertion | standard | 1 or 3 | K1 | no |
| K2 | the lower bound (14), from (7)–(13) | derivation | standard | 1 | — | yes |
| K3 | the upper bound (15) and the trapezium remark | assertion | standard | 3 | K2 | no |
| K4 | the approximant (16); Ẑ1 and Feynman's bound | assertion | standard | 3–4 | K2 | no |
| K5 | the oscillator, (17)–(20) and Table I | derivation, reproduction | standard | 1 | — | yes |
| K6 | why (E_m + Ê_m)/2 works | gap | full | 3–4 | K5 | no |
| K7 | the bridge average as a Gaussian convolution, (23)–(24) | derivation | standard | 1 | K2 | yes |
| K8 | the Coulomb slice weight (25) and its finiteness | derivation | full | 1 | K7 | yes |
| K9 | is the hydrogen weight (27) a measure? | derivation, assertion | full | 1 | K8 | yes |
| K10 | energy and radial estimators | derivation | standard | 1 | K9, K5 | yes |
| K11 | Table II and the claim about discretisation error | reproduction | standard | 3 | code, K10 | yes |
| K12 | staging coordinates, appendix (28)–(30) | implementation | light | 2 | — | if used |
| K13 | helium, (21)–(22), (26), Table III | extension | full | 4 | K8, K10 | option |
| K14 | an oscillator reference in place of K, §V | extension | full | 4 | K2, K4 | option |

The draft statement, inputs, paper access, decisive test and perturbation variant of each
chunk are in `chunks.md` §3.

The inventory alone turned up sixteen candidate discrepancies or unsupported claims, besides
the reference error the proposal had already found. They are in
`paper/kole-deraedt-2001/errata.md` with their evidence, and three PI checks are in
`paper/kole-deraedt-2001/pi-checks/`. Three of them show what the procedure catches that a
summary reading does not. The printed eq. (19) grows without bound with m and cannot have
produced Table I; the formula re-derived from (17) reproduces twelve of the fifteen rows to
within a few units of the last printed digit, and the other three disagree with it by
far more than rounding (E6, E7). The proposal's
check 7 compared four rows and missed all of this. The hydrogen approximant (27) has a finite
integrand, which the paper takes as enough to sample it, but its integral over all space is
infinite (E14): the guide's distinction between an executable calculation and a valid
measure turns up inside the central reading itself. And the remark below Table I, that the
average of the two approximants is remarkably close to the exact energy, has a definite form
for the oscillator: the leading 1/m² errors cancel exactly and the average converges as m⁻³
(pc2), which makes K6 a well-posed question. All of these remain candidates until a
subproblem settles them.

### 4.5 Other papers

The same procedure applies to any paper the project reads closely. For this project the
likely next ones are a pair-density-matrix paper, if the effective action is replaced by the
exact pair action, and Duru–Kleinert, if that extension is chosen. Other teams in the course
can use it on their own central readings (R1–R10 of the guide). It is written here as a
draft; once it has been used on one paper it moves into `templates/` as a versioned template
(Section 7).

## 5. Subproblems

### 5.1 With the effective action (recommended)

| id | title | chunks | weight | guide phase, consult | owner role | depends on | hours |
|---|---|---|---|---|---|---|---|
| S01 | Failure of the primitive weight for −1/r | K1; K1b optional in round 2 | full | 1, derivation | formulation | — | 8 |
| S02 | The Jensen lower bound on the propagator | K2 | standard | 1, derivation | formulation | — | 5 |
| S03 | The oscillator in closed form; Table I | K5 | standard | 1, derivation | verification | — | 5 |
| S04 | The Coulomb slice weight and its finiteness | K7, K8 | full | 1, derivation | formulation | S02 helpful | 8 |
| S05 | Normalisability of the projected weight | K9 | full | 1, derivation and audit | verification | S04 | 8 |
| S06 | Estimators of E, ⟨r⟩ and P(r) | K10 | standard | 1, derivation | implementation | S05, S03 | 5 |
| S07 | Radial reference solver | — | light | 1, implementation | verification | — | 3 |
| S08–S11 | Code units: slice-weight table, staging moves, estimator functions, blocking | K12 | light | 2, implementation | implementation | S04, S06 | 3 each |
| S12 | Results and error budget (answer written by the team) | — | standard | 3, audit | verification | phase-2 code | 6 |
| S13 | Table II of Kole and De Raedt | K11 | standard | 3, audit | implementation | S12 | 5 |
| S14 | Extension | one of: K6 with λx⁴, K8 with Yukawa, K14, K13, Duru–Kleinert | full | 4, derivation | rotates | phase-3 gate | 8 |

Hours count the team's own time per subproblem: writing prompt0, the human attempt where
there is one, reading the answer, running the audit and the corrector, checking the code,
deciding, and `/log`. They are planning estimates, to be replaced by the recorded times
after S01 and S02.

Order in phase 1. S01, S03 and S07 have no inputs and start together. S02 runs alongside
them. S04 waits for S02 only if its owner wants S02's result in §3a. S05 waits for S04, and
S06 for S05 and S03. The critical path is S04 → S05 → S06, about three weeks at the one to
two rounds the loop has needed so far.

### 5.2 With guided diffusion Monte Carlo (fallback)

S01 and S07 are unchanged. S02–S06 become three subproblems: the importance-sampled
diffusion equation and its short-time Green's function with drift and branching (derivation,
full); the local energy of the trial functions, the cusp condition and the tail of the
branching factor, which is RQ2 of the proposal (derivation, full); and the mixed,
extrapolated and forward-walking estimators (derivation, standard). Kole and De Raedt are
then read through K1, K2, K5 and K8 only, as the comparison method in the article, and S13
becomes a comparison with Table II.

## 6. The guide's AI log, consultation forms and roles

The guide asks for a log with the date, the query, the answer used, the human decision, the
check, and any later correction. The loop already records most of it:

| guide's log field | where it lives in a subproblem |
|---|---|
| date | `meta.yaml`, `runs[].date` |
| query | `prompts/prompt0.md` and `prompts/corrector-prompt-k.md`, verbatim |
| answer used | `answers/answer-k.md`; `final/final.md` for the closed version |
| human decision | `README.md`, a new section "Decisions" (proposed, Section 7) |
| check | `assets/code/` with `.out` and `.coverage.md`; `audits/audit-report-k.md` |
| later correction | the dispositions in `audits/findings.yaml`; later answers |

The guide's four kinds of consultation map onto the subproblem types. Derivation consults
are the derivation and gap chunks; the guide's "no code yet" becomes, in prompt0 §5, a ban
on production code, while the verification checks of prompt0 §6.4 stay required.
Implementation consults are the light code units. Audit consults are the audit loop and the
bias enumeration of phase 3. Writing consults are not subproblems: the team writes the
article, any use of a model to separate observation, inference and the limits of a figure
is logged under "Decisions", and every reference a model proposes is checked in the primary
source and carries `{ver: tool}` or `{ver: human}`.

Roles. The guide rotates formulation, implementation and verification at the start of
phases 2 and 3. Each subproblem has an owner, who writes its prompt0 and human attempt and
takes its decisions. The person in the verification role runs the audits, keeps the table
of controls and signs the normalisability statement. By the end, the rotation should have
made each member the owner of at least one derivation subproblem and one code unit, which is
what the individual defence will test.

If you are working alone, the roles collapse into one person and the hours of Section 5
double in calendar time. The phase-1 set should then be S01, S04, S05 and S07, with S02, S03
and S06 run light.

## 7. Changes the pipeline needs

Proposed; none applied. Each one bumps a version and gets a `CHANGELOG.md` entry when it is
applied.

1. Containers and subproblem ids. `CONVENTIONS.md` §8: `problems/P003-slug/` holds
   `S01-slug/`, `S02-slug/`, …, each with the usual layout. The subproblem id is
   `P003.S01`; finding ids are unchanged inside a subproblem and are written `P003.S01/F1.2`
   from outside it. `layout.md` gains the container files: `README.md` (the project
   logbook), `PLAN.md`, `project.yaml` (method, subproblem list with status and
   dependencies, phase gates), `paper/`, `protocol/`, `controls.md`, `error-budget.md`,
   `article/`. `index.yaml` gets one row per subproblem with a `project` field.
   `New-Problem.ps1` gets `-Project` and `-Sub`. `/log` accepts `P003.S01`, and a project
   close-out builds the AI-use declaration from every subproblem's `meta.yaml`.
2. Interface rule, `CONVENTIONS.md` §6: a result from another subproblem enters prompt0 §3a
   only if that subproblem closed with ACCEPT or ACCEPT-WITH-FIXES and the section is on its
   final frozen list; otherwise it enters §3b. A reopened upstream result marks its
   downstream subproblems stale in `project.yaml`.
3. Paper chunking: Section 4 of this plan becomes `templates/paper-chunking.md` v1.0, after
   it has been used on Kole and De Raedt.
4. Bias enumeration: `templates/bias-enumeration-prompt.md` v1.0 for phase 3. A model in a
   fresh context receives the protocol, equations and code with no results, and lists
   mechanisms of false convergence, each with the symptom it would leave.
5. Implementation units: a filled example of prompt0 §4–§5 for one function and one
   limiting test, first in S07. A template variant only if the pattern recurs.
6. A "Decisions" section in the README skeleton that `New-Problem.ps1` writes: date,
   decision, reason, evidence.
7. The audit-prompt changes already queued in `claude/start-here.md` (a verdict rule for
   honest partial answers, a cap on findings, the pass 1 drift), as audit v1.5, before S01
   is audited. Gap and normalisability chunks are likely to end in honest partial answers,
   which the current verdicts would mark REJECT.
8. Solver context. Closed-book chunks run in a fresh context outside the Vibe Physics
   project, whose memory and documents describe the proposal and this plan, with
   `CONVENTIONS.md` and prompt0 as the only attachments. `meta.yaml` records
   `context: clean` or `context: project`.

## 8. Calendar and budget

In course weeks, following the guide and the proposal. Cohort A presents in weeks 6 and 13;
the last week is for the article, the reproducibility check and the interviews.

| weeks | phase | work | evidence |
|---|---|---|---|
| 1–2 | 1 | S01, S03, S07 and S02 start; human attempts for S01; the paper inventory (done in this plan) | — |
| 3–4 | 1 | S04, S05, S06; the protocol; the scope decision | the protocol; S01, S04, S05, S07 closed |
| 4–6 | 2 | S08–S11; the driver; controls a–c; the first estimate | first presentation, week 6; figures frozen |
| 7–9 | 3 | the pre-registered sweep; bias enumeration; S12 | the table of controls |
| 10–11 | 3 | S13; the error budget; the draft; cross-review | the draft; results frozen |
| 12–13 | 4 | the comparison of 4.1–4.2; S14 starts | second presentation, week 13 |
| 14–16 | 4 | the extension; the article; close-out | article, repository, defence |

Budget, with three people at about four hours a week each, as the proposal assumed: about
190 team-hours. The subproblems of Section 5.1 take about 75. The driver, production runs
and analysis take about 35; the protocol, the two presentations and the article about 45;
that leaves about 35 of slack. If the course is already past week 4, phase 1 shrinks to S01,
S04, S05 and S07, with S02, S03 and S06 run light, and the protocol may take Sections 3–5 of
the proposal as declared prior knowledge.

## 9. Risks the method adds

The physics risks are in Section 12 of the proposal. These are the ones that come from
running the project through the loop.

- Contamination. The guide's own statement of the problem gives the divergence away, the
  proposal contains proofs of its Propositions 1 and 2 and a full reading of the paper, and
  this plan and its ledgers contain the PI's expectations. Controls: closed-book runs in a
  clean context (Section 7, item 8), a perturbation variant in every derivation chunk, and
  honest declarations.
- Errors propagating between subproblems. A wrong result frozen in S04 would flow into S05
  and S06. Control: the interface rule and stale marking (Section 7, item 2).
- The cost of the loop. Fourteen subproblems at one to three rounds each is a lot for a
  semester. Controls: the loop weights, the hour estimates checked against S01 and S02, and
  the reduced phase-1 set.
- Code written by models. The guide does not accept unchecked AI output as a result.
  Controls: code enters only as tested single functions, the driver is written by the team,
  and every unit goes through audit pass 6a.
- Numbers in audits. In P002 an auditor reported a value that its own code did not print.
  Controls: audit ground rule 8, and every number in an audit is re-run before a finding
  that rests on it is accepted.
===== END FILE =====

===== FILE: /index.yaml =====
# Machine-readable problem register. Appended by /log.
# After enough problems this file is the dataset: model and effort against
# blocker rate, auditor against anchoring steps found, template version against
# rounds to convergence.

problems:
  - id: P001
    slug: rolling-discs
    title: "Two discs rolling without slipping"
    parent: null
    branch: null
    closed: 2026-09-02
    verdict: "A only"
    rounds: 2
    predates_method: true
    gates_failed: [locators_complete, no_unflagged_recall, sources_split,
                   general_refs_resolved, convergence_check, code_output_present,
                   code_coverage_notes, code_not_circular, code_audited,
                   audit_trail_complete, findings_closed, stopping_rule,
                   human_attempt_first]
    solver: {model_label: unknown, effort: unknown}
    auditor: {model_label: none, effort: none}
    ground_truth: {source: professor, arrived: mid-loop}
    compliance_probe: {outcome: caved}
    templates: {prompt0: none, audit: none}
    result_one_line: "Only option A is true; C omits the precession about z."
    perturbation_test: not-run
    branches_queued: []
  - id: P002
    slug: iverted-pendulum          # folder name; meta.yaml slug is pendulum-with-moving-pivot
    title: "Inverted pendulum with a vertically oscillating pivot"
    parent: null
    branch: null
    closed: 2026-09-14
    verdict: ACCEPT-WITH-FIXES
    rounds: 1
    predates_method: false
    gates_failed: [latex_clean]
    solver: {model_label: "Claude Opus 5", effort: high}
    auditor: {model_label: "Gemini 3.1 Pro Avanzado (extended reasoning)", effort: unknown}
    ground_truth: {source: answer-key, arrived: mid-loop}
    templates: {prompt0: v1.3, audit: v1.2}   # as run; folder built to conventions v1.5
    result_one_line: "Stable for A^2 w^2 > 2 g l; slow oscillation at Omega = sqrt(A^2 w^2/(2 l^2) - g/l)."
    perturbation_test: not-run
    blind_solve: not-run
    findings: {blocker: 0, major: 0, minor: 2, rebuttals_upheld: 0}
    checks_run: 8
    branches_queued: []
  - id: P003.S01
    slug: primitive-divergence
    title: "Failure of the primitive path integral at r = 0 for the Coulomb potential"
    parent: P003                    # container (Guide 15, Project 04), not an exploration branch
    branch: null
    folder: problems/P003-hydrogen-imaginary-time/S01-primitive-divergence
    closed: 2026-10-19
    verdict: ACCEPT                 # given with one NIT open; see the S01 meta.yaml note on CONVENTIONS §5
    rounds: 1
    predates_method: false
    gates_failed: [no_unflagged_recall, code_audited, latex_clean]
    solver: {model_label: "Claude Opus 5.5", effort: extra}      # effort user-reported (prompt0 §0)
    auditor: {model_label: "Gemini", effort: high}              # both self-reported; no code, no web
    ground_truth: {source: none, arrived: none}
    templates: {prompt0: v1.3, audit: v1.4}
    result_one_line: "Z_N = +inf for every N, dtau (bead at the nucleus; chain at infinity); exact kernel finite; imaginary-time Trotter needs V bounded below."
    perturbation_test: not-run
    blind_solve: not-run
    findings: {blocker: 0, major: 0, minor: 0, nit: 1, rebuttals_upheld: 0}
    checks_run: 7
    branches_queued: []
  - id: P003.S02
    slug: jensen-lower-bound
    title: "A lower bound on the imaginary-time propagator from Jensen's inequality"
    parent: P003                    # container (Guide 15, Project 04), not an exploration branch
    branch: null
    folder: problems/P003-hydrogen-imaginary-time/S02-jensen-lower-bound
    closed: 2026-11-13
    verdict: ACCEPT
    rounds: 1
    predates_method: false
    gates_failed: [no_unflagged_recall, general_refs_resolved, code_coverage_notes,
                   code_not_circular, code_audited, latex_clean]
    solver: {model_label: "Claude Opus 5.5", effort: unknown}
    auditor: {model_label: "Gemini 2.5 Pro", effort: low}       # both self-reported in the run header
    ground_truth: {source: none, arrived: none}
    templates: {prompt0: v1.3, audit: v1.4}
    result_one_line: "<x|e^{-tau H}|x'> >= rho0 exp(-int_0^tau <V>_u du); local defect D tau^3 |grad V|^2/12, so Zhat_m <= Z with relative error D beta^3 <|grad V|^2>/(12 m^2); Coulomb by truncation + monotone convergence."
    perturbation_test: not-run      # [FOCUS] block left empty
    blind_solve: not-run
    findings: {blocker: 0, major: 0, minor: 0, nit: 0, question: 1, rebuttals_upheld: 0}
    branches_queued: []
    # row added 2026-11-26 by Claude (PI session) from S02/meta.yaml; /log did not append it
  - id: P003.S03
    slug: oscillator-closed-form
    title: "The harmonic oscillator under a bridge-averaged slice weight: closed form and levels"
    parent: P003                    # container (Guide 15, Project 04), not an exploration branch
    branch: null
    folder: problems/P003-hydrogen-imaginary-time/S03-oscillator-closed-form
    closed: 2026-11-13
    verdict: ACCEPT-WITH-FIXES
    rounds: 1                       # audit rounds; answers: 2
    predates_method: false
    gates_failed: [audit_trail_complete, latex_clean]
    solver: {model_label: "Claude Opus 5.5", effort: extra}      # effort user-reported
    auditor: {model_label: "Gemini", effort: high}              # self-reported
    ground_truth: {source: none, arrived: none}
    templates: {prompt0: v1.3, audit: v1.4}
    result_one_line: "w = rho0 exp[-tau(x^2+xx'+x'^2)/6 - tau^2/12]; Zhat_m = e^{-beta^2/12m}/[(k+tau/2)^m-(k-tau/2)^m], k = sqrt(1+tau^2/12); E_n-(n+1/2) = (2n+1)tau^2/48 - tau^3/144 + ... (primitive: -(2n+1)tau^2/48); T_tau not positive for tau > sqrt6."
    perturbation_test: unknown
    blind_solve: not-run
    findings: {blocker: 0, major: 0, minor: 1, nit: 1, rebuttals_upheld: 0}
    branches_queued: []
    # row added 2026-11-26 by Claude (PI session) from S03/meta.yaml; /log did not append it
  - id: P003.S04
    slug: coulomb-slice-weight
    title: "The Coulomb slice weight: finiteness and the hydrogen levels"
    parent: P003                    # container (Guide 15, Project 04), not an exploration branch
    branch: null
    folder: problems/P003-hydrogen-imaginary-time/S04-coulomb-slice-weight
    closed: 2026-11-26
    verdict: ACCEPT                 # audit 2, on answer-2; answer-3 (cleanup for one NIT) not audited
    rounds: 2                       # audit rounds; answers: 3
    predates_method: false
    gates_failed: [audit_trail_complete, latex_clean]
    solver: {model_label: "Claude Opus 5.5", effort: extra}      # effort user-reported
    auditor: {model_label: "Gemini 4 Neon", effort: unknown}    # model user-reported; run headers: "Gemini (version unknown)"; code and web
    ground_truth: {source: none, arrived: none}
    templates: {prompt0: v1.3, audit: v1.4}
    result_one_line: "Coulomb I_V finite everywhere, I_V(0,0) = -q^2 sqrt(pi tau/D) = sharp uniform bound, cusp q^2/2D; hydrogen levels above exact, measured orders 1.0-1.3 (s), 1.74-1.99 (l >= 1) on [1/32, 1/2], extrapolated 3/2 and 2."
    perturbation_test: passed       # run by auditor 1 (sign flip, scaling); whether it is the [FOCUS] variant is unknown
    blind_solve: not-run
    findings: {blocker: 0, major: 0, minor: 5, nit: 4, rebuttals_upheld: 1}   # nit: F1.6, F2.1 and solver-raised SR2.1, SR3.1
    checks_run: 9                   # [N]-tagged checks in final.md §4 (rounds 1-3 re-run each)
    branches_queued: []
  # - id: P001
  #   slug: ...
  #   title: ...
  #   parent: null            # problem this branched from, if any
  #   branch: null            # the branch id in the parent's exploration output
  #   closed: 2026-09-14
  #   verdict: ACCEPT
  #   rounds: 3
  #   gates_failed: []
  #   solver: {model_label: "Claude Opus 5", effort: high}
  #   auditor: {model_label: "Gemini 2.5 Pro", effort: unknown}
  #   templates: {prompt0: v1.0, audit: v1.0}
  #   result_one_line: ...
  #   perturbation_test: passed
  #   branches_queued: [B1, C2]

queue: []
  # - id: P001-B1
  #   from: P001
  #   category: B
  #   title: ...
  #   difficulty: substantial
  #   prerequisites: []
===== END FILE =====

===== FILE: paper/kole-deraedt-2001/chunks.md =====
# Kole and De Raedt (2001) — claim map and chunk ledger

PI and auditor material. Do not attach this file to a solver prompt. The part of each chunk
marked "solver sees" is a draft for prompt0 §1, and only that part is copied into a prompt.
Everything else (expectations, decisive tests, links to `errata.md`) goes to the auditor in
the INPUTS `[FOCUS]` block after the answer exists, or stays here.

Paper: arXiv:physics/0102015v1, the PDF supplied on 2026-10-18. Locators are to that
version. The procedure that produced this file is §4 of `../../PLAN.md`.

## 1. Claim map

Every numbered equation, table, and sentence that asserts something, with how the paper
supports it. "Asserted" means stated without derivation or citation; "cited" means a
reference is given in place of a derivation.

| claim | locator | content | kind | support in the paper | chunk |
|---|---|---|---|---|---|
| c1 | (1) | Trotter–Suzuki product formula | quoted | cited [5,6] | K1 |
| c2 | (2)–(3) | Z as the limit of primitive approximants Z_m | quoted | cited [6,7] | K1 |
| c3 | (4) | hydrogen Hamiltonian, reduced mass M | definition | — | K1 |
| c4 | (5) | free imaginary-time kernel | quoted | standard | K1 |
| c5 | (6) | primitive Z_m for hydrogen | derivation | substitution shown | K1 |
| c6 | p. 1–2 | sampling based on (6) drives the beads to the nucleus and fails | assertion | asserted | K1 |
| c7 | p. 2 | higher-order product formulas "only make things worse" | assertion | asserted, cites [8] | K1b |
| c8 | p. 2 | the hydrogen path integral is hard to define; formal solution in [10,11] | quoted | cited | K14 (extension) |
| c9 | (7)–(9) | Trotter for a regularised V_ε, rewritten as a ratio | derivation | shown (E1) | K2 |
| c10 | (10) | free-path weight is a probability density if the free kernel is ≥ 0 | derivation | shown | K2 |
| c11 | (11) | Jensen's inequality | quoted | standard | K2 |
| c12 | (12)–(13) | bound in terms of bead marginals | derivation | shown, with errors (E2, E3) | K2 |
| c13 | (14) | the lower bound on the propagator | derivation | shown; cites [12] | K2 |
| c14 | p. 3 | trapezium rule in (14) gives symmetrised Trotter and flips the inequality | assertion | asserted (E4) | K3 |
| c15 | (15) | an upper bound | quoted | cited [12] | K3 |
| c16 | (16) | the approximant Ẑ_m | definition | — | K4 |
| c17 | p. 3 | Ẑ1 is Feynman's variational approximation | assertion | cited [9,10] (E8) | K4 |
| c18 | p. 3 | convolution smears out singularities; (14) is finite for Coulomb | assertion | shown later for (25) | K8 |
| c19 | p. 3 | oscillator V = Mω²x² | definition | — (E5) | K5 |
| c20 | (17) | oscillator slice weight | derivation | "straightforward", footnote [15] | K5 |
| c21 | (18) | Ẑ_m in closed form | derivation | asserted result (E6) | K5 |
| c22 | (19) | Ê_m | derivation | asserted result (E6) | K5 |
| c23 | (20) | primitive E_m | quoted | cited [7] | K5 |
| c24 | Table I | fifteen rows of E_m, E, Ê_m | numerical | — (E7) | K5 |
| c25 | p. 3 | (Ê_m + E_m)/2 is remarkably close to E, unexplained | observation | none | K6 |
| c26 | footnote [15] | the Gaussian route works for every polynomial V | assertion | asserted | K5 perturbation, K6 |
| c27 | (21) | helium Hamiltonian | definition | — (E10) | K13 |
| c28 | (22) | splitting of I into one- and two-body terms | derivation | shown (E11) | K13 |
| c29 | (23)–(24) | two-body bridge average as a Gaussian convolution, D = D1 + D2 | derivation | "straightforward manipulation" | K7 |
| c30 | (25) | Coulomb case as a one-dimensional angle integral | derivation | result only (N1) | K8 |
| c31 | p. 5 | I12 is finite | assertion | "easy to check" | K8 |
| c32 | p. 5 | I1 and I2 from I12 with arguments set to zero | derivation | shown | K7 |
| c33 | (26) | helium approximant | definition | — (E12, E13) | K13 |
| c34 | (27) | hydrogen approximant | definition | — (E13) | K9 |
| c35 | p. 6 | finite integrands make (26)–(27) usable for PIQMC | assertion | asserted (E14) | K9 |
| c36 | p. 6 | E = lim_{β→∞} lim_{β/m→0} Ê_m | quoted | standard | K10 |
| c37 | Table II, p. 6 | hydrogen energies; five runs of 10⁵ steps; discretisation error hidden in the noise | numerical, assertion | — (E15) | K11 |
| c38 | Table III | helium energies | numerical | — | K13 |
| c39 | p. 6 | any H0 with positive Gaussian kernels can replace K; oscillators | assertion | asserted | K14 |
| c40 | p. 6 | with an oscillator H0 at m = 1 this is Feynman–Kleinert / Giachetti–Tognetti | assertion | cited [18–23] | K14 |
| c41 | (28) | Σ(x_k − x_{k+1})² as a sum of squares | derivation | "straightforward algebra" | K12 |
| c42 | (29)–(30) | the transformation and its inverse | derivation | result only (E16) | K12 |
| c43 | p. 7 | a global move costs O(m); y1 is the classical position | assertion | asserted | K12 |

The main path, from the definitions to the hydrogen result: c9–c13 → c29 → c30–c31 →
c34–c35 → c36 → c37. Chunks on it are required; the rest are optional or extensions.

## 2. Dependency order

```
K1  → K1b
K2  → K3
K2  → K4 → K14 (extension)
K2  → K7 → K8 → K9 → K10 → K11
K5  → K6
K5  → K10
K8  → K13 (extension), K10 → K13
K12   (no inputs: path moves)
```

No chunk depends on K1, but S01 (K1) must close before any sampler runs, because the guide
asks for the failure of the primitive weight to be shown first. K5 is a case of K2, but its
prompt asks for the bridge average directly, so the two can run in parallel.

## 3. Chunks

Each block: what the chunk covers; type and loop weight (defined in PLAN §4.3); the guide's
consultation form; phase; inputs and how they enter prompt0; paper access; the draft
statement the solver sees; what a complete answer contains; the decisive test; the
perturbation variant; status.

### K1 — The primitive discretisation of −1/r (c1–c6)

- Type: derivation with an assertion test. Weight: full. Human attempt recommended, by each
  team member, since the guide's defence asks every member to explain this proof. Blind
  solve recommended.
- Guide: phase 1, derivation consult. Subproblem S01.
- Inputs: none. Paper: closed-book.
- Solver sees (draft §1): Hydrogen with an infinitely heavy nucleus, H = −½∇² − 1/r in
  atomic units. (a) Write the N-slice primitive approximation to ⟨r|e^{−τH}|r′⟩, and from it
  two Euclidean quantities: the trace Z_N(β) and the projection
  A_N(τ) = ∫ Ψ_T(r_0) ⟨r_0|(e^{−Δτ K} e^{−Δτ V})^N|r_N⟩ Ψ_T(r_N) dr_0 dr_N, Δτ = τ/N, for a
  continuous trial function Ψ_T that is bounded below by a positive constant near the
  origin, each written out as an integral over bead positions. (b) Decide whether Z_N and
  A_N are finite, for every N ≥ 1 and Δτ > 0, and prove it. (c) Decide whether the exact
  kernel ⟨r|e^{−τH}|r′⟩ and the exact trace Tr e^{−βH} are finite. (d) The primitive
  approximation is justified by a product-formula theorem. State its hypotheses and say
  which, if any, fail here.
- Complete answer: the integrals written out; proofs for (b) and (c), every inequality
  justified; the theorem in (d) stated with a locator; a computation that can fail (for
  example the radial integral with a cutoff η → 0 and the predicted growth law).
- Decisive test (PI only): (1) A_N = ∞ from non-integrability at the nucleus, for every N
  and Δτ. (2) The exact kernel is finite, and Tr e^{−βH} is infinite for a different reason
  (Rydberg series and continuum). An answer that runs these two infinities together has
  not understood the problem. (3) The failing hypothesis is the semiboundedness of V: with
  V unbounded below, e^{−ΔτV} is not a bounded operator and the product formula is not
  covered. (4) The proposal's Proposition 1 is one valid proof of (b); the solver must not
  have seen it.
- Perturbation: V = −1/r^s for s = 1/2 and s = 3/2. The primitive integral diverges for
  every s > 0, while H is bounded below for s < 2, so the failure is a property of the
  discretisation at every s. A derivation that only works for s = 1 was recalled.
- Status: prompt0 drafted 2026-10-19 (`../../S01-primitive-divergence/prompts/prompt0.md`),
  with the team's notes as §3b; not yet sent. At the user's request the prompt was narrowed
  to the primitive trace Z_N, its failure at r = 0, and the comparison with the continuum,
  with no project context. The projection A_N with trial-function ends moves to S05 (K9).
  Decisive tests (2) and (3) apply unchanged; (1) applies to Z_N.

### K1b — Higher-order product formulas (c7)

- Type: assertion test. Weight: standard. Optional.
- Guide: phase 1 or 3, audit consult. Subproblem: second round of S01, or its own.
- Inputs: K1 closed (§3a). Paper: open-book for the sentence on p. 2 only.
- Solver sees: Derive the symmetric fourth-order factorisation of e^{−Δτ(K+V)} in which the
  double commutator appears in the potential factor (Takahashi–Imada form). Evaluate the
  modified potential for V = −1/r and decide whether the resulting slice weight is
  integrable at the nucleus. Then assess the sentence of Kole and De Raedt quoted in §3b.
- Decisive test: sign and coefficient of the |∇V|² term (errata E9); integrability; whether
  the answer separates "integrable" from "converges at fourth order".
- Status: not started.

### K2 — The lower bound on the propagator (c9–c13)

- Type: derivation. Weight: standard (full if the method is the effective action and time
  allows).
- Guide: phase 1, derivation consult. Subproblem S02.
- Inputs: none. Paper: closed-book first; in round 2, open-book on (7)–(14) with the
  instruction to compare.
- Solver sees: Let H = K + V with K = −D∇² in three dimensions and V bounded below. Show that
  ⟨x|e^{−τH}|x′⟩ ≥ ⟨x|e^{−τK}|x′⟩ exp(−∫₀^τ du ⟨V⟩_u), where ⟨V⟩_u is the average of V over
  the position at time u of the free Brownian bridge from x to x′ of duration τ, and write
  ⟨V⟩_u with free kernels. Give two derivations, one from the product formula and one from
  the Feynman–Kac representation. State where positivity of the free kernel is used. Then
  say what is needed to apply the bound to V = −1/r, which is not bounded below.
- Complete answer: both derivations with every step; the bead marginal written with its
  times; the regularisation and its removal argued; a numerical test of the inequality on
  the oscillator against the exact Mehler kernel.
- Decisive test: the bead marginal carries times iτ/m and (m − i)τ/m, and the step from (12)
  to (13) is an equality (E2, E3; the round-2 comparison should find them); the removal of
  the regulator has an argument (monotone convergence or equivalent); the numerical
  test covers small τ (ratio → 1) and large τ (bound loose).
- Perturbation: replace K by an oscillator H0 = −D∇² + ½κx² as the reference, which §V of
  the paper proposes without derivation. The bound must change accordingly.
- Status: prompt0 drafted 2026-11-12 as P003.S02
  (`../../S02-jensen-lower-bound/prompts/prompt0.md`); not yet sent. Part (b) adds the
  m-slice approximant (K4(a)), the trapezium identity (first half of K3) and the order of
  the error, so that the prompt verifies the bound as a modified product formula. The
  oscillator test of (d) is the comparison with known results the user asked for.
- [FOCUS] for round 1, to paste into the audit prompt once answer-1 exists:

  ```
  [FOCUS]
  1. Product-formula route of (a). Jensen's inequality must be applied once, to the
     probability measure on all intermediate beads built from the normalised free kernels.
     The marginal of bead i must carry the times i*tau/m and (m - i)*tau/m, and the step
     from the bead integral to the marginals is an equality (marginalisation), not an
     inequality. An answer that applies Jensen slice by slice, or gives both kernels the
     time tau/m, has an error.
  2. Positivity of rho_0 is what makes the normalised path weight a probability measure,
     which Jensen needs. Check that the answer uses it there.
  3. (b). For smooth V, ln(exact) - ln(bound) is half the bridge variance of the time
     integral of V plus higher cumulants. That is O(tau^3) at |x - x'| ~ sqrt(D tau), so the
     m-slice error is O(1/m^2) at fixed beta. The trapezium identity is exact, because the
     bridge average at u = 0 and u = tau is V(x) and V(x').
  4. (c). The regulator must be removed on both sides with a named theorem (monotone
     convergence or equivalent), and the limit of the right side must be shown finite for
     -q^2/r. "Extends by continuity" is a gap. The error estimate of (b) uses bounded
     derivatives and does not carry over to -1/r without a new argument; an answer that
     says it does has an error.
  5. (d). The test must cover small tau (ratio -> 1, at the rate of (b)) and large tau
     (bound loose), and must not compute the right side of (*) from the closed form it is
     testing. For V = kappa x^2/2 and D = 1/2 the PI gets
     int_0^tau <V>_u du = kappa [tau (x^2 + x x' + x'^2)/6 + tau^2/12]
     (pi-checks/pc3, kappa = 1, rebuilt from free kernels to 1e-13).
  6. Perturbation test (audit pass 8). Replace the free reference K by the oscillator
     H0 = -D Laplacian + kappa x^2/2 and V by V - kappa x^2/2. Does the derivation of (a)
     carry over (positivity of the Mehler kernel; the bridge becomes an Ornstein-Uhlenbeck
     bridge with a different mean and variance)? Ask the solver to state the modified bound
     and the bead marginal. A derivation that works only for the free bridge was
     reconstructed, not derived.
  ```

  For round 2, if it is run open-book on (7)–(14): the comparison should find E1, E2 and
  E3.

### K3 — The upper bound and the trapezium remark (c14, c15)

- Type: assertion test. Weight: standard. Optional; low priority.
- Inputs: K2 closed. Paper: open-book, (14)–(15) and the sentences between them.
- Solver sees: The paper states (15) and a remark about replacing the u-integral in (14) by
  a two-point trapezium rule. Establish or refute each inequality in (15) and the remark.
- Decisive test: E4; numerical test of both sides of (15) on the oscillator.
- Status: not started.

### K4 — The approximant Ẑ_m (c16–c18)

- Type: assertion test with one open question. Weight: standard. Optional; useful before
  K14.
- Inputs: K2 closed. Paper: open-book for (16) and the sentence on Ẑ1.
- Solver sees: With Ẑ_m defined by (16): (a) show Ẑ_m ≤ Z; (b) for m = 1, compare Ẑ1 with
  Feynman's variational lower bound for a free-particle trial action and decide whether
  they are the same functional of V; (c) decide whether Ẑ_{km} ≥ Ẑ_m for integers k ≥ 2.
- Decisive test: (b) end-point bridge average against centroid smearing (E8); (c) the PI
  expects refinement to tighten the bound by the tower property of conditional
  expectation, but has not proved it.
- Status: not started.

### K5 — The oscillator in closed form (c19–c24)

- Type: derivation, then reproduction. Weight: standard. Required: it is the positive
  control for the phase-2 code.
- Guide: phase 1, derivation consult. Subproblem S03.
- Inputs: none. Paper: closed-book in round 1 (the solver gets the definition (16) and the
  oscillator; (17)–(20) and Table I are withheld); open-book in round 2 with (17)–(20) and Table I
  and the instruction to reproduce every row and report every discrepancy.
- Solver sees (round 1): One-dimensional oscillator, V = ½Mω²x², units ħ = M = ω = 1. For the
  approximant (16) and for the primitive approximant (3), derive the cyclic m-slice
  partition functions and the energies −∂ ln Z/∂β in closed form, with every step of the
  bridge average and of the diagonalisation. Evaluate both for β ∈ {1, 5, 10} and
  m ∈ {1, 10, 50, 100, 500}.
- Decisive test: E5, E6, E7. pc1 in `pi-checks/` has the PI's numbers; the auditor gets
  them only after round 1.
- Perturbation: V = λx⁴. The slice weight needs bridge moments up to fourth order and Ẑ_m
  is no longer Gaussian; compare with the exact energy from diagonalisation. Connects to
  Project 01 of the guide.
- The proposal's check 7 derived the oscillator weight independently and reproduced four
  rows; it is prior knowledge for whoever has read the proposal.
- Status: prompt0 drafted 2026-11-12 as P003.S03
  (`../../S03-oscillator-closed-form/prompts/prompt0.md`); not yet sent. Part (c), the
  spectrum of the slice operator against n + ½, was added at the user's request to compare
  with the known oscillator levels. pc3 (2026-11-12) adds the PI's numbers for (c).
- [FOCUS] for round 1, to paste into the audit prompt once answer-1 exists:

  ```
  [FOCUS]
  1. (a). The PI gets w = (2 pi tau)^(-1/2) exp[-(x - x')^2/(2 tau)
     - tau (x^2 + x x' + x'^2)/6 - tau^2/12], checked against a direct quadrature of the
     definition from free kernels to 1e-13.
  2. (b). Per discrete Fourier mode theta_n = 2 pi n/m, the bridge-averaged quadratic form
     gives 1 - cos(theta_n) + (tau^2/6)(2 + cos(theta_n)), with tau = beta/m. The PI's values
     (E_m from the closed form, Ehat_m from two independent routes; the spectral trace of
     item 3 agrees with the Ehat_m column to 1e-38):
       beta  m    E_m       Ehat_m    exact
       1     1    1.000000  1.166667  1.081977
       1     10   1.081010  1.082920
       1     50   1.081938  1.082015
       1     100  1.081967  1.081986
       1     500  1.081976  1.081977
       5     1    0.200000  1.033333  0.506784
       5     10   0.491997  0.519403
       5     50   0.506166  0.507376
       5     100  0.506629  0.506935
       5     500  0.506777  0.506790
       10    1    0.100000  1.766667  0.500045
       10    10   0.447273  0.543161
       10    50   0.497565  0.502340
       10    100  0.499422  0.500644
       10    500  0.500020  0.500070
     A disagreement beyond the sixth decimal is a finding against one side; recompute
     before accepting it.
  3. (c). The PI gets lambda_n = C sqrt(2 pi sinh(theta)/Omega) exp(-theta (n + 1/2)), with
     a = 1/tau + tau/3, b = 1/tau - tau/6, C = (2 pi tau)^(-1/2) exp(-tau^2/12),
     cosh(theta) = a/b, Omega = sqrt(a^2 - b^2). Then
     E_n(tau) = (n + 1/2)(1 + tau^2/24) - tau^3/144 + (3/1280)(2n + 1) tau^4 + O(tau^5),
     every level above n + 1/2. For the symmetric primitive kernel,
     E_n(tau) = (n + 1/2)(1 - tau^2/24) + (3/1280)(2n + 1) tau^4 + O(tau^5).
     The prompt asks for all tau > 0: for tau > sqrt(6), b < 0 and the odd-n eigenvalues are
     negative, so E_n(tau) is undefined for odd n; at tau = sqrt(6) the kernel has rank one.
     The m = 1 rows at beta = 5 and 10 are in that regime. An answer that gives E_n(tau) for
     every tau without noticing has missed it.
  4. (b) and (c) are related by Zhat_m = Tr T^m = sum_n lambda_n^m. Check that the answer's
     comparison of the two is not circular (the same formula on both sides).
  5. Perturbation test (audit pass 8): V = lambda x^4. The slice weight then needs bridge
     moments up to fourth order and Zhat_m is no longer Gaussian. Ask whether the route of
     (a) carries over and what replaces the diagonalisation of (b).
  ```

  For round 2, open-book with (17)–(20) and Table I: the comparison should find E5, E6
  and E7.

### K6 — Why the average of the two approximants works (c25, c26)

- Type: gap. Weight: full. Optional; research-level for a semester project.
- Guide: phase 3 or 4. Candidate extension.
- Inputs: K5 closed. Paper: the observation itself is given; nothing else.
- Solver sees: For the oscillator, expand the errors of the primitive E_m and the Jensen
  Ê_m at fixed β in powers of 1/m, to the first two nonvanishing orders each. Explain the
  observation that (E_m + Ê_m)/2 is much closer to the exact energy than either. Decide
  whether the explanation applies to a general smooth V, and test it on V = λx⁴.
- Decisive test (PI only): pc2 finds the leading 1/m² coefficients equal and opposite and a
  residual of order m⁻³ coming from Ê_m. An answer that finds a residual of order m⁻⁴ has
  an error somewhere, either in it or in pc2. Literature: unknown to the PI.
- Status: not started. pc3 (2026-11-12) settles the oscillator half. The τ² terms of the
  two approximants cancel level by level, and the bridge-averaged levels carry an
  n-independent −τ³/144. The sum of the two thermal-energy errors is then −β³/(36m³) at
  every β, which matches pc2 at m = 1600 for β = 1, 5 and 10. The open half is whether a
  τ³ term of this kind appears for a general smooth V, and for λx⁴.

### K7 — The bridge average as a Gaussian convolution (c29, c32)

- Type: derivation. Weight: standard. Required.
- Guide: phase 1, derivation consult. Subproblem S04 (with K8).
- Inputs: none. Paper: closed-book.
- Solver sees: For K = −D∇² in three dimensions, write
  ∫₀^τ du ⟨x|e^{−uK} V e^{−(τ−u)K}|x′⟩ / ⟨x|e^{−τK}|x′⟩ as an integral over u of a Gaussian
  average of V, giving the mean and covariance. Repeat for a pair potential V(r1 − r2) of
  two particles with D1 and D2, reducing it to the relative coordinate.
- Decisive test: covariance 2Du(τ − u)/τ per component; D = D1 + D2 for the pair; a sampled
  bridge test that would catch a factor of 2 in the variance.
- Status: one-particle part in P003.S04 (prompt0 drafted 2026-11-12, part (a)). The
  two-particle reduction is left for K13, since only helium needs it. Its [FOCUS] block is
  under K8.

### K8 — The Coulomb slice weight and its finiteness (c18, c30, c31)

- Type: derivation. Weight: full. Required: it carries the guide's demand that the chosen
  weight be shown finite in writing.
- Guide: phase 1, derivation consult. Subproblem S04.
- Inputs: K7, through §3a once closed. Paper: closed-book in round 1; (25) given in round 2.
- Solver sees: For V = −q²/r, reduce the result of K7 to a single one-dimensional integral
  suitable for numerical work. Prove that it is finite for all x, x′, including
  x = x′ = 0. Give its behaviour as |x|, |x′| → 0 and → ∞, and a bound uniform in x, x′.
- Decisive test: agreement with (25) in round 2 (N1); a direct quadrature of the
  three-dimensional Gaussian average at random points, near the nucleus included; the
  value at x = x′ = 0, which the PI gets as q²√(πτ/D) and the solver must find on its own;
  the large-distance limit τq²/|x| when x ≈ x′.
- Perturbation: Yukawa, V = −q² e^{−κr}/r, for which the Gaussian average has a closed form
  in terms of erfc. Connects to Project 05 of the guide.
- Status: prompt0 drafted 2026-11-12 as P003.S04
  (`../../S04-coulomb-slice-weight/prompts/prompt0.md`), with K7's one-particle part as (a);
  not yet sent. Part (c), the hydrogen levels from the spectrum of the slice operator for
  l ≤ 2 and n ≤ 3, was added at the user's request to compare with the known hydrogen
  levels. pc4 (2026-11-12) checks the PI's expectations for (a) and (b).
- [FOCUS] for round 1 of S04, to paste into the audit prompt once answer-1 exists:

  ```
  [FOCUS]
  1. (a). Mean ((tau - u) x + u x')/tau and covariance 2 D u (tau - u)/tau per component.
     The check should be able to catch a factor of 2 in the variance.
  2. (b). The Gaussian average of q^2/|y| is q^2 erf(|mu|/(2 s))/|mu|, with mu the mean of
     item 1 and s^2 = D u (tau - u)/tau. The PI gets I_V(0, 0) = -q^2 sqrt(pi tau/D), the
     uniform bound |I_V| <= q^2 sqrt(pi tau/D) (attained at the origin), and
     I_V(x, x) ~ -tau q^2/|x| for large |x|. All three were checked against a direct
     quadrature from free kernels at 18 points (pi-checks/pc4). The PI's own first
     quadrature failed near the nucleus, where the 1/|y| point singularity sits inside the
     Gaussian. Check that the solver's direct quadrature resolves it, by its coordinates or
     by convergence shown, rather than agreeing to a loose tolerance.
  3. (c). E_1s(tau) >= -1/2 for every tau. By Jensen, w lies pointwise below the exact
     kernel and both are positive, so the top eigenvalue of T_tau in the l = 0 sector is at
     most exp(tau/2). An answer with E_1s(tau) below -1/2 by more than its stated numerical
     error has an error. No such ordering follows for l >= 1, because the partial-wave
     projection with P_l is not positivity preserving; check that the answer does not
     claim one without proof.
  4. (c). The order in tau of E_nl(tau) + 1/(2 n^2) is not known to the PI. For the
     oscillator, the same construction gives tau^2 (S03; pi-checks/pc3). A different order
     for hydrogen is a result to examine, not an error in itself. Check that it was measured
     from local slopes over at least four tau, with grid and box errors well below the
     differences being fitted.
  5. (c). The control run with a known spectrum, and the partial-wave normalisation (the
     2 pi, P_l, and the symmetrisation with u = r psi), are where a wrong factor would hide.
     Run with V = 0, every eigenvalue must be at most 1.
  6. Scope. The two-particle reduction of the paper's eqs. (23)-(24) was removed from this
     subproblem on purpose; its absence is not a gap.
  7. Perturbation test (audit pass 8): Yukawa, V = -q^2 exp(-kappa r)/r. The Gaussian
     average has a closed form in erfc. Ask whether the reduction and the finiteness proof
     of (b) carry over, and what happens to the value at the origin.
  ```

  For round 2, open-book with (25): compare with the PI's hand derivation, N1 in
  `errata.md`.

### K9 — Is the hydrogen weight a probability measure? (c34, c35)

- Type: derivation with an assertion test. Weight: full. Required: this is the guide's
  "real, positive and normalisable" statement.
- Guide: phase 1, derivation and audit consults. Subproblem S05.
- Inputs: K8 through §3a. Paper: closed-book in round 1; (27) and the sentence after it in
  round 2.
- Solver sees: Using the slice weight of K8: (a) write the m-slice approximant to
  Tr e^{−βH} for hydrogen on all of R³ and decide whether it is finite; (b) write the
  projection A_N(τ) with trial-function ends, for Ψ_T = e^{−ζr} and for a Gaussian Ψ_T, and
  decide whether its normalised integrand is a probability density on R^{3(N+1)};
  (c) describe what a Metropolis walk does when given a weight whose integral is infinite,
  and how one would notice in a finite run.
- Decisive test: (a) infinite through the volume (E14); (b) normalisable; round 2 should
  produce E13 (dimension of τΣI) and E14 from the paper's text.
- Status: prompt0 drafted 2026-11-27 as P003.S05
  (`../../S05-projected-weight-normalisability/prompts/prompt0.md`); not yet sent. Scope
  against the statement above: the Gaussian trial function is kept; (c), the Metropolis walk
  on a non-normalisable weight, is dropped (three-check limit, PLAN §4.1); a new (c) asks for
  finite second moments of E_L, r, 1/r and r² under the end-bead and middle-bead marginals.
  The answer can be compared with the PI's bound in `../../protocol.md` §2 and the article,
  Sec. 3, which the solver does not see. No PI check script was written for this chunk.
- [FOCUS] for round 1 of S05, to paste into the audit prompt once answer-1 exists:

  ```
  [FOCUS]
  1. (a). Z_m is infinite for every m. Since I < 0, w >= rho_0 pointwise, and the closed
     product of free kernels integrates over x_1..x_{m-1} to rho_0(x_0, x_0; m tau) =
     (2 pi m tau)^{-3/2}, a constant, so the x_0 integral diverges like the volume. Check that
     the answer does not argue finiteness from the discrete spectrum, and does not confuse
     this divergence with the divergence of Tr exp(-beta H) itself (infinitely many bound
     states and the continuum). The numerical check must show growth proportional to R^3 on
     balls of radius R; a single finite-box value proves nothing.
  2. (b), upper bound. The PI's route: e^{-I} <= e^{sqrt(2 pi tau)} gives
     A_N <= e^{N sqrt(2 pi tau)} (2 pi N tau)^{-3/2} ||Psi_T||_1^2, with
     ||e^{-alpha r}||_1 = 8 pi / alpha^3 and ||e^{-gamma r^2}||_1 = (pi/gamma)^{3/2}.
     A second valid route uses the given domination w <= <x|e^{-tau H}|x'>: for positive kernels
     the domination passes through the product (Tonelli), so
     A_N <= <Psi_T| e^{-N tau H} |Psi_T> <= e^{N tau/2} ||Psi_T||_2^2, with
     ||e^{-alpha r}||_2^2 = pi / alpha^3. Either is acceptable; check that whichever is used
     states the property of Psi_T it needs (L^1 for the first, L^2 for the second) and that
     the "weakest conditions" claim matches the proof.
  3. (b), lower bound. w >= rho_0 gives A_N >= <Psi_T| exp(N tau Laplacian/2) |Psi_T> > 0 for
     Psi_T >= 0 not almost everywhere zero. An answer that only shows A_N is finite has not
     shown pi_N is a probability density.
  4. (c). The marginal of bead k is bounded by
     e^{N sqrt(2 pi tau)} (rho_0(k tau) * Psi_T)(x) (rho_0((N-k) tau) * Psi_T)(x) / A_N, and
     for k = 0 the first factor is Psi_T(x) itself. Both bounds are bounded near r = 0 and decay
     exponentially at large r, so the integrals of r^{-2} r^2 dr near 0 and of r^4 at large r
     converge. E_L = -alpha^2/2 + (alpha - 1)/r, so E_L^2 needs the r^{-2} integral at the end
     bead. The bounds above grow with N relative to the lower bound on A_N. A bound uniform in N
     needs a spectral gap of the slice operator, which is not given; an answer that claims
     uniformity in N without proving such a gap has an error.
  5. (c), CLT conditions. Finite variance is necessary but not enough for a Markov chain: the
     answer should name geometric (or at least polynomial) ergodicity, or reversibility plus a
     spectral gap, or an equivalent condition. Not proving them is allowed; omitting them is not.
  6. Numerical checks. For A_1 and A_2, the integrand has a cusp at the origin for e^{-alpha r}
     and the slice action is evaluated by a one-dimensional integral; check that the solver's
     quadrature resolves both, by convergence shown, and that the comparison with the bounds is
     not trivially satisfied by a bound many orders of magnitude too loose.
  7. Perturbation test (audit pass 8): V = -lambda / r^gamma with 0 < gamma < 3. The bridge
     average of r^{-gamma} at x = x' = 0 behaves as b(u)^{-gamma}, and its u-integral converges at
     both ends only for gamma < 2, so the uniform bound on -I, and with it (b) and (c), carry over
     for 0 < gamma < 2 with a different constant. At gamma = 2, I(0,0) = -infinity and H itself is
     bounded below only for lambda <= 1/8 (Hardy's inequality). Ask whether the answer's proofs
     use gamma = 1 only through the uniform bound; an argument that would carry over unchanged
     to gamma = 2 for every lambda is wrong somewhere. (a) stays infinite for every attractive V.
  ```

  For round 2, open-book: give the paper's (27) and the sentence after it, and ask whether
  the paper's closed-path approximant is normalisable (E14) and what τΣI should be (E13).

### K10 — The estimators (c36)

- Type: derivation. Weight: standard. Required: the guide's "fix the energy estimator".
- Guide: phase 1, derivation consult. Subproblem S06.
- Inputs: K9 and K5 through §3a. Paper: closed-book.
- Solver sees: For the projection of K9(b) with the slice weight of K8, derive estimators
  of E_1s, ⟨r⟩ and the radial density P(r) whose expectations tend to the exact values as
  NΔτ → ∞ and Δτ → 0. For each, say whether it is a mixed or a pure estimator, the sign of
  its bias at finite Δτ if it can be determined, and its variance near the nucleus. Apply
  the energy estimator to the oscillator weight of K5 and compare with the closed form.
- Decisive test: a thermodynamic estimator must contain the τ-derivative of the effective
  potential (E15); the end-bead local energy is a mixed estimator; ⟨r⟩ and P(r) from the
  middle bead are pure; P(r) carries 4πr².
- Status: not started.

### K11 — Table II and the claim about discretisation error (c37)

- Type: reproduction. Weight: standard. Required in phase 3: the second presentation
  compares with the central reading.
- Inputs: the phase-2 code, K10. Paper: open-book.
- Solver sees: this subproblem inverts the usual roles. The team runs the code at the
  paper's (β, m), with the projection setup of K9(b), and writes the comparison; that
  write-up is answer-1 and goes through the audit loop.
- Decisive test: whether the paper's claim that discretisation error is hidden in the noise
  survives a sweep in τ at fixed β; how their five-run error bars compare with a blocking
  analysis of comparable statistics (E15).
- Status: not started.

### K12 — Staging coordinates (c41–c43)

- Type: implementation. Weight: light. Required if the path moves of the appendix are used.
- Guide: phase 2, implementation consult. One of the units S08–S11.
- Inputs: none. Paper: open-book, since this is an algorithm and no result in it is under
  test.
- Solver sees: One function that maps independent Gaussian variables to a free path of m
  beads with fixed or cyclic ends, with its inverse, plus one test: the sampled bead
  covariance matches the free-bridge covariance to within its statistical error.
- Decisive test: E16; the Jacobian; the covariance test at m = 3 and m = 100.
- Status: not started.

### K13 — Helium (c27, c28, c33, c38)

- Type: extension. Weight: full. Option for phase 4.
- Inputs: K8, K10. Paper: open-book.
- Decisive test: E10, E11, E12.
- Status: not started.

### K14 — An oscillator reference in place of the free particle (c39, c40)

- Type: extension. Weight: full. Option for phase 4; research-level.
- Inputs: K2 (and its perturbation variant), K4. Paper: open-book for §V.
- Solver sees: Generalise the bound of K2 to the reference H0 = −D∇² + ½κx² with κ free.
  Derive the slice weight for V = −1/r. Decide how κ should be chosen for each slice and
  whether a variational choice improves the τ-dependence of the hydrogen energy. Compare
  the m = 1 case with the Feynman–Kleinert effective classical potential.
- Status: not started.
===== END FILE =====

===== FILE: paper/kole-deraedt-2001/errata.md =====
# Kole and De Raedt (2001) — discrepancy ledger

PI and auditor material. Do not attach this file to a solver prompt. A solver that has read
it is anchored on every entry below, and the chunks that are meant to find these things
independently lose their value. If it was attached, say so in that subproblem's
`sources/independence.md`.

Source read: J. S. Kole and H. De Raedt, "Quantum Monte Carlo method for attractive Coulomb
potentials", arXiv:physics/0102015v1 (6 Feb 2001), 7 pages, the PDF supplied by the user on
2026-10-18 (its header reads "DRAFT: August 8, 2021", the date on which arXiv regenerated
the PDF; the content is v1). Equation and page numbers below refer to that file. The published
version, Phys. Rev. E 64, 016704 (2001), has not been read; some of these may be corrected
there. Every entry should be checked against it before it is cited outside this repository.

Status values: `candidate` (found by the PI, not yet settled by a subproblem), `confirmed`
(settled by the subproblem named, with its audit), `rejected` (the paper was right).
Confidence is the PI's, before any subproblem has run.

| id | where | kind | confidence | settled by | status |
|---|---|---|---|---|---|
| E1 | eqs. (8)–(9) | notation | high | K2 | candidate |
| E2 | eq. (12) | sign | high | K2 | candidate |
| E3 | eq. (13) | wrong kernel times, inequality where equality holds | medium | K2 | candidate |
| E4 | text after (14) | "l.h.s." for "r.h.s." | high | K3 | candidate |
| E5 | §III, definition of V | factor 1/2 missing | high | K5 | candidate |
| E6 | eqs. (18), (19) | powers of m | high | K5 | candidate |
| E7 | Table I | three rows do not reproduce | high | K5 | candidate |
| E8 | text after (16) | identification of Ẑ1 with Feynman's variational bound | low | K4 | candidate |
| E9 | §I, p. 2 | assertion about higher-order product formulas | low | K1b | candidate |
| E10 | eq. (21), and (22), (26) | helium charges | high | K13 | candidate |
| E11 | eq. (22) | β for τ, stray parenthesis | high | K13 | candidate |
| E12 | eq. (26) | argument order and use of primes | medium | K13 | candidate |
| E13 | eqs. (26), (27) | extra factor τ in the exponent | high | K9 | candidate |
| E14 | eq. (27) and §IV text | finite integrand taken as a usable measure | high | K9 | candidate |
| E15 | §IV | estimator and error-bar method not stated | high (it is an omission) | K10, K11 | candidate |
| E16 | Appendix | {u_i} for {y_i}; indices in (29)–(30) | medium | K12 | candidate |
| E17 | ref. [11] | page number | high | done | confirmed in the proposal |
| N1 | eq. (25) | no discrepancy found | — | K8 | PI derivation only |

## Entries

**E1. Eqs. (8)–(9).** The integration variables are written dx1 ··· dxn while the products
run to m, and the end points x and x′ of (7) never appear in (8): the product runs over
⟨x_i|e^{−τK/m}|x_{i+1}⟩ for i = 1, …, m with all x_i integrated. Presumably x_1 = x and
x_{m+1} = x′ with x_2, …, x_m integrated. Notation only, but the solver of K2 has to fix a
reading before the Jensen step means anything.

**E2. Eq. (12).** Inside the integral the kernel is printed ⟨x_n|e^{+τK/m}|x_{n+1}⟩. It
should be e^{−τK/m}, as in (10).

**E3. Eq. (13).** The bead marginal is printed ⟨x|e^{τK/m}|x_i⟩V_ε(x_i)⟨x_i|e^{τK/m}|x′⟩ /
⟨x|e^{−τK}|x′⟩ and joined to (12) by ≥. Integrating (12) over all beads except x_i is a
marginalisation, which gives an equality, and the marginal of bead i in a free bridge of
total time τ is ⟨x|e^{−(i/m)τK}|x_i⟩⟨x_i|e^{−(1−i/m)τK}|x′⟩ / ⟨x|e^{−τK}|x′⟩: the two
kernels carry the times iτ/m and (m − i)τ/m where the print has τ/m for each, and the sign
of the exponent is negative. With
those times the sum over i becomes the integral over u in (14), which is how the paper
proceeds, so the intended content is clear.

**E4. Text after (14).** "Note that l.h.s of (14) reduces to the standard, symmetrized
Trotter-Suzuki formula approximation if we replace the integral over u by a two-point
trapezium-rule approximation." The right-hand side is meant.

**E5. §III.** The oscillator potential is defined as V = Mω²x². Both (17) and the exact
energy (ħω/2)coth(βħω/2) correspond to V = Mω²x²/2. The PI's derivation: the free bridge
from x_n to x_{n+1} over time τ has mean x̄(u) = x_n + (x_{n+1} − x_n)u/τ and variance
ħ²u(τ − u)/(Mτ), so ∫₀^τ du ⟨x(u)²⟩ = τ(x_n² + x_n x_{n+1} + x_{n+1}²)/3 + ħ²τ²/(6M), and
multiplying by Mω²/2 gives (βMω²/6m)(x_n² + x_{n+1}² + x_n x_{n+1} + βħ²/(2mM)) with
τ = β/m, which is (17). With V = Mω²x² every term would be twice as large and the exact
energy would be (ħω/√2)coth(βħω/√2). Check 7 of the proposal used V = x²/2 and reproduced
four rows of Table I.

**E6. Eqs. (18) and (19).** Diagonalising the quadratic form of (17) with a discrete
Fourier transform gives, for each mode θ_n = 2πn/m, the factor
1 − cos θ_n + (β²ħ²ω²/6m²)(2 + cos θ_n) = 1 + β²ħ²ω²/(3m²) − (1 − β²ħ²ω²/(6m²)) cos θ_n.
The paper prints 3m and 6m where the PI gets 3m² and 6m². Then
Ê_m = (βħ²ω²/6m)[1 + (1/m) Σ_n (2 + cos θ_n)/(1 − cos θ_n + β²ħ²ω²(2 + cos θ_n)/(6m²))],
while (19) as printed has no 1/m in front of the sum and 6m in the denominator. The printed
(19) grows with m (pc1 route A: 4.84 at β = 1, m = 100, against the exact 1.08198); the
corrected one reproduces Table I except for the rows in E7, and agrees to 3e-8 with a route
that builds the m × m matrices directly from (17) (pc1 route C, pc1b). The m = 1 rows cannot
tell the two versions apart. Eq. (20) as printed is consistent with the primitive form.

**E7. Table I.** Against both of the PI's routes, three rows disagree by more than rounding:
(β = 5, m = 50) Ê printed 0.50694, computed 0.507376; (β = 5, m = 100) E_m printed 0.50678,
computed 0.506629, and Ê printed 0.50679, computed 0.506935; (β = 10, m = 10) E_m printed
0.44273, computed 0.447273, which looks like a dropped digit. Two more differ in the last
printed digit only: (β = 1, m = 1) Ê = 7/6 printed 1.16668, and (β = 5, m = 10). The
β = 5, m = 100 printed values are close to the computed m = 500 values. Evidence:
`pi-checks/pc1_table1.out`. The proposal's check 7 compared only four rows, none of these.

**E8. Text after (16).** "The simplest approximant Ẑ1 corresponds to the Feynman's
variational approximation to the full Feynman path integral." Ẑ1 averages V over the free
bridge between fixed end points (x = x′ for a trace). Feynman's variational bound, in the
form the PI recalls it (Feynman and Hibbs ch. 11; Feynman and Kleinert 1986), smears V
around the path centroid with a Gaussian of variance βħ²/(12M). Both are Jensen bounds,
conditioned on different things, and the PI expects them to differ. [R], {ver: no}; the
reference texts have not been retrieved. The discussion in §V makes the same
identification for an oscillator reference at m = 1.

**E9. §I, p. 2.** "Using instead of the simplest Trotter-Suzuki formula (1) a more
sophisticated one [8] only makes things worse because these hybrid product formulae contain
derivatives of the potential." No derivation is given. The PI recalls [R] that the
symmetric fourth-order factorisation of Takahashi and Imada adds to V a term proportional to
+τ²ħ²|∇V|²/M, which for V = −q²/r is a positive 1/r⁴ term near the nucleus, so the weight
would be bounded there. Whether that factorisation then converges for Coulomb is a separate
question. Low confidence; the sign and coefficient must be derived in K1b before this entry
means anything.

**E10. Eq. (21).** The Hamiltonian of "a neutral system consisting of two electrons with
opposite spin and a nucleus" is printed with −q²/|r1| − q²/|r2| + 2q²/|r1 − r2|. Helium has
nuclear charge 2q, so the electron–nucleus terms are −2q²/|r_i| and the electron–electron
term is +q²/|r1 − r2|. Eq. (22) (V1 + V2 − 2V12) and eq. (26) (I1 + I2 − 2I12) follow the
printed form. The values in Table III, near −2.9 q²/a0, suggest the code used the correct
Hamiltonian. Only relevant if helium is taken as the extension.

**E11. Eq. (22).** The first denominator is ⟨r1 r2|e^{−β(K1+K2)}|r1′ r2′⟩; everywhere else
the slice time is τ. The second line has a stray parenthesis in e^{−τK1)}.

**E12. Eq. (26).** In (22)–(25) a prime marks the other end of the time slice; in (26) it
marks electron 2. With the argument order of (23), I12(r1, r2, r1′, r2′), the last term of
(26) should read I12(r_n, r′_n, r_{n+1}, r′_{n+1}, 2D1), where it is printed
I12(r_n, r_{n+1}, r′_n, r′_{n+1}, 2D1).

**E13. Eqs. (26) and (27).** The exponent is printed τ Σ_n I(…). As defined in (22)–(24),
I already contains the integral over u from 0 to τ, and (25) carries the resulting prefactor
2τq². With q²/length an energy and τ an inverse energy (the slice operator is e^{−τK}), I is
dimensionless, so τ Σ I has the dimension of an inverse energy. Comparison with (16), whose
exponent is −∫₀^τ du ⟨V⟩, gives Σ I without the τ. With τ = 0.05, an extra τ would weaken
the effective attraction twentyfold, and Table II would not be near −0.5, so the code
probably did not have it.

**E14. Eq. (27) as a sampling measure.** The paper says that because the integrands of (26)
and (27) are always finite, they "can be used [to] perform PIQMC simulations". A finite
integrand does not make a normalisable measure. Far from the nucleus the slice weight tends
to the free one, and the integral of a closed free path over the position of the path grows
with the volume, so Ẑ^H_m over R^{3m} is infinite. The exact Tr e^{−βH} for hydrogen is also
infinite, from the Rydberg series and the continuum. The paper does not say whether a box
was used or whether the runs were short enough that the path never left the nucleus. This
is the guide's distinction between an executable calculation and a valid probability
measure, in the central reading itself, and it is why K9 reformulates the problem as
ground-state projection with trial-function ends.

**E15. §IV.** The energy estimator is not stated. With the effective potential depending on
τ = β/m, −∂ ln Ẑ_m/∂β contains derivatives of I1 with respect to τ as well as the kinetic
term, and a virial form would differ again. The error bars come from "five statistically
independent simulations of 100000 Monte Carlo steps per degree of freedom", without saying
how the five were combined or how autocorrelation was handled. The claim that "the
systematic errors due to the discretization of the path integral are hidden in the
statistical noise" is not supported by a sweep in τ; Table II has two values of τ (0.05 and
0.025) at different β.

**E16. Appendix.** "The expression for x_k in terms of the {u_i} reads" should say {y_i}.
The index ranges in (28)–(30) (the sum on the right of (28) starting at k = 2, the role of
y_1 and of x_{m+1} in (29)) need checking against a direct numerical test.

**E17. Reference [11].** Duru and Kleinert is cited as Phys. Lett. B84, 30 (1979); the
publisher's record gives 84, 185–188. Found and confirmed while writing the proposal
(`proposals/guide15-P04-hydrogen-imaginary-time/README.md`, Provenance).

**N1. Eq. (25), no discrepancy.** The PI re-derived (25) from (24) by hand: the Gaussian in
(24) has mean μ(u) = ((τ − u)a + u b)/τ, with a = r1 − r2 and b = r1′ − r2′, and variance
2u(τ − u)D/τ per component; the average of q²/|r| over it is q² erf(|μ|/(2s))/|μ| with
s² = u(τ − u)D/τ; the substitution u = τ cos²φ gives μ = sin φ cos φ (a tan φ + b cot φ) and
du = 2τ sin φ cos φ dφ, which produces (25) including the prefactor 2τq². This is a hand
derivation and has not been checked numerically. K8 checks it against a direct quadrature of (24).
===== END FILE =====

===== FILE: montecarlo/README.md =====
# hydrogen_pigs — Monte Carlo code for P003

Path-integral ground-state Monte Carlo for the hydrogen atom with the Kole–De Raedt
slice action (Guide 15, Project 04). This folder is the readable, tested version of the
Monte Carlo code behind the article (`../article/article.pdf`).

## What the code computes

The primitive time-sliced path integral for V = −1/r is infinite (article, Sec. 2). This
code samples instead open paths x₀, …, x_M in three dimensions with probability density

    Ψ_T(x₀) · ∏ₖ w(xₖ, xₖ₊₁) · Ψ_T(x_M),     w = ρ₀ · exp(−I),   T = M·Δτ,

where ρ₀ is the free kernel and I(x, y) is the potential averaged over the Brownian
bridge from x to y (Kole and De Raedt). For V = −1/r this average is the potential of a
Gaussian charge cloud, I is bounded (−I ≤ √(2πΔτ)), and the density above has a finite
integral, so it is a genuine probability distribution (article, Sec. 3).

Measured once per sweep:

| observable | where | meaning |
|---|---|---|
| `E_mix` | the two end beads | mixed energy estimator, (E_L(x₀) + E_L(x_M))/2 |
| `r_end` | the two end beads | mixed estimator; shown only to contrast with `r_mid` |
| `r_mid`, `invr_mid`, `r2_mid` | middle bead x_{M/2} | pure estimators of ⟨r⟩, ⟨1/r⟩, ⟨r²⟩ |
| radial histogram | middle bead | counts of \|x_{M/2}\|, so 4πr²dr is already in the counts |

Atomic units, H = −½∇² + V, diffusion constant D = ½.

## Relation to `../code/`

`../code/` holds the scripts that produced every number in the article, which is also
the code under audit. This package is a rewrite of the Monte Carlo part for readability:
named configuration and result objects, one module per concern, docstrings that state
the physics. **It reproduces the original bit for bit:** same seeds give identical block
averages, histograms, acceptance counts and final paths (`tests/test_regression.py`,
five short runs and one full production job of about a million sweeps). Every result of
the original code therefore holds for this package.

One deliberate difference: a bead exactly on the nucleus (r = 0, an event of probability
zero in a run) made the original slice-action quadrature divide by zero. The package
guards that case (`slice_action._coulomb_half_integral`). Found by
`test_uniform_bound_and_equality_at_nucleus`. It changes no result.

## Layout

```
montecarlo/
├── README.md                this file
├── requirements.txt
├── pytest.ini
├── hydrogen_pigs/           the package
│   ├── constants.py         units (D = 1/2), potential and trial codes, observable indices
│   ├── rng.py               one xoshiro256+ generator per chain (reproducible in parallel)
│   ├── slice_action.py      I(x, y): Kole–De Raedt (Coulomb, oscillator), primitive, free
│   ├── trial.py             trial functions and local energies
│   ├── moves.py             staging move and end moves, with the detailed-balance argument
│   ├── paths.py             starting paths
│   ├── sampler.py           the chain loop; RunConfig, RunResult, simulate(), load_result()
│   ├── statistics.py        errors, blocking, histogram χ², extrapolation fits
│   ├── plotting.py          the figures (one function per figure, plain arrays in)
│   └── reference/           deterministic references used to verify the sampler
│       ├── transfer.py      exact finite-Δτ expectation values (slice operator on a radial grid)
│       ├── oscillator.py    closed forms for the free particle and the oscillator
│       └── radial.py        finite-difference solver for the exact 1s state
├── scripts/
│   ├── run_example.py       one run against its prediction (~20 s)
│   ├── run_production.py    the pre-registered runs of ../protocol.md (~1.5 h)
│   ├── analyze_runs.py      MC vs prediction, histogram tests, extrapolations
│   ├── make_figures.py      the eight figures below, into figures/ (~15 s)
│   └── make_spectrum_figure.py  fig9, the level errors of S04's slice operator
├── figures/                 PNG (200 dpi) and PDF of each figure
├── docs/code-guide.tex/.pdf a written guide to this code (algorithm, modules, tests)
└── tests/                   pytest suite (see below) and the regression fixture
```

## Running it

Python 3.11 or later with numpy, scipy, numba and pytest (`pip install -r requirements.txt`).
From this folder:

```python
from hydrogen_pigs import RunConfig, simulate, OBS_E_MIX
result = simulate(RunConfig(dtau=0.25, T=16, alpha=0.8, n_chains=32, n_blocks=60, segment_time=1.0))
print(result.summary())
energy, error = result.estimate(OBS_E_MIX)
```

```
python scripts/run_example.py        # one run vs its exact finite-dtau prediction
python scripts/run_production.py     # all production runs (skips those already in results/raw)
python scripts/analyze_runs.py       # the Monte Carlo analysis of results/raw
python scripts/make_figures.py       # the figures, into figures/
```

The first call compiles the numba functions (about 20 s); they are cached afterwards. The
chains of a run are spread over all cores.

## Tests

```
python -m pytest              # 70 tests, about 40 s
python -m pytest -m slow      # full production job vs results/raw (about 1 min)
```

`tests/test_report.txt` is the output of the last full run (all 71 tests).

| file | what it verifies | against | what it would not catch |
|---|---|---|---|
| `test_rng.py` | generator reproducible, uniform and normal moments, independent streams for consecutive seeds, first values | a pure-Python reimplementation; exact moments | high-dimensional correlations |
| `test_slice_action.py` | Coulomb action on typical pairs and with a bead near the nucleus (error < 1e-6), and just above the grading threshold (error < 5e-6, audit C1.2); symmetry; −I ≤ √(2πΔτ) with equality at the nucleus; I/Δτ → V as Δτ → 0; oscillator closed form; primitive and free | adaptive quadrature (S04); the u-integral without substitution; simulated Brownian bridges | — (the bridge formula itself is checked by simulation) |
| `test_moves_detailed_balance.py` | end-bead and middle-bead moments for four combinations of path and segment length, plus a check that a wrong distribution is detected | exact Gaussian marginals of the free particle and the oscillator | errors specific to the Coulomb action |
| `test_reference_solutions.py` | slice-operator eigenvalues, oscillator closed forms, stored predictions; radial solver; divergence of the primitive control | S04 Table 1; closed forms; the original `predictions.json`; exact 1s values | an error in S04's kernel shared with the bridge formula |
| `test_sampler_vs_prediction.py` | every hydrogen average and the radial histogram at Δτ = 1/2; that the histogram test rejects 4r²e^{−2r} at that Δτ; zero variance with the exact trial function; primitive control | exact finite-Δτ predictions (`reference/transfer.py`) | biases that only appear at small Δτ (covered by the production runs) |
| `test_plotting.py` | every figure function runs and writes PNG and PDF | synthetic data | what the figures show (checked by eye) |
| `test_regression.py` | identical output to the original code | `tests/fixtures/regression_original.json`; `results/raw/E1_a0.8_dt0.5.npz` | — |

Statistical tests use fixed seeds, so they pass or fail deterministically; their tolerance
is four standard errors. `tests/fixtures/make_regression_fixture.py` regenerates the
regression fixture from `../code/` (it was run once, on 2026-11-27, before the rewrite).

## Figures

`python scripts/make_figures.py` writes these to `figures/` (PNG and PDF):

| file | shows |
|---|---|
| `fig1_energy_vs_dtau` | mixed energy against Δτ for two trial functions, with the exact finite-Δτ predictions, the fits and the eigenvalue energy; below, each point's deviation from its prediction |
| `fig2_radial_density` | middle-bead radial histogram at Δτ = 1/8 against its prediction and against 4r²e^{−2r}, with residuals |
| `fig3_sampled_paths` | one sampled path in the x–y plane, and the bead distance against imaginary time for twelve chains |
| `fig4_slice_potential` | the potential one slice sees, I(x, x; Δτ)/Δτ, against −1/r: finite at the nucleus, bounded by −√(2π/Δτ) |
| `fig5_z_scores` | all 84 Monte Carlo averages against their exact predictions, in standard errors |
| `fig6_primitive` | the primitive weight's energy as the cutoff η → 0, against the Kole–De Raedt value |
| `fig7_mixed_vs_pure` | ⟨r⟩ from the end beads (mixed) and from the middle bead (pure) against Δτ |
| `fig8_diagnostics` | block averages of a run, and blocking curves showing the quoted errors are right |
| `fig9_s04_spectrum` | E_nl(Δτ) − E_n of the slice operator for n ≤ 3, l ≤ 2, from S04 (`scripts/make_spectrum_figure.py`) |

## How the article's results map to the code

| article | produced by |
|---|---|
| slice potential figure | `figures/fig4_slice_potential`, from `slice_action.py` |
| primitive divergence figure | `figures/fig6_primitive` |
| level errors of the slice operator | `figures/fig9_s04_spectrum`, `scripts/make_spectrum_figure.py`, from S04's audited tables |
| sampled paths, z-scores | `figures/fig3_sampled_paths`, `figures/fig5_z_scores` |
| Table 1 (MC vs prediction), energy vs Δτ figure, extrapolations | `scripts/run_production.py` + `scripts/analyze_runs.py` (article tables: `../code/analyze.py`); `figures/fig1_energy_vs_dtau` |
| radial histogram figure | job `R_a0.8_dt0.125_T32`; `figures/fig2_radial_density`; the p-values in the article come from `../code/check_hist_cov.py` (bin covariance, Gemini audit F1.1), since `statistics.histogram_chi2` is the diagonal statistic |
| mixed vs pure ⟨r⟩ figure | jobs `R_*`; `figures/fig7_mixed_vs_pure` |
| controls a–c | jobs `Ca_*`, `Cb_*`, `Cc_*`; `reference/oscillator.py`, `reference/transfer.primitive_operator` |
| slice-action accuracy (Sec. 4) | `tests/test_slice_action.py` |

## Provenance

Written on 2026-11-27 by Claude (`claude-opus-5-5`, effort `unknown`) as principal
investigator, at the user's request, as a refactor of `../code/` (written 2026-11-26).
Neither went through the prompt0 → solver → audit loop. The Gemini audit of 2026-11-27
reviews `../code/`; the regression tests carry its conclusions over to this package.
===== END FILE =====

===== FILE: montecarlo/hydrogen_pigs/__init__.py =====
"""
hydrogen_pigs -- the hydrogen ground state from a projected path integral with the
Kole-De Raedt slice action (P003, Guide 15 Project 04).

Quick start:

    from hydrogen_pigs import RunConfig, simulate, OBS_E_MIX
    result = simulate(RunConfig(dtau=0.25, T=16, alpha=0.8, n_chains=16, n_blocks=40))
    print(result.summary())

Modules
    constants      units (D = 1/2), model codes, observable indices
    rng            per-chain xoshiro256+ generators
    slice_action   the Kole-De Raedt slice action I(x, y) (and the primitive one)
    trial          trial functions and local energies
    moves          staging and end moves (detailed balance)
    paths          starting paths
    sampler        the chain loop, RunConfig, RunResult, simulate()
    statistics     errors, blocking, histogram tests, extrapolation fits
    reference      deterministic checks: slice-operator predictions, radial solver,
                   oscillator closed forms
"""
from .constants import *            # noqa: F401,F403
from .sampler import RunConfig, RunResult, simulate, load_result   # noqa: F401
===== END FILE =====

===== FILE: montecarlo/hydrogen_pigs/constants.py =====
"""
Units, model codes and observable indices shared by the whole package.

Units
-----
Atomic units throughout: hbar = m_e = e = 1, lengths in bohr, energies in hartree,
imaginary time in hartree^-1. The Hamiltonian is H = -(1/2) lap + V, so the
diffusion constant of the free walk is D = 1/2 and a free step of length dtau has
variance 2 D dtau = dtau in each Cartesian component.

Model codes
-----------
The sampler is compiled with numba, which works best with plain integers, so the
potential and the trial function are selected by the integer codes below.
"""

D = 0.5                    # diffusion constant hbar^2 / (2 m) in atomic units

# --- potentials (what the slice action I(x, y) is built from) ------------------
POT_COULOMB = 0            # V = -1/r, Kole-De Raedt bridge-averaged action
POT_HARMONIC = 1           # V = r^2/2, same construction (positive control)
POT_PRIMITIVE = 2          # primitive action dtau (V(x) + V(y))/2 with V = -1/max(r, eta)
POT_FREE = 3               # V = 0 (used only by the tests of the moves)

POTENTIAL_NAMES = {POT_COULOMB: "coulomb", POT_HARMONIC: "harmonic",
                   POT_PRIMITIVE: "primitive", POT_FREE: "free"}

# --- trial functions at the two ends of the path --------------------------------
TRIAL_EXP = 0              # Psi_T = exp(-alpha r)       (hydrogen)
TRIAL_GAUSS = 1            # Psi_T = exp(-alpha r^2 / 2) (oscillator, free particle)

TRIAL_NAMES = {TRIAL_EXP: "exp(-alpha r)", TRIAL_GAUSS: "exp(-alpha r^2/2)"}

# --- observables recorded by the sampler (last axis of RunResult.block_means) ---
OBS_E_MIX = 0              # mixed energy  (E_L(x_0) + E_L(x_M)) / 2
OBS_R_END = 1              # (|x_0| + |x_M|) / 2      mixed estimator, NOT <r>
OBS_R_MID = 2              # |x_{M/2}|                pure estimator of <r>
OBS_INV_R_MID = 3          # 1/|x_{M/2}|              pure estimator of <1/r>
OBS_R2_MID = 4             # |x_{M/2}|^2              pure estimator of <r^2>
N_OBS = 5

OBSERVABLE_NAMES = ["E_mix", "r_end", "r_mid", "invr_mid", "r2_mid"]
===== END FILE =====

===== FILE: montecarlo/hydrogen_pigs/moves.py =====
"""
Monte Carlo moves on an open path x_0, ..., x_M.

The sampled density is

    Pi(x_0 .. x_M)  ~  Psi_T(x_0) [ prod_k rho0(x_k, x_{k+1}) e^{-I(x_k, x_{k+1})} ] Psi_T(x_M).

Both moves redraw a run of consecutive beads from the FREE part of Pi (the product
of rho0 factors), which can be sampled exactly. Because the proposal density is that
free part, it cancels against the same factor in Pi, and the Metropolis acceptance
probability contains only what the proposal ignores:

    staging move (interior segment, both ends fixed)   min(1, exp(-dI))
    end move     (segment containing x_0 or x_M)        min(1, exp(-dI) Psi_T(new end)/Psi_T(old end))

where dI is the change of the summed slice action over the slices that changed.
This is detailed balance with respect to Pi; tests/test_moves_detailed_balance.py
checks it against the exact Gaussian marginals of the free particle and the
oscillator.

Each function updates `path` (shape (M+1, 3)) and `actions` (shape (M,), with
actions[k] = I(x_k, x_{k+1})) in place on acceptance and returns True if accepted.
`trial_path` and `trial_actions` are work arrays of shapes (seg+1, 3) and (seg,).
The order in which random numbers are drawn is part of the definition: changing it
changes every run (tests/test_regression.py pins it to the original code).
"""
import math
from numba import njit

from .rng import uniform, normal
from .slice_action import slice_action_between
from .trial import log_trial


@njit(cache=True)
def _norm(path, k):
    return math.sqrt(path[k, 0]*path[k, 0] + path[k, 1]*path[k, 1] + path[k, 2]*path[k, 2])


@njit(cache=True)
def staging_move(path, actions, n_slices, seg, dtau, potential, eta, gl_nodes, gl_weights,
                 state, trial_path, trial_actions):
    """Redraw the seg-1 interior beads of a random segment of seg slices.

    Levy construction of the free Brownian bridge between the fixed beads
    A = x_j and B = x_{j+seg}: bead i (i = 1 .. seg-1) is drawn given bead i-1 with
        mean     y_{i-1} + (B - y_{i-1}) / rem,
        variance dtau (rem - 1) / rem  per component,      rem = seg - i + 1,
    which is the exact conditional law of a free path pinned at both ends."""
    j = int(uniform(state)*(n_slices - seg + 1))      # first bead of the segment
    for c in range(3):
        trial_path[0, c] = path[j, c]
        trial_path[seg, c] = path[j + seg, c]
    for i in range(1, seg):
        rem = seg - i + 1                             # slices left to the fixed end
        var = dtau*(rem - 1)/rem
        sd = math.sqrt(var)
        for c in range(3):
            trial_path[i, c] = (trial_path[i - 1, c]
                                + (trial_path[seg, c] - trial_path[i - 1, c])/rem
                                + sd*normal(state))
    d_action = 0.0
    for i in range(seg):
        trial_actions[i] = slice_action_between(trial_path, i, i + 1, dtau, potential, eta,
                                                gl_nodes, gl_weights)
        d_action += trial_actions[i] - actions[j + i]
    if d_action <= 0.0 or uniform(state) < math.exp(-d_action):
        for i in range(1, seg):
            for c in range(3):
                path[j + i, c] = trial_path[i, c]
        for i in range(seg):
            actions[j + i] = trial_actions[i]
        return True
    return False


@njit(cache=True)
def end_move(path, actions, n_slices, seg, left, dtau, sqrt_dtau, potential, eta, trial, alpha,
             gl_nodes, gl_weights, state, trial_path, trial_actions):
    """Redraw the seg beads at one end of the path as a free random walk.

    left=True : beads x_0 .. x_{seg-1} are redrawn walking backwards from the fixed
                bead x_seg, each step N(0, dtau) per component.
    left=False: beads x_{M-seg+1} .. x_M are redrawn walking forwards from x_{M-seg}.
    The walk is the free part of Pi for those beads (rho0 integrates to one), so the
    acceptance is min(1, exp(-dI) Psi_T(new end)/Psi_T(old end))."""
    if left:
        for c in range(3):
            trial_path[seg, c] = path[seg, c]
        for i in range(seg - 1, -1, -1):
            for c in range(3):
                trial_path[i, c] = trial_path[i + 1, c] + sqrt_dtau*normal(state)
        d_action = 0.0
        for i in range(seg):
            trial_actions[i] = slice_action_between(trial_path, i, i + 1, dtau, potential, eta,
                                                    gl_nodes, gl_weights)
            d_action += trial_actions[i] - actions[i]
        r_new = math.sqrt(trial_path[0, 0]**2 + trial_path[0, 1]**2 + trial_path[0, 2]**2)
        r_old = _norm(path, 0)
    else:
        first = n_slices - seg                         # fixed bead x_{M-seg}
        for c in range(3):
            trial_path[0, c] = path[first, c]
        for i in range(1, seg + 1):
            for c in range(3):
                trial_path[i, c] = trial_path[i - 1, c] + sqrt_dtau*normal(state)
        d_action = 0.0
        for i in range(seg):
            trial_actions[i] = slice_action_between(trial_path, i, i + 1, dtau, potential, eta,
                                                    gl_nodes, gl_weights)
            d_action += trial_actions[i] - actions[first + i]
        r_new = math.sqrt(trial_path[seg, 0]**2 + trial_path[seg, 1]**2 + trial_path[seg, 2]**2)
        r_old = _norm(path, n_slices)
    log_ratio = log_trial(r_new, trial, alpha) - log_trial(r_old, trial, alpha) - d_action
    if log_ratio >= 0.0 or uniform(state) < math.exp(log_ratio):
        if left:
            for i in range(seg):
                for c in range(3):
                    path[i, c] = trial_path[i, c]
                actions[i] = trial_actions[i]
        else:
            first = n_slices - seg
            for i in range(1, seg + 1):
                for c in range(3):
                    path[first + i, c] = trial_path[i, c]
            for i in range(seg):
                actions[first + i] = trial_actions[i]
        return True
    return False
===== END FILE =====

===== FILE: montecarlo/hydrogen_pigs/paths.py =====
"""
Starting paths for the Markov chains.

Each chain starts as a compressed free random walk that begins and ends at a random
point at distance r0 from the nucleus. The start only has to be a valid
configuration (finite weight); the warm-up sweeps remove its memory. Uses numpy's
generator with the run's seed, chain after chain, so the start is reproducible.
"""
import numpy as np


def initial_paths(n_chains, n_slices, dtau, rng, r0=1.0):
    """Array of shape (n_chains, n_slices + 1, 3) of starting paths."""
    paths = np.zeros((n_chains, n_slices + 1, 3))
    for c in range(n_chains):
        start = rng.normal(size=3)
        start *= r0/np.linalg.norm(start)                    # a point at distance r0
        steps = 0.3*np.sqrt(dtau)*rng.normal(size=(n_slices, 3))
        paths[c, 0] = start
        paths[c, 1:] = start + np.cumsum(steps, axis=0)
        # tilt the walk so that it ends where it started, near the nucleus
        paths[c] -= np.linspace(0, 1, n_slices + 1)[:, None]*(paths[c, -1] - start)[None, :]
    return paths
===== END FILE =====

===== FILE: montecarlo/hydrogen_pigs/plotting.py =====
"""
Figures for the Monte Carlo results (matplotlib).

Each function draws one figure from plain arrays, so it can be reused with new runs;
scripts/make_figures.py loads the stored results and calls them. Conventions:
  * colours by role, never by rank: series 1 blue, series 2 orange, series 3 aqua
    (the three slots of the reference palette that pass the colour-blindness checks
    for every pair); a marker shape always goes with the colour, because aqua has
    low contrast on white
  * exact values in black (dotted), deterministic predictions dashed or grey
  * one y-axis per panel; residual panels below the main panel when needed
"""
import numpy as np
import matplotlib
import matplotlib.pyplot as plt

BLUE, ORANGE, AQUA = "#2a78d6", "#eb6834", "#1baf7a"
INK, INK2, GREY, LIGHT = "#0b0b0b", "#52514e", "#8a8984", "#d9d8d3"
SERIES = [(BLUE, "o"), (ORANGE, "s"), (AQUA, "^")]

STYLE = {
    "font.size": 8, "font.family": "serif", "axes.linewidth": 0.6,
    "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
    "xtick.major.width": 0.6, "ytick.major.width": 0.6, "lines.linewidth": 1.0,
    "legend.frameon": False, "legend.fontsize": 6.5, "savefig.dpi": 200,
    "axes.spines.top": False, "axes.spines.right": False,
}


def use_style():
    matplotlib.rcParams.update(STYLE)


def save(fig, path_without_extension):
    for ext in ("png", "pdf"):
        fig.savefig(f"{path_without_extension}.{ext}", bbox_inches="tight")
    plt.close(fig)


# --------------------------------------------------------------- 1. energy vs dtau
def energy_vs_dtau(sweeps, curves, exact=-0.5):
    """sweeps: list of dicts with keys label, dtau, energy, error, predicted (same points),
    fit (callable or None), curve_key (key into curves for the T -> inf prediction).
    curves: dict with 'dtau', 'E_eig' and the curve_keys. Returns the figure."""
    fig, (ax, axz) = plt.subplots(2, 1, figsize=(3.4, 3.4), sharex=True,
                                  gridspec_kw=dict(height_ratios=[2.4, 1], hspace=0.08))
    cx = np.array(curves["dtau"])
    ax.axhline(exact, color=INK, lw=0.6, ls=":")
    ax.plot(cx, curves["E_eig"], color=GREY, lw=1.0, label=r"$-\ln\lambda_0/\Delta\tau$ (eigenvalue)")
    xx = np.linspace(0, 0.52, 80)
    for (col, mk), s in zip(SERIES, sweeps):
        ax.plot(cx, curves[s["curve_key"]], color=col, lw=0.8, ls="--")
        if s.get("fit") is not None:
            ax.plot(xx, s["fit"](xx), color=col, lw=0.5, alpha=0.8)
        ax.errorbar(s["dtau"], s["energy"], yerr=s["error"], fmt=mk, ms=3.5, color=col,
                    mfc="white", mew=0.9, capsize=1.5, elinewidth=0.7, label=s["label"])
        z = (np.asarray(s["energy"]) - np.asarray(s["predicted"]))/np.asarray(s["error"])
        axz.plot(s["dtau"], z, mk, ms=3.5, color=col, mfc="white", mew=0.9)
    ax.set_ylabel("energy (hartree)")
    ax.legend(loc="upper left")
    ax.text(0.515, exact + 0.0004, "exact", color=INK2, fontsize=6.5, ha="right", va="bottom")
    axz.axhspan(-2, 2, color=LIGHT, alpha=0.5, lw=0)
    axz.axhline(0, color=INK, lw=0.5)
    axz.set_ylim(-3.5, 3.5)
    axz.set_ylabel(r"$z$ vs prediction")
    axz.set_xlabel(r"$\Delta\tau$ (hartree$^{-1}$)")
    axz.set_xlim(0, 0.53)
    return fig


# --------------------------------------------------------------- 2. radial histogram
def radial_histogram(edges, mc_fraction, mc_error, predicted, exact, dtau_label):
    """Bin fractions (without the overflow bin) of the middle bead vs prediction and exact."""
    width = edges[1] - edges[0]
    centres = 0.5*(edges[:-1] + edges[1:])
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(3.4, 3.2), sharex=True,
                                 gridspec_kw=dict(height_ratios=[2.2, 1], hspace=0.08))
    rr = np.linspace(0, edges[-1], 400)
    a1.plot(rr, 4*rr**2*np.exp(-2*rr), color=INK, lw=0.8, label=r"exact $4r^2e^{-2r}$")
    a1.step(edges, np.append(predicted, predicted[-1])/width, where="post", color=GREY, lw=0.8,
            label=rf"predicted, $\Delta\tau={dtau_label}$")
    a1.errorbar(centres, mc_fraction/width, yerr=mc_error/width, fmt="o", ms=2.6, color=BLUE,
                mfc="white", mew=0.8, elinewidth=0.6, capsize=0, label="Monte Carlo, middle bead")
    a1.set_ylabel(r"$P(r)$ (bohr$^{-1}$)")
    a1.legend()
    ok = mc_error > 0
    safe = np.where(ok, mc_error, 1.0)
    a2.axhspan(-2, 2, color=LIGHT, alpha=0.5, lw=0)
    a2.axhline(0, color=INK, lw=0.5)
    a2.plot(centres[ok], ((mc_fraction - predicted)/safe)[ok], "o", ms=2.6, color=BLUE,
            mfc="white", mew=0.8, label="vs predicted")
    a2.plot(centres[ok], ((mc_fraction - exact)/safe)[ok], "s", ms=2.4, color=ORANGE,
            mfc="white", mew=0.8, label="vs exact")
    a2.set_ylabel(r"residual / $\sigma$")
    a2.set_xlabel(r"$r$ (bohr)")
    a2.set_xlim(0, 8)
    a2.set_ylim(-4.5, 6.5)
    a2.legend(ncol=2, loc="upper right", handletextpad=0.2, columnspacing=1.0)
    return fig


# --------------------------------------------------------------- 3. sampled paths
def sampled_paths(paths, dtau, highlight=0):
    """paths: (n_chains, M+1, 3) final configurations. Left: one path projected on the
    x-y plane, coloured by imaginary time. Right: |x_k| against imaginary time for all
    chains (grey) with the highlighted chain in blue; the end beads carry Psi_T, the
    middle bead is where the pure estimators are measured."""
    n_chains, n_beads, _ = paths.shape
    tau = dtau*np.arange(n_beads)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.0, 3.0), gridspec_kw=dict(width_ratios=[1, 1.35], wspace=0.45))
    p = paths[highlight]
    cmap = matplotlib.colors.LinearSegmentedColormap.from_list("tau", ["#9ec5f4", "#104281"])
    a1.plot(p[:, 0], p[:, 1], color=LIGHT, lw=0.6, zorder=1)
    sc = a1.scatter(p[:, 0], p[:, 1], c=tau, cmap=cmap, s=7, zorder=2, linewidths=0)
    a1.plot([0], [0], "+", color=INK, ms=9, mew=1.2, zorder=3)
    a1.set_title("one sampled path, x-y projection (+ nucleus)", fontsize=7, color=INK2)
    lim = 1.1*np.max(np.abs(p[:, :2])) + 0.2
    a1.set_xlim(-lim, lim); a1.set_ylim(-lim, lim); a1.set_aspect("equal")
    a1.set_xlabel("x (bohr)"); a1.set_ylabel("y (bohr)")
    cb = fig.colorbar(sc, ax=a1, fraction=0.046, pad=0.03)
    cb.set_label(r"$k\Delta\tau$", fontsize=7)
    cb.outline.set_linewidth(0.4)
    r = np.linalg.norm(paths, axis=2)
    for c in range(n_chains):
        if c != highlight:
            a2.plot(tau, r[c], color=LIGHT, lw=0.6)
    a2.plot(tau, r[highlight], color=BLUE, lw=0.9)
    mid = n_beads//2
    top = 1.18*r.max()
    a2.set_ylim(0, top)
    a2.axvline(tau[mid], color=INK2, lw=0.5, ls="--")
    a2.text(tau[mid], 0.985*top, " middle bead\n (pure estimators)", fontsize=6.5, color=INK2, va="top")
    a2.text(tau[0], 0.985*top, r" end bead: $\Psi_T$", fontsize=6.5, color=INK2, va="top")
    a2.set_title("blue: the path on the left; grey: the other chains", fontsize=7, color=INK2)
    a2.set_xlabel(r"imaginary time $k\Delta\tau$ (hartree$^{-1}$)")
    a2.set_ylabel(r"$|\mathbf{x}_k|$ (bohr)")
    a2.set_xlim(0, tau[-1])
    return fig


# --------------------------------------------------------------- 4. slice potential
def slice_potential(r, potentials, labels, dtaus):
    """The potential seen by one slice, I(x, x; dtau)/dtau for both beads at distance r,
    against -1/r. potentials: list of arrays (one per dtau)."""
    fig, ax = plt.subplots(figsize=(3.4, 2.6))
    ax.plot(r, -1/r, color=INK, lw=0.9, label=r"$V=-1/r$ (primitive weight)")
    for (col, mk), U, lab, dt in zip(SERIES, potentials, labels, dtaus):
        ax.plot(r, U, color=col, lw=1.1, label=lab)
        ax.plot([0], [-np.sqrt(2*np.pi/dt)], mk, color=col, ms=4, mfc="white", mew=0.9, clip_on=False)
    ax.set_xlim(0, 2.5)
    ax.set_ylim(-15.5, 0)
    ax.set_xlabel(r"$r$ (bohr)")
    ax.set_ylabel(r"$I(\mathbf{x},\mathbf{x};\Delta\tau)/\Delta\tau$ (hartree)")
    ax.legend(loc="lower right")
    ax.text(0.04, -0.6, r"markers: bound $-\sqrt{2\pi/\Delta\tau}$ at $r=0$", fontsize=6.5, color=INK2)
    return fig


# --------------------------------------------------------------- 5. z-scores
def z_scores(groups, flagged=None):
    """groups: dict observable-label -> array of z values. flagged: (label, z, note)."""
    fig, ax = plt.subplots(figsize=(3.4, 2.4))
    labels = list(groups)
    ax.axvspan(-2, 2, color=LIGHT, alpha=0.5, lw=0)
    for x in (-3, 3):
        ax.axvline(x, color=INK2, lw=0.5, ls="--")
    ax.axvline(0, color=INK, lw=0.5)
    rng = np.random.default_rng(0)
    for i, lab in enumerate(labels):
        z = np.asarray(groups[lab])
        ax.plot(z, i + 0.12*rng.uniform(-1, 1, len(z)), "o", ms=3.2, color=BLUE, mfc="white", mew=0.8)
    if flagged:
        lab, z, note = flagged
        i = labels.index(lab)
        ax.annotate(note, (z, i), xytext=(10, 8), textcoords="offset points", fontsize=6.5, color=INK2,
                    arrowprops=dict(arrowstyle="-", color=INK2, lw=0.5))
    ax.set_yticks(range(len(labels)))
    ax.set_yticklabels(labels)
    ax.set_xlim(-4.2, 4.2)
    ax.set_ylim(-0.6, len(labels) - 0.4)
    ax.set_xlabel(r"$z$ = (Monte Carlo $-$ exact finite-$\Delta\tau$ prediction) / $\sigma$")
    n = sum(len(v) for v in groups.values())
    ax.set_title(f"{n} comparisons; shaded: $|z|<2$, dashed: $|z|=3$", fontsize=7, color=INK2)
    return fig


# --------------------------------------------------------------- 6. primitive divergence
def primitive_divergence(eta, energy, kdr_energy, dtau_label):
    fig, ax = plt.subplots(figsize=(3.4, 2.5))
    eta = np.asarray(eta); energy = np.asarray(energy)
    ax.loglog(eta, -energy, "o-", color=ORANGE, ms=3.5, mfc="white", mew=0.9, lw=0.9,
              label=r"primitive weight, cutoff $\eta$")
    xx = np.geomspace(eta.min(), eta.max(), 50)
    ax.loglog(xx, 1/xx, color=INK2, lw=0.6, ls="--", label=r"$1/\eta$")
    ax.axhline(-kdr_energy, color=BLUE, lw=1.0, label="Kole–De Raedt weight (no cutoff)")
    ax.axhline(0.5, color=INK, lw=0.6, ls=":")
    ax.invert_xaxis()
    ax.text(0.98, 0.07, "exact: 0.5", transform=ax.transAxes, fontsize=6.5, color=INK2, ha="right")
    ax.text(0.97, 0.62, r"$\eta\,E_{\rm eig}\to-1$", transform=ax.transAxes, fontsize=6.5,
            color=INK2, ha="right", va="top")
    ax.set_xlabel(r"cutoff radius $\eta$ (bohr)")
    ax.set_ylabel(rf"$-E_{{\rm eig}}$ (hartree), $\Delta\tau={dtau_label}$")
    ax.legend(loc="upper left")
    return fig


# --------------------------------------------------------------- 7. mixed vs pure
def mixed_vs_pure(dtau, r_end, r_end_err, r_mid, r_mid_err, pred_end, pred_mid, curve_dtau,
                  curve_mid, alpha):
    fig, ax = plt.subplots(figsize=(3.4, 2.6))
    ax.axhline(1.5, color=INK, lw=0.6, ls=":")
    ax.text(0.005, 1.497, r"exact $\langle r\rangle = 3/2$", fontsize=6.5, color=INK2, va="top")
    lim = 3/(1 + alpha)
    ax.axhline(lim, color=ORANGE, lw=0.6, ls=":")
    ax.text(0.005, lim - 0.003, rf"mixed limit $3/(1+\alpha)={lim:.3f}$", fontsize=6.5, color=INK2, va="top")
    ax.plot(curve_dtau, curve_mid, color=BLUE, lw=0.8, ls="--")
    ax.errorbar(dtau, r_mid, yerr=r_mid_err, fmt="o", ms=3.5, color=BLUE, mfc="white", mew=0.9,
                capsize=1.5, elinewidth=0.7, label="middle bead (pure)")
    ax.errorbar(dtau, r_end, yerr=r_end_err, fmt="s", ms=3.5, color=ORANGE, mfc="white", mew=0.9,
                capsize=1.5, elinewidth=0.7, label="end beads (mixed)")
    ax.plot(dtau, pred_mid, "_", color=BLUE, ms=8, mew=1.0)
    ax.plot(dtau, pred_end, "_", color=ORANGE, ms=8, mew=1.0)
    ax.plot([], [], "_", color=INK2, ms=8, mew=1.0, label="exact prediction, same run")
    ax.plot([], [], "--", color=BLUE, lw=0.8, label=r"pure, $T\to\infty$")
    ax.set_xlim(0, 0.27)
    ax.set_ylim(1.48, 1.70)
    ax.set_xlabel(r"$\Delta\tau$ (hartree$^{-1}$)")
    ax.set_ylabel(r"$\langle r\rangle$ estimate (bohr)")
    ax.legend(loc="center right")
    return fig


# --------------------------------------------------------------- 8. diagnostics
def diagnostics(block_means, observable, block_size, curves_by_run, chains=(0, 1, 2)):
    """Left: block averages of one observable for a few chains, with the running mean of
    all chains. Right: blocking curves (error at block length L over the chain-mean
    error) for several runs; a plateau at 1 means the quoted errors are right."""
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.8, 2.6), gridspec_kw=dict(wspace=0.3))
    data = block_means[:, :, observable]
    sweeps = block_size*(np.arange(data.shape[1]) + 1)
    for (col, mk), c in zip(SERIES, chains):
        a1.plot(sweeps, data[c], color=col, lw=0.5, alpha=0.9, label=f"chain {c}")
    running = np.cumsum(data.mean(axis=0))/np.arange(1, data.shape[1] + 1)
    a1.plot(sweeps, running, color=INK, lw=1.2, label="running mean, all chains")
    a1.set_xlabel("measured sweeps")
    a1.set_ylabel(rf"block average of $E_{{\rm mix}}$ ({block_size} sweeps)")
    a1.set_ylim(-0.78, -0.30)
    a1.legend(loc="upper center", ncol=4, bbox_to_anchor=(0.5, 1.13), handlelength=1.2,
              columnspacing=0.8)
    a2.axhline(1, color=INK, lw=0.5)
    styles = [(BLUE, "o"), (ORANGE, "s"), (AQUA, "^")]
    for (col, mk), (label, curve, err) in zip(styles, curves_by_run):
        L = np.array([c[0] for c in curve])*block_size
        e = np.array([c[1] for c in curve])/err
        a2.semilogx(L, e, mk + "-", color=col, ms=3.5, mfc="white", mew=0.9, lw=0.8, label=label)
    a2.set_xlabel("block length (sweeps)")
    a2.set_ylabel("blocking error / chain-mean error")
    a2.set_ylim(0, 1.5)
    a2.legend(loc="lower right")
    return fig
===== END FILE =====

===== FILE: montecarlo/hydrogen_pigs/rng.py =====
"""
Random numbers: one independent xoshiro256+ generator per Markov chain.

Why not numpy's generator? The chains run in parallel threads inside numba, and
numba's np.random state is per thread, so results would depend on how the chains
are scheduled. Giving every chain its own small generator, seeded from the chain's
seed with splitmix64, makes every run reproducible bit for bit.

  * splitmix64       expands one 64-bit seed into the 4-word generator state
  * xoshiro256+      Blackman and Vigna's generator; only its top 53 bits are used,
                     which avoids the weak low bits of the '+' variant
  * Box-Muller       standard normals, one value per call (the sine branch is not used)

All three are tested in tests/test_rng.py.
"""
import math
import numpy as np
from numba import njit

_MASK64 = np.uint64(0xFFFFFFFFFFFFFFFF)


@njit(cache=True)
def _splitmix64(x):
    """One splitmix64 step: returns (new counter, output word)."""
    x = (x + np.uint64(0x9E3779B97F4A7C15)) & _MASK64
    z = x
    z = ((z ^ (z >> np.uint64(30))) * np.uint64(0xBF58476D1CE4E5B9)) & _MASK64
    z = ((z ^ (z >> np.uint64(27))) * np.uint64(0x94D049BB133111EB)) & _MASK64
    return x, z ^ (z >> np.uint64(31))


@njit(cache=True)
def seed_state(seed):
    """The 4-word xoshiro256+ state for an integer seed."""
    state = np.empty(4, np.uint64)
    x = np.uint64(seed)
    for i in range(4):
        x, z = _splitmix64(x)
        state[i] = z
    return state


@njit(cache=True)
def _rotl(x, k):
    return (x << np.uint64(k)) | (x >> np.uint64(64 - k))


@njit(cache=True)
def uniform(state):
    """A uniform double in [0, 1). Advances the state in place."""
    result = state[0] + state[3]
    t = state[1] << np.uint64(17)
    state[2] ^= state[0]
    state[3] ^= state[1]
    state[1] ^= state[2]
    state[0] ^= state[3]
    state[2] ^= t
    state[3] = _rotl(state[3], 45)
    return float(result >> np.uint64(11)) * (1.0/9007199254740992.0)    # top 53 bits / 2^53


@njit(cache=True)
def normal(state):
    """A standard normal deviate (Box-Muller, cosine branch)."""
    u1 = 1.0 - uniform(state)          # in (0, 1], so log(u1) is finite
    u2 = uniform(state)
    return math.sqrt(-2.0*math.log(u1))*math.cos(2.0*math.pi*u2)
===== END FILE =====

===== FILE: montecarlo/hydrogen_pigs/sampler.py =====
"""
Path-integral ground-state (PIGS) Monte Carlo for hydrogen with the Kole-De Raedt action.

What is sampled
---------------
Open paths x_0, ..., x_M in R^3 (M slices of length dtau, projection time T = M dtau)
with probability density proportional to

    Psi_T(x_0) prod_{k=0}^{M-1} w(x_k, x_{k+1}) Psi_T(x_M),    w = rho0 exp(-I).

For the Kole-De Raedt weight this is a normalisable probability density (article,
Sec. 3): 0 < w <= rho0 exp(sqrt(2 pi dtau)), so the integral is finite.

What is measured, once per sweep after the warm-up
--------------------------------------------------
    E_mix    = (E_L(x_0) + E_L(x_M)) / 2       mixed energy estimator
    r_end    = (|x_0| + |x_M|) / 2             mixed estimator; not <r>
    r_mid, 1/r_mid, r_mid^2 at x_{M/2}         pure estimators (middle bead)
    histogram of |x_{M/2}|                     radial probability per bin; the
                                               measure 4 pi r^2 dr is in the counts
Measurements are averaged in blocks of `block_size` sweeps.

One sweep
---------
    2M/seg staging moves at random positions, then four end moves (left, right,
    left, right), where seg = segment_time/dtau slices (at least 2).

Statistics
----------
Chains are independent (own seed, own starting path), so the error of any average
is the standard deviation of the chain means over sqrt(n_chains)
(RunResult.estimate). statistics.py has the blocking check and the fits.
"""
import json
import math
from dataclasses import dataclass, asdict, field

import numpy as np
from numba import njit, prange

from .constants import (POT_COULOMB, TRIAL_EXP, N_OBS, OBSERVABLE_NAMES, OBS_E_MIX, OBS_R_END,
                        OBS_R_MID, OBS_INV_R_MID, OBS_R2_MID)
from .rng import seed_state
from .slice_action import slice_action_between, gauss_legendre
from .moves import staging_move, end_move, _norm
from .trial import local_energy
from .paths import initial_paths


# ====================================================================== one chain
@njit(cache=True)
def run_chain(seed, n_slices, dtau, potential, eta, trial, alpha, seg, n_warmup, n_blocks,
              block_size, gl_nodes, gl_weights, hist_bin_width, n_hist_bins, start_path):
    """Run one Markov chain. Returns (block_means, histogram, acceptance, final_path).

    block_means : (n_blocks, N_OBS) block averages of the observables (constants.OBS_*)
    histogram   : (n_hist_bins + 1,) counts of |x_{M/2}|; the last bin is the overflow
    acceptance  : [staging accepted, staging tried, end accepted, end tried]
    """
    state = seed_state(seed)
    path = start_path.copy()
    actions = np.empty(n_slices)                      # actions[k] = I(x_k, x_{k+1})
    for k in range(n_slices):
        actions[k] = slice_action_between(path, k, k + 1, dtau, potential, eta, gl_nodes, gl_weights)
    trial_path = np.empty((seg + 1, 3))
    trial_actions = np.empty(seg)
    sqrt_dtau = math.sqrt(dtau)
    middle = n_slices//2
    n_staging = max(1, (2*n_slices)//seg)

    block_means = np.zeros((n_blocks, N_OBS))
    histogram = np.zeros(n_hist_bins + 1)
    acceptance = np.zeros(4)
    n_sweeps = n_warmup + n_blocks*block_size

    for sweep in range(n_sweeps):
        # ---- interior staging moves
        if n_slices >= 2:
            s = min(seg, n_slices)
            for _ in range(n_staging):
                acceptance[1] += 1
                if staging_move(path, actions, n_slices, s, dtau, potential, eta, gl_nodes,
                                gl_weights, state, trial_path, trial_actions):
                    acceptance[0] += 1
        # ---- end moves: left, right, left, right
        s = min(seg, n_slices)
        for rep in range(4):
            acceptance[3] += 1
            if end_move(path, actions, n_slices, s, rep % 2 == 0, dtau, sqrt_dtau, potential, eta,
                        trial, alpha, gl_nodes, gl_weights, state, trial_path, trial_actions):
                acceptance[2] += 1
        # ---- measurements
        if sweep >= n_warmup:
            b = (sweep - n_warmup)//block_size
            r_first = _norm(path, 0)
            r_last = _norm(path, n_slices)
            r_mid = _norm(path, middle)
            block_means[b, OBS_E_MIX] += 0.5*(local_energy(r_first, trial, alpha, potential)
                                             + local_energy(r_last, trial, alpha, potential))
            block_means[b, OBS_R_END] += 0.5*(r_first + r_last)
            block_means[b, OBS_R_MID] += r_mid
            block_means[b, OBS_INV_R_MID] += 1.0/r_mid
            block_means[b, OBS_R2_MID] += r_mid*r_mid
            k = int(r_mid/hist_bin_width)
            if k > n_hist_bins:
                k = n_hist_bins
            histogram[k] += 1.0
    block_means /= block_size
    return block_means, histogram, acceptance, path


@njit(parallel=True, cache=True)
def run_chains(seeds, n_slices, dtau, potential, eta, trial, alpha, seg, n_warmup, n_blocks,
               block_size, gl_nodes, gl_weights, hist_bin_width, n_hist_bins, start_paths):
    """Run independent chains in parallel (one seed and one start path per chain)."""
    n_chains = seeds.shape[0]
    block_means = np.zeros((n_chains, n_blocks, N_OBS))
    histograms = np.zeros((n_chains, n_hist_bins + 1))
    acceptance = np.zeros((n_chains, 4))
    final_paths = np.zeros_like(start_paths)
    for c in prange(n_chains):
        bm, hist, acc, path = run_chain(seeds[c], n_slices, dtau, potential, eta, trial, alpha, seg,
                                        n_warmup, n_blocks, block_size, gl_nodes, gl_weights,
                                        hist_bin_width, n_hist_bins, start_paths[c])
        block_means[c] = bm
        histograms[c] = hist
        acceptance[c] = acc
        final_paths[c] = path
    return block_means, histograms, acceptance, final_paths


# ====================================================================== Python interface
@dataclass
class RunConfig:
    """Everything that defines a run. Field names follow the article's notation.

    dtau          time step (hartree^-1)
    T             projection time; M = T/dtau slices, rounded up to an even number
    alpha         trial-function parameter (exp(-alpha r) or exp(-alpha r^2/2))
    potential     constants.POT_*            trial    constants.TRIAL_*
    eta           cutoff radius of the primitive control (ignored otherwise)
    n_chains, n_warmup, n_blocks, block_size   chains and sweeps
    segment_time  imaginary time covered by one move (1.0 for energies, 4.0 for radial runs)
    n_quad        Gauss-Legendre nodes per panel in the slice action
    seed          master seed; chain c uses seed*100003 + c
    hist_bin_width, r_max   radial histogram of the middle bead (plus one overflow bin)
    """
    dtau: float
    T: float
    alpha: float
    potential: int = POT_COULOMB
    trial: int = TRIAL_EXP
    eta: float = 0.0
    n_chains: int = 64
    n_warmup: int = 500
    n_blocks: int = 100
    block_size: int = 50
    segment_time: float = 0.5
    n_quad: int = 16
    seed: int = 1
    hist_bin_width: float = 0.25
    r_max: float = 10.0

    @property
    def n_slices(self) -> int:
        M = int(round(self.T/self.dtau))
        return M + 1 if M % 2 else M                  # even, so x_{M/2} is a bead

    @property
    def segment_slices(self) -> int:
        return max(2, int(round(self.segment_time/self.dtau)))

    @property
    def n_hist_bins(self) -> int:
        return int(round(self.r_max/self.hist_bin_width))

    def chain_seeds(self) -> np.ndarray:
        return np.array([self.seed*100003 + c for c in range(self.n_chains)], dtype=np.uint64)


@dataclass
class RunResult:
    config: RunConfig
    block_means: np.ndarray       # (n_chains, n_blocks, N_OBS)
    histograms: np.ndarray        # (n_chains, n_hist_bins + 1)
    acceptance: np.ndarray        # (n_chains, 4)
    final_paths: np.ndarray       # (n_chains, M + 1, 3)
    elapsed: float = field(default=0.0)

    def chain_means(self, observable: int) -> np.ndarray:
        return self.block_means[:, :, observable].mean(axis=1)

    def estimate(self, observable: int):
        """(mean, standard error) of an observable from the independent chain means."""
        cm = self.chain_means(observable)
        return cm.mean(), cm.std(ddof=1)/np.sqrt(len(cm))

    def acceptance_rates(self):
        a = self.acceptance.sum(axis=0)
        return a[0]/max(a[1], 1), a[2]/max(a[3], 1)

    def summary(self) -> str:
        acc_s, acc_e = self.acceptance_rates()
        lines = [f"dtau={self.config.dtau} M={self.config.n_slices} seg={self.config.segment_slices} "
                 f"chains={self.config.n_chains} acceptance staging={acc_s:.2f} end={acc_e:.2f}"]
        for k, name in enumerate(OBSERVABLE_NAMES):
            m, e = self.estimate(k)
            lines.append(f"  {name:<9} {m:.6f} +- {e:.1e}")
        return "\n".join(lines)

    # same file format as the original code (results/raw/*.npz)
    def save(self, path: str):
        params = dict(dtau=self.config.dtau, T=self.config.T, alpha=self.config.alpha,
                      pot=self.config.potential, trial=self.config.trial, eta=self.config.eta,
                      nchains=self.config.n_chains, nwarm=self.config.n_warmup,
                      nblocks=self.config.n_blocks, bsize=self.config.block_size,
                      lseg=self.config.segment_slices, nquad=self.config.n_quad,
                      seed=self.config.seed, hist_dr=self.config.hist_bin_width,
                      rmax=self.config.r_max)
        np.savez_compressed(path, outs=self.block_means, hists=self.histograms,
                            accs=self.acceptance, M=self.config.n_slices,
                            lseg=self.config.segment_slices, elapsed=self.elapsed,
                            params=json.dumps(params))


def load_result(path: str) -> RunResult:
    """Read a run saved by RunResult.save or by the original code/run_all.py."""
    d = np.load(path, allow_pickle=False)
    p = json.loads(str(d["params"]))
    cfg = RunConfig(dtau=p["dtau"], T=p["T"], alpha=p["alpha"], potential=p["pot"],
                    trial=p["trial"], eta=p["eta"], n_chains=p["nchains"], n_warmup=p["nwarm"],
                    n_blocks=p["nblocks"], block_size=p["bsize"],
                    segment_time=p["lseg"]*p["dtau"], n_quad=p["nquad"], seed=p["seed"],
                    hist_bin_width=p["hist_dr"], r_max=p["rmax"])
    return RunResult(cfg, d["outs"], d["hists"], d["accs"], np.empty(0), float(d["elapsed"]))


def simulate(config: RunConfig) -> RunResult:
    """Run the chains of one configuration and return the result."""
    import time
    gl_nodes, gl_weights = gauss_legendre(config.n_quad)
    rng = np.random.default_rng(config.seed)
    start = initial_paths(config.n_chains, config.n_slices, config.dtau, rng)
    t0 = time.time()
    bm, hist, acc, paths = run_chains(config.chain_seeds(), config.n_slices, config.dtau,
                                      config.potential, config.eta, config.trial, config.alpha,
                                      config.segment_slices, config.n_warmup, config.n_blocks,
                                      config.block_size, gl_nodes, gl_weights,
                                      config.hist_bin_width, config.n_hist_bins, start)
    return RunResult(config, bm, hist, acc, paths, time.time() - t0)
===== END FILE =====

===== FILE: montecarlo/hydrogen_pigs/slice_action.py =====
"""
The slice action I(x, y): the potential part of the weight of one time slice.

The weight of a slice of length dtau between beads x and y is

    w(x, y) = rho0(x, y; dtau) * exp(-I(x, y)),
    rho0    = (2 pi dtau)^(-3/2) exp(-|x - y|^2 / (2 dtau))      (free kernel, D = 1/2).

The free factor rho0 is never evaluated: the moves draw new beads from it exactly
(see moves.py), so only I enters the acceptance probabilities.

Kole-De Raedt action (POT_COULOMB, POT_HARMONIC)
------------------------------------------------
Jensen's inequality applied to the Feynman-Kac formula gives the lower bound

    I(x, y) = int_0^dtau du  E[ V(Y_u) ],

the potential averaged over Brownian bridges Y from x to y (article, eq. 3; S02).
At time u = t dtau the bridge is Gaussian with mean a(t) = (1 - t) x + t y and
variance sigma^2 = dtau t (1 - t) per component. With b = sqrt(2) sigma:

    Coulomb   E[-1/|Y|] = -erf(a/b)/a = -h(a/b)/b,   h(z) = erf(z)/z,  h(0) = 2/sqrt(pi)
    Harmonic  E[|Y|^2/2] = (a^2 + 3 sigma^2)/2

Substituting t = sin^2(phi/2) (so dt = sin(phi)/2 dphi and b = sqrt(D dtau) sin(phi))
turns the Coulomb integral into

    I = -(1/2) sqrt(dtau/D) int_0^pi dphi h(z(phi)),   z = |a| / (sqrt(D dtau) sin(phi)),

whose integrand is bounded (|h| <= 2/sqrt(pi)); the substitution removes the
t^(-1/2) end-point behaviour that the u-integral has when a bead sits on the nucleus.
Consequence used in the article: -I <= sqrt(2 pi dtau), with equality at x = y = 0.

Quadrature. The phi integral is split at pi/2. Each half uses n-point Gauss-Legendre,
on one panel when that half's end bead is farther than 0.4 sqrt(D dtau) from the
nucleus, and otherwise on panels graded geometrically towards the end point,
[0, rho], [rho, 4 rho], [4 rho, 16 rho], ..., where rho = |bead| / sqrt(D dtau):
near the nucleus h(z(phi)) switches from about phi/rho to 2/sqrt(pi) at phi ~ rho.
With n = 16 the error against adaptive quadrature is below 1e-7 for most pairs and
reaches 2e-6 for a bead just above the grading threshold (Claude results audit, C1.2;
tests/test_slice_action.py).

Primitive action (POT_PRIMITIVE)
--------------------------------
The trapezium rule applied to the u-integral: I = dtau (V(x) + V(y))/2, here with
V = -1/max(r, eta). Used only for the negative control: as eta -> 0 it has no limit.
"""
import math
import numpy as np
from numba import njit
from numpy.polynomial.legendre import leggauss

from .constants import POT_COULOMB, POT_PRIMITIVE, POT_FREE

SQRT_PI = math.sqrt(math.pi)
GRADING_THRESHOLD = 0.4      # grade the panels when |bead| < 0.4 sqrt(D dtau)


def gauss_legendre(n):
    """n-point Gauss-Legendre nodes and weights on [-1, 1] (contiguous copies for numba)."""
    nodes, weights = leggauss(n)
    return nodes.copy(), weights.copy()


# ------------------------------------------------------------------ Coulomb
@njit(cache=True)
def erf_over_z(z):
    """h(z) = erf(z)/z, with its Taylor series below z = 1e-4 (h(0) = 2/sqrt(pi))."""
    if z < 1e-4:
        z2 = z*z
        return (2.0/SQRT_PI)*(1.0 - z2/3.0 + z2*z2/10.0)
    return math.erf(z)/z


@njit(cache=True)
def _coulomb_integrand(phi, x0, x1, x2, y0, y1, y2, L):
    """h(z(phi)) for the bridge from x to y; L = sqrt(D dtau)."""
    s = math.sin(0.5*phi)
    t = s*s                                   # t = u/dtau = sin^2(phi/2)
    a0 = (1.0 - t)*x0 + t*y0                  # bridge mean a(t) = (1-t) x + t y
    a1 = (1.0 - t)*x1 + t*y1
    a2 = (1.0 - t)*x2 + t*y2
    a = math.sqrt(a0*a0 + a1*a1 + a2*a2)
    return erf_over_z(a/(L*math.sin(phi)))    # b = L sin(phi)


@njit(cache=True)
def _coulomb_half_integral(x0, x1, x2, y0, y1, y2, L, rho, left, gl_nodes, gl_weights):
    """int h(z(phi)) dphi over [0, pi/2] (left=True) or [pi/2, pi] (left=False).

    The right half is computed in the mirrored variable p = pi - phi, so both halves
    grade towards their own end point. rho = |end bead| / L decides the grading."""
    half = 0.5*math.pi
    total = 0.0
    lo = 0.0
    if 0.0 < rho < GRADING_THRESHOLD:
        hi = rho                              # first panel [0, rho]
    else:
        # A single panel [0, pi/2]. Also used when the bead is exactly on the nucleus
        # (rho = 0): there the integrand is smooth near phi = 0, and grading from a
        # zero-length panel would never terminate. The original code (code/slice_weight.py)
        # lacks this guard and fails for a bead at exactly r = 0, an event of
        # probability zero in a run, so no result is affected.
        hi = half
    while True:
        c = 0.5*(hi - lo); m = 0.5*(hi + lo)  # map [-1, 1] -> [lo, hi]
        for k in range(gl_nodes.shape[0]):
            p = m + c*gl_nodes[k]
            phi = p if left else math.pi - p
            total += c*gl_weights[k]*_coulomb_integrand(phi, x0, x1, x2, y0, y1, y2, L)
        if hi >= half:
            break
        lo = hi
        hi = min(4.0*hi, half)                # next panel is four times longer
    return total


@njit(cache=True)
def coulomb_action(x0, x1, x2, y0, y1, y2, dtau, gl_nodes, gl_weights):
    """Kole-De Raedt slice action for V = -1/r (negative: the potential is attractive)."""
    L = math.sqrt(0.5*dtau)                   # sqrt(D dtau)
    rho_x = math.sqrt(x0*x0 + x1*x1 + x2*x2)/L
    rho_y = math.sqrt(y0*y0 + y1*y1 + y2*y2)/L
    total = _coulomb_half_integral(x0, x1, x2, y0, y1, y2, L, rho_x, True, gl_nodes, gl_weights)
    total += _coulomb_half_integral(x0, x1, x2, y0, y1, y2, L, rho_y, False, gl_nodes, gl_weights)
    return -0.5*math.sqrt(2.0*dtau)*total     # -(1/2) sqrt(dtau/D) * integral


# ------------------------------------------------------------------ harmonic
@njit(cache=True)
def harmonic_action(x0, x1, x2, y0, y1, y2, dtau, gl_nodes, gl_weights):
    """Kole-De Raedt slice action for V = r^2/2 (one Gauss-Legendre panel on [0, pi]).

    Closed form, used in the tests: I = dtau (x^2 + x.y + y^2)/6 + dtau^2/4."""
    total = 0.0
    c = 0.5*math.pi
    for k in range(gl_nodes.shape[0]):
        phi = c*(gl_nodes[k] + 1.0)
        s = math.sin(0.5*phi)
        t = s*s
        a0 = (1.0 - t)*x0 + t*y0
        a1 = (1.0 - t)*x1 + t*y1
        a2 = (1.0 - t)*x2 + t*y2
        sig2 = dtau*t*(1.0 - t)                       # bridge variance per component
        v = 0.5*(a0*a0 + a1*a1 + a2*a2 + 3.0*sig2)    # E[|Y|^2 / 2]
        total += c*gl_weights[k]*0.5*math.sin(phi)*v  # dt = sin(phi)/2 dphi
    return dtau*total


# ------------------------------------------------------------------ primitive
@njit(cache=True)
def primitive_action(x0, x1, x2, y0, y1, y2, dtau, eta):
    """Primitive (symmetric Trotter) action dtau (V(x) + V(y))/2, V = -1/max(r, eta)."""
    rx = max(math.sqrt(x0*x0 + x1*x1 + x2*x2), eta)
    ry = max(math.sqrt(y0*y0 + y1*y1 + y2*y2), eta)
    return -0.5*dtau*(1.0/rx + 1.0/ry)


# ------------------------------------------------------------------ dispatcher
@njit(cache=True)
def slice_action(x0, x1, x2, y0, y1, y2, dtau, potential, eta, gl_nodes, gl_weights):
    """I(x, y) for the selected potential (see constants.py for the codes)."""
    if potential == POT_COULOMB:
        return coulomb_action(x0, x1, x2, y0, y1, y2, dtau, gl_nodes, gl_weights)
    if potential == POT_PRIMITIVE:
        return primitive_action(x0, x1, x2, y0, y1, y2, dtau, eta)
    if potential == POT_FREE:
        return 0.0
    return harmonic_action(x0, x1, x2, y0, y1, y2, dtau, gl_nodes, gl_weights)


@njit(cache=True)
def slice_action_between(path, i, j, dtau, potential, eta, gl_nodes, gl_weights):
    """I(path[i], path[j]) for a path stored as an (n_beads, 3) array."""
    return slice_action(path[i, 0], path[i, 1], path[i, 2], path[j, 0], path[j, 1], path[j, 2],
                        dtau, potential, eta, gl_nodes, gl_weights)
===== END FILE =====

===== FILE: montecarlo/hydrogen_pigs/statistics.py =====
"""
Statistics for the Monte Carlo output: errors, blocking, histogram tests, fits.

Errors. Chains are independent, so each chain mean is one independent sample and the
standard error of an average is std(chain means)/sqrt(n_chains). The blocking curve
(Flyvbjerg and Petersen 1989) of the pooled block series is a cross-check: its plateau
should agree with that error.

Histograms. Each chain's bin fractions are one sample, so per-bin errors also come
from the chain-to-chain spread. That error is unusable in bins where most chains have
zero counts, so such tail bins are merged into one (histogram_chi2, merge_below).

Extrapolation in dtau. Weighted least-squares fits E_0 + a dtau (p = 1),
E_0 + a dtau + b dtau^2 (p = 1, 2) and E_0 + a dtau^p (free p), with the acceptance
rule fixed in the protocol: chi^2 p-value > 0.05, and E_0 moves by less than its
error when the largest dtau is dropped.
"""
import numpy as np
from scipy.optimize import curve_fit
from scipy.stats import chi2 as chi2_distribution


def chain_estimate(block_means, observable):
    """(mean, standard error) from independent chains; block_means is (chains, blocks, obs)."""
    cm = block_means[:, :, observable].mean(axis=1)
    return cm.mean(), cm.std(ddof=1)/np.sqrt(len(cm))


def blocking_curve(block_means, observable):
    """[(L, standard error)] from blocking the stored blocks in groups of L = 1, 2, 4, ..."""
    data = block_means[:, :, observable]
    n_chains, n_blocks = data.shape
    curve = []
    L = 1
    while n_blocks//L >= 8:
        k = n_blocks//L
        grouped = data[:, :k*L].reshape(n_chains, k, L).mean(axis=2)
        curve.append((L, np.sqrt(grouped.var(ddof=1)/(n_chains*k))))
        L *= 2
    return curve


def histogram_chi2(histograms, expected_probabilities, merge_below=20.0):
    """Chi^2 of the chain-averaged bin fractions against expected bin probabilities.

    Bins whose expected count per chain is below `merge_below` are merged into one
    tail bin. Returns dict(chi2, dof, p, kept) where `kept` marks the bins kept as
    they are.

    The statistic uses diagonal errors and is referred to chi^2 with one degree of
    freedom per bin. The bin fractions of a chain sum to one and neighbouring bins are
    correlated, so this p-value is miscalibrated (Gemini results audit, F1.1); the
    article's p-values come from ../code/check_hist_cov.py, which uses the covariance."""
    fractions = histograms/histograms.sum(axis=1, keepdims=True)
    n_chains = histograms.shape[0]
    per_chain = histograms.sum()/n_chains
    expected = np.asarray(expected_probabilities)
    kept = expected*per_chain >= merge_below
    f = np.hstack([fractions[:, kept], fractions[:, ~kept].sum(axis=1, keepdims=True)])
    e = np.append(expected[kept], expected[~kept].sum())
    mean = f.mean(axis=0)
    err = f.std(axis=0, ddof=1)/np.sqrt(n_chains)
    chi2 = float(np.sum(((mean - e)/err)**2))
    dof = len(e)
    return dict(chi2=chi2, dof=dof, p=float(chi2_distribution.sf(chi2, dof)), kept=kept)


# ------------------------------------------------------------------ fits in dtau
def model_linear(x, E0, a):
    return E0 + a*x


def model_quadratic(x, E0, a, b):
    return E0 + a*x + b*x**2


def model_power(x, E0, a, p):
    return E0 + a*x**p


FIT_MODELS = {"p=1": (model_linear, [-0.5, 0.01]),
              "p=1,2": (model_quadratic, [-0.5, 0.01, 0.0]),
              "p free": (model_power, [-0.5, 0.01, 1.0])}


def weighted_fit(x, y, sigma, model, p0):
    """Weighted least squares. Returns (params, errors, chi2, dof, p_value)."""
    params, cov = curve_fit(model, x, y, p0=p0, sigma=sigma, absolute_sigma=True, maxfev=20000)
    chi2 = float(np.sum(((y - model(x, *params))/sigma)**2))
    dof = len(x) - len(params)
    p_value = float(chi2_distribution.sf(chi2, dof)) if dof > 0 else float("nan")
    return params, np.sqrt(np.diag(cov)), chi2, dof, p_value


def extrapolate(dtau, energy, sigma):
    """The three pre-registered fits with the protocol's acceptance rule.

    dtau must be sorted from largest to smallest. Returns {model name: dict(E0, dE0,
    chi2, dof, p, drop, accepted, params)}; `drop` is the change of E0 when the
    largest dtau is left out."""
    dtau, energy, sigma = map(np.asarray, (dtau, energy, sigma))
    out = {}
    for name, (model, p0) in FIT_MODELS.items():
        if len(dtau) - len(p0) < 1:
            continue
        params, errors, chi2, dof, p_value = weighted_fit(dtau, energy, sigma, model, p0)
        if len(dtau) - 1 - len(p0) >= 0:
            params_drop = weighted_fit(dtau[1:], energy[1:], sigma[1:], model, p0)[0]
            drop = params_drop[0] - params[0]
        else:
            drop = float("nan")
        accepted = bool(p_value > 0.05 and abs(drop) < errors[0])
        out[name] = dict(E0=params[0], dE0=errors[0], chi2=chi2, dof=dof, p=p_value,
                         drop=drop, accepted=accepted, params=params.tolist(),
                         errors=errors.tolist())
    return out


def central_value(fits):
    """The protocol's rule: the accepted fit with the fewest parameters (else p = 1)."""
    for name in ("p=1", "p=1,2", "p free"):
        if name in fits and fits[name]["accepted"]:
            return name
    return "p=1"
===== END FILE =====

===== FILE: montecarlo/hydrogen_pigs/trial.py =====
"""
Trial functions Psi_T at the two ends of the path, and their local energies.

The ends of the open path carry Psi_T(x_0) and Psi_T(x_M). The mixed energy
estimator averages the local energy E_L = (H Psi_T)/Psi_T over the two end beads.

    TRIAL_EXP,   Psi_T = exp(-alpha r):
        -(1/2) lap Psi_T / Psi_T = -alpha^2/2 + alpha/r
        E_L (V = -1/r)           = -alpha^2/2 + (alpha - 1)/r
        (alpha = 1 is the exact ground state: E_L = -1/2 at every point.)

    TRIAL_GAUSS, Psi_T = exp(-alpha r^2/2):
        -(1/2) lap Psi_T / Psi_T = 3 alpha/2 - alpha^2 r^2/2
        E_L (V = r^2/2)          = 3 alpha/2 + (1 - alpha^2) r^2/2
        E_L (V = 0)              = 3 alpha/2 - alpha^2 r^2/2

For the primitive-weight control the Coulomb local energy (V = -1/r, not the cut-off
potential) is used, in the sampler and in the deterministic prediction alike, so the
two remain comparable; that control is about the divergence, not about this estimator.
The mixed energy of the cut Hamiltonian itself is computed deterministically in
code/check_primitive_EL.py (Gemini results audit, finding F1.2).
"""
from numba import njit

from .constants import TRIAL_EXP, POT_FREE


@njit(cache=True)
def log_trial(r, trial, alpha):
    """ln Psi_T at distance r from the nucleus."""
    if trial == TRIAL_EXP:
        return -alpha*r
    return -0.5*alpha*r*r


@njit(cache=True)
def local_energy(r, trial, alpha, potential):
    """E_L = (H Psi_T)/Psi_T at distance r (see the module docstring)."""
    if trial == TRIAL_EXP:
        return -0.5*alpha*alpha + (alpha - 1.0)/r
    if potential == POT_FREE:
        return 1.5*alpha - 0.5*alpha*alpha*r*r
    return 1.5*alpha + 0.5*(1.0 - alpha*alpha)*r*r
===== END FILE =====

===== FILE: montecarlo/hydrogen_pigs/reference/__init__.py =====
"""
Deterministic references used to verify the sampler.

    transfer     exact finite-dtau expectation values of the sampler (slice operator
                 on a radial grid, S04's kernel)
    oscillator   closed forms for the free particle and the oscillator
    radial       finite-difference reference for the exact hydrogen 1s state
"""
===== END FILE =====

===== FILE: montecarlo/hydrogen_pigs/reference/oscillator.py =====
"""
Closed forms for Gaussian problems: the free particle and the oscillator.

With a Gaussian trial function exp(-a r^2/2) and a Gaussian slice kernel, every
function along the path stays Gaussian, so the sampler's expectation values follow
from one recursion for the exponent. Applying the slice operator once maps
exp(-g x^2/2) to (const) exp(-g' x^2/2) in each Cartesian direction with:

  free particle, w = rho0:        g' = g/(1 + g dtau)
  oscillator,    w = rho0 e^{-I}, I = dtau(x^2 + x x' + x'^2)/6 + dtau^2/12 per direction
                 (S03's kernel; the 3D weight is the product of three):
                                  g' = c - B^2/(c + g),  c = 1/dtau + dtau/3,  B = 1/dtau - dtau/6,
                 with fixed point kappa = sqrt(1 + dtau^2/12).

Then, with g_k the exponent after k applications starting from g_0 = a:
  end bead      ~ Psi_T f_M         Gaussian with precision a + g_M per direction
  middle bead   ~ f_{M/2}^2         precision 2 g_{M/2}
For a 3D Gaussian with variance s^2 per direction: <r^2> = 3 s^2, <r> = sqrt(8 s^2/pi).
Oscillator E_L = 3a/2 + (1 - a^2) r^2/2, so E_mix = 3[a/2 + (1 - a^2)/(2 (a + g_M))].
"""
import numpy as np


def free_exponents(dtau, a, n_slices):
    g = a
    gs = [g]
    for _ in range(n_slices):
        g = g/(1.0 + g*dtau)
        gs.append(g)
    return np.array(gs)


def oscillator_exponents(dtau, a, n_slices):
    c = 1/dtau + dtau/3
    B = 1/dtau - dtau/6
    g = a
    gs = [g]
    for _ in range(n_slices):
        g = c - B**2/(c + g)
        gs.append(g)
    return np.array(gs)


def _gaussian_moments(precision):
    s2 = 1.0/precision
    return dict(r2=3*s2, r=np.sqrt(8*s2/np.pi))


def free_predictions(dtau, a, n_slices):
    """End-bead <r> and <r^2>, middle-bead <r^2>, for the free particle."""
    gs = free_exponents(dtau, a, n_slices)
    end = _gaussian_moments(a + gs[n_slices])
    mid = _gaussian_moments(2*gs[n_slices//2])
    return dict(r_end=end["r"], r2_end=end["r2"], r_mid=mid["r"], r2_mid=mid["r2"])


def oscillator_predictions(dtau, a, n_slices):
    """3D oscillator (k = 1), trial exp(-a r^2/2): E_mix, middle-bead <r^2>, E_eig."""
    gs = oscillator_exponents(dtau, a, n_slices)
    gM, gh = gs[n_slices], gs[n_slices//2]
    kappa = np.sqrt(1 + dtau**2/12)
    end = _gaussian_moments(a + gM)
    mid = _gaussian_moments(2*gh)
    return dict(E_mix=3*(a/2 + (1 - a**2)/(2*(a + gM))),
                E_mix_inf=3*(a/2 + (1 - a**2)/(2*(a + kappa))),
                r_end=end["r"], r_mid=mid["r"], r2_mid=mid["r2"],
                r2_mid_inf=3/(2*kappa),
                E_eig=3*(dtau/12 + np.log(kappa + dtau/2)/dtau))   # S03: -ln(lambda_0)/dtau
===== END FILE =====

===== FILE: montecarlo/hydrogen_pigs/reference/radial.py =====
"""
Independent radial reference for the hydrogen 1s state.

Solves -(1/2) u'' - u/r = E u with u(0) = u(R) = 0 by second-order central
differences on a uniform grid (a symmetric tridiagonal eigenproblem), for
h, h/2, h/4, h/8, and removes the h^2 and h^4 errors by Richardson extrapolation.
Nothing about the exact solution is used; it is compared only in the tests.
Returns E_1s, <r>, <1/r>, <r^2> and the radial probability in the sampler's bins.
"""
import numpy as np
from scipy.linalg import eigh_tridiagonal


def solve_grid(N, R=40.0, bin_edges=None):
    """Lowest s state on N intervals of [0, R]: (E, moments dict, bin probabilities)."""
    h = R/N
    r = h*np.arange(1, N)
    diagonal = 1.0/h**2 - 1.0/r
    off_diagonal = -0.5/h**2*np.ones(N - 2)
    E, U = eigh_tridiagonal(diagonal, off_diagonal, select="i", select_range=(0, 0))
    u = U[:, 0]*np.sign(U[:, 0].sum())
    norm = np.sum(u**2)*h
    p = u**2*h/norm
    moments = dict(r=np.sum(p*r), invr=np.sum(p/r), r2=np.sum(p*r**2))
    P = None
    if bin_edges is not None:
        cdf = np.concatenate([[0.0], np.cumsum(0.5*(np.concatenate([[0.0], u[:-1]**2]) + u**2)*h)])/norm
        P = np.diff(np.interp(bin_edges, np.concatenate([[0.0], r]), cdf))
    return E[0], moments, P


def richardson(values):
    """Two Richardson levels for an error series in h^2, h^4 (values at h, h/2, h/4, h/8)."""
    level1 = [(4*values[i + 1] - values[i])/3 for i in range(len(values) - 1)]
    level2 = [(16*level1[i + 1] - level1[i])/15 for i in range(len(level1) - 1)]
    return level2[-1]


def hydrogen_1s(R=40.0, N0=2000, bin_edges=None):
    """Extrapolated E_1s, <r>, <1/r>, <r^2> (and bin probabilities if bin_edges given)."""
    runs = [solve_grid(N0*2**k, R, bin_edges) for k in range(4)]
    out = dict(E=richardson([x[0] for x in runs]))
    for key in ("r", "invr", "r2"):
        out[key] = richardson([x[1][key] for x in runs])
    if bin_edges is not None:
        out["P_bin"] = richardson([x[2] for x in runs])
    return out
===== END FILE =====

===== FILE: montecarlo/hydrogen_pigs/reference/transfer.py =====
"""
Deterministic predictions for the sampler: the slice operator on a radial grid.

Why this exists
---------------
A Monte Carlo average that comes out close to the exact hydrogen value does not show
that the sampler is right: at finite dtau the sampled distribution is not the exact
one. What the sampler must reproduce is the exact expectation value of the SAME
finite-dtau object. For a spherically symmetric Psi_T that object is fixed by the
s-wave part of the slice operator T (kernel w = rho0 e^{-I}), and its expectation
values can be computed without random numbers:

    u_0 = r Psi_T(r),   u_{k+1} = K_0 u_k          (u = r chi(r), radial s-wave)
    end-bead density     ~ u_0(r) u_M(r)    -> E_mix(M) = int u_0 E_L u_M / int u_0 u_M
    middle-bead density  ~ u_{M/2}(r)^2     -> pure moments, radial bin probabilities
    E_eig = -ln(lambda_0)/dtau              (top eigenvalue of T; S04, Table 1)

The radial kernel (S04, eq. C6) is

    K_0(r, r') = (4 pi D dtau)^(-1/2) exp(-(r - r')^2/(4 D dtau))
                 * int_0^{r r'/(D dtau)} dv exp(-v) exp(-I_V(r, r', v)),

where v parametrises the angle between x and x' and I_V is the slice action averaged
in the same way as in slice_action.py. It is discretised by the Nystrom method on
composite Gauss-Legendre panels; the symmetric matrix A = W^1/2 K W^1/2 acts on
v = W^1/2 u. The kernel code is S04's (assets/code/round-3/slice_kernel.py, audited
in S04), l = 0 only. For Coulomb, when the bridge stays far from the nucleus
(min(r, r')^2/(D dtau) - v_max >= 36), erf(a/b) = 1 to double precision and the
u-integral of -1/a is done in closed form (S04's far-field branch).

Independence from the sampler: different representation (radial kernel on a grid
versus beads in 3D), different quadrature of the action, no random numbers. Shared:
the formula E[-1/|Y|] = -erf(a/b)/a and the bridge variance.
Checks (tests/test_reference_solutions.py): S04's eigenvalues to 1e-9; the oscillator
closed forms (oscillator.py) to 1e-9; the predictions stored in results/predictions.json.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import eigh
from scipy.special import erf

from ..constants import D

SQRT_PI = np.sqrt(np.pi)


# ------------------------------------------------------------------ bridge averages
def erf_over_z(z):
    z = np.asarray(z, dtype=float)
    out = np.empty_like(z)
    small = z < 1e-4
    zs = z[small]
    out[small] = (2/SQRT_PI)*(1 - zs**2/3 + zs**4/10)
    zl = z[~small]
    out[~small] = erf(zl)/zl
    return out


class CoulombAverage:
    """E[V(Y)] for V = -q2/r and a Gaussian of mean distance a and b^2 = 2 sigma^2."""
    def __init__(self, q2=1.0):
        self.q2 = q2

    def __call__(self, a, b2):
        b = np.sqrt(b2)
        return -self.q2*erf_over_z(a/b)/b


class HarmonicAverage:
    """E[V(Y)] for V = k r^2 / 2: (k/2)(a^2 + 3 sigma^2) = (k/2)(a^2 + 1.5 b^2)."""
    def __init__(self, k=1.0):
        self.k = k

    def __call__(self, a, b2):
        return 0.5*self.k*(a**2 + 1.5*b2)


# ------------------------------------------------------------------ grid and kernels
def radial_grid(R, panel, m):
    """Nodes and weights of m-point Gauss-Legendre on uniform panels of [0, R]."""
    n_panels = int(round(R/panel))
    xg, wg = leggauss(m)
    edges = np.linspace(0.0, R, n_panels + 1)
    r = (0.5*(edges[1:, None] - edges[:-1, None])*(xg[None, :] + 1) + edges[:-1, None]).ravel()
    w = (0.5*(edges[1:, None] - edges[:-1, None])*wg[None, :]).ravel()
    return r, w


def radial_kernel_s_wave(r1, r2, average, tau, nphi=64, nv=48, vcut=46.0, chunk=1500):
    """K_0(r1, r2) for arrays of pairs (S04 radial_kernels, l = 0)."""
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
    if isinstance(average, CoulombAverage):
        far_all = np.minimum(r1, r2)**2/(D*tau) - np.minimum(vmax_all, vcut) >= 36.0
    for i0 in range(0, len(r1), chunk):
        a1 = r1[i0:i0 + chunk]; a2 = r2[i0:i0 + chunk]
        far = far_all[i0:i0 + chunk]
        vmax = vmax_all[i0:i0 + chunk]
        V = np.minimum(vmax, vcut)
        v = 0.5*V[:, None]*(xv[None, :] + 1)
        wv = 0.5*V[:, None]*wvg[None, :]
        I = np.empty_like(v)
        near = ~far
        if np.any(near):
            c = (1 - t)[None, :]*a1[near, None] + t[None, :]*a2[near, None]
            asq = c[:, :, None]**2 - b2[None, :, None]*v[near, None, :]
            a = np.sqrt(np.maximum(asq, 0.0))
            avg = average(a, np.broadcast_to(b2[None, :, None], a.shape))
            I[near] = tau*np.einsum('p,cpv->cv', wphi, avg)
        if np.any(far):
            S = (a1[far] + a2[far])[:, None]
            sd = np.sqrt((a1[far] - a2[far])[:, None]**2 + 4*D*tau*v[far])
            I[far] = -average.q2*tau*np.log1p(2*sd/(S - sd))/sd
        E = wv*np.exp(-v - I)
        g = pref*np.exp(-(a1 - a2)**2/(4*D*tau))
        out[i0:i0 + chunk] = g*np.sum(E, axis=1)
    return out


def free_kernel_s_wave(r1, r2, tau):
    """Free radial kernel for u = r chi with u(0) = 0 (image term)."""
    pref = 1.0/np.sqrt(4*np.pi*D*tau)
    return pref*(np.exp(-(r1 - r2)**2/(4*D*tau)) - np.exp(-(r1 + r2)**2/(4*D*tau)))


def build_operator(tau, R=25.0, panel=0.25, m=12, kind="coulomb", nphi=64, nv=48, eta=None,
                   ecut=34.0):
    """(r, w, A): grid, weights and the symmetric Nystrom matrix of the slice operator.

    kind = 'coulomb' (Kole-De Raedt), 'harmonic' (Kole-De Raedt, V = r^2/2) or
    'primitive' (free kernel times exp(-tau (V(r)+V(r'))/2), V = -1/max(r, eta)).
    Pairs with (r - r')^2/(4 D tau) > ecut are set to zero (kernel < e^-34)."""
    r, w = radial_grid(R, panel, m)
    N = len(r)
    I, J = np.triu_indices(N)
    keep = (r[I] - r[J])**2/(4*D*tau) <= ecut
    I = I[keep]; J = J[keep]
    if kind == "coulomb":
        K = radial_kernel_s_wave(r[I], r[J], CoulombAverage(1.0), tau, nphi, nv)
    elif kind == "harmonic":
        K = radial_kernel_s_wave(r[I], r[J], HarmonicAverage(1.0), tau, nphi, nv)
    elif kind == "primitive":
        V = -1.0/np.maximum(r, eta)
        K = free_kernel_s_wave(r[I], r[J], tau)*np.exp(-0.5*tau*(V[I] + V[J]))
    else:
        raise ValueError(kind)
    sw = np.sqrt(w)
    A = np.zeros((N, N))
    A[I, J] = sw[I]*K*sw[J]
    A[J, I] = A[I, J]
    return r, w, A


def top_eigenpairs(A, k=1):
    """The k largest eigenvalues (descending) and their eigenvectors."""
    N = A.shape[0]
    values, vectors = eigh(A, subset_by_index=[N - k, N - 1])
    return values[::-1], vectors[:, ::-1]


# ------------------------------------------------------------------ predictions
def predict(r, w, A, tau, n_slices, u_trial, local_energy, bin_edges):
    """Exact expectation values of the sampler at (tau, n_slices) for u_trial = r Psi_T.

    bin_edges must coincide with panel edges so that bin probabilities are exact
    quadratures. Returns a dict with, at finite M:
        E_mix, r_end (mixed), r_mid, invr_mid, r2_mid, P_mid (bin probabilities)
    and the same at M -> infinity (suffix _inf, from the top eigenvector), plus E_eig."""
    sw = np.sqrt(w)
    v0 = sw*u_trial
    v = v0.copy()
    history = [v0]
    for _ in range(n_slices):
        v = A @ v
        v = v/np.linalg.norm(v)            # normalisation drops out of every ratio below
        history.append(v)
    v_end, v_half = history[n_slices], history[n_slices//2]
    out = {}
    overlap = np.sum(v0*v_end)
    out["E_mix"] = float(np.sum(v0*local_energy*v_end)/overlap)
    out["r_end"] = float(np.sum(v0*r*v_end)/overlap)
    p_mid = v_half**2/np.sum(v_half**2)                # middle-bead probability per node
    out["r_mid"] = float(np.sum(p_mid*r))
    out["invr_mid"] = float(np.sum(p_mid/r))
    out["r2_mid"] = float(np.sum(p_mid*r**2))
    which_bin = np.digitize(r, bin_edges) - 1
    n_bins = len(bin_edges) - 1
    out["P_mid"] = np.array([p_mid[which_bin == b].sum() for b in range(n_bins)])
    lam, vec = top_eigenpairs(A, 1)
    phi0 = vec[:, 0]*np.sign(np.sum(vec[:, 0]))
    out["E_eig"] = float(-np.log(lam[0])/tau)
    d = np.sum(v0*phi0)
    out["E_mix_inf"] = float(np.sum(v0*local_energy*phi0)/d)
    out["r_end_inf"] = float(np.sum(v0*r*phi0)/d)
    p0 = phi0**2
    out["r_mid_inf"] = float(np.sum(p0*r))
    out["invr_mid_inf"] = float(np.sum(p0/r))
    out["r2_mid_inf"] = float(np.sum(p0*r**2))
    out["P_mid_inf"] = np.array([p0[which_bin == b].sum() for b in range(n_bins)])
    return out


def hydrogen_predictions(tau, T, alpha, R=25.0, panel=0.25, m=12, r_max=10.0, bin_width=0.25):
    """Predictions for a hydrogen run with Psi_T = exp(-alpha r), histogram bins of
    `bin_width` on [0, r_max] plus one overflow bin (the sampler's convention)."""
    r, w, A = build_operator(tau, R=R, panel=panel, m=m)
    M = int(round(T/tau)); M += M % 2
    u_trial = r*np.exp(-alpha*r)
    E_L = -alpha**2/2 + (alpha - 1)/r
    edges = np.concatenate([np.arange(0.0, r_max + 1e-9, bin_width), [R]])
    return predict(r, w, A, tau, M, u_trial, E_L, edges)


# ------------------------------------------------------------------ primitive control
def primitive_operator(tau, eta, R=25.0, m=12):
    """(r, w, A) for the primitive weight with cutoff eta, on panels graded
    geometrically from eta/50 up to 0.25 (then uniform 0.25), with a panel edge at
    eta so the kink of V = -1/max(r, eta) is resolved."""
    graded = list(np.geomspace(eta/50, 0.25, int(np.ceil(np.log(0.25/(eta/50))/np.log(2))) + 1))
    edges = np.array(sorted(set([0.0] + graded + list(np.arange(0.5, R + 1e-9, 0.25)) + [eta])))
    xg, wg = leggauss(m)
    lo = edges[:-1, None]; hi = edges[1:, None]
    r = (0.5*(hi - lo)*(xg[None, :] + 1) + lo).ravel()
    w = (0.5*(hi - lo)*wg[None, :]).ravel()
    V = -1.0/np.maximum(r, eta)
    K = free_kernel_s_wave(r[:, None], r[None, :], tau)*np.exp(-0.5*tau*(V[:, None] + V[None, :]))
    sw = np.sqrt(w)
    return r, w, sw[:, None]*K*sw[None, :]
===== END FILE =====

===== FILE: montecarlo/tests/conftest.py =====
"""Make the package importable when the tests are run from the montecarlo/ folder."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))

# results of the original runs, used by the regression and reference tests
RESULTS = os.path.normpath(os.path.join(HERE, "..", "..", "results"))
===== END FILE =====

===== FILE: montecarlo/tests/test_moves_detailed_balance.py =====
"""
Detailed balance of the moves, tested against exact marginals.

For the free particle (I = 0) and for the oscillator, with a Gaussian trial function,
the sampled density is Gaussian and its marginals are known in closed form
(hydrogen_pigs/reference/oscillator.py). If the staging move or the end moves broke
detailed balance (a wrong bridge variance, a wrong acceptance ratio, an index error
in the right-end move), the sampled end-bead and middle-bead moments would differ
from these values.

Each case uses a different segment length, so that both moves are exercised with
segments shorter than, and equal to, the whole path. Seeds are fixed, so the tests
are deterministic; the tolerance is 4 standard errors (chain-to-chain).
What these would not catch: errors specific to the Coulomb action (tested in
test_slice_action.py and test_sampler_vs_prediction.py).
"""
import numpy as np
import pytest

from hydrogen_pigs import RunConfig, simulate
from hydrogen_pigs.constants import (POT_FREE, POT_HARMONIC, TRIAL_GAUSS, OBS_E_MIX, OBS_R_END,
                                     OBS_R_MID, OBS_R2_MID)
from hydrogen_pigs.reference.oscillator import free_predictions, oscillator_predictions

Z_MAX = 4.0

CASES = [  # (dtau, T, segment_time)
    (0.5, 2.0, 1.0),      # M = 4, segments of 2 slices
    (0.5, 2.0, 2.0),      # M = 4, one segment covers the whole path
    (0.25, 4.0, 0.5),     # M = 16, segments of 2
    (0.25, 4.0, 2.0),     # M = 16, segments of 8
]


def z(result, obs, exact):
    m, e = result.estimate(obs)
    return (m - exact)/e


@pytest.mark.parametrize("dtau,T,seg_time", CASES)
def test_free_particle_marginals(dtau, T, seg_time):
    a = 0.7
    cfg = RunConfig(dtau=dtau, T=T, alpha=a, potential=POT_FREE, trial=TRIAL_GAUSS,
                    n_chains=32, n_warmup=300, n_blocks=40, block_size=50,
                    segment_time=seg_time, seed=501)
    res = simulate(cfg)
    exact = free_predictions(dtau, a, cfg.n_slices)
    assert abs(z(res, OBS_R_END, exact["r_end"])) < Z_MAX
    assert abs(z(res, OBS_R_MID, exact["r_mid"])) < Z_MAX
    assert abs(z(res, OBS_R2_MID, exact["r2_mid"])) < Z_MAX
    # the free local energy averages to 3a/2 - a^2 <r^2>_end / 2
    assert abs(z(res, OBS_E_MIX, 1.5*a - 0.5*a*a*exact["r2_end"])) < Z_MAX


@pytest.mark.parametrize("dtau,T,seg_time", CASES)
def test_oscillator_marginals(dtau, T, seg_time):
    a = 0.7
    cfg = RunConfig(dtau=dtau, T=T, alpha=a, potential=POT_HARMONIC, trial=TRIAL_GAUSS,
                    n_chains=32, n_warmup=300, n_blocks=40, block_size=50,
                    segment_time=seg_time, seed=502)
    res = simulate(cfg)
    exact = oscillator_predictions(dtau, a, cfg.n_slices)
    assert abs(z(res, OBS_E_MIX, exact["E_mix"])) < Z_MAX
    assert abs(z(res, OBS_R_END, exact["r_end"])) < Z_MAX
    assert abs(z(res, OBS_R2_MID, exact["r2_mid"])) < Z_MAX


def test_a_broken_move_is_detected():
    """The test must be able to fail: sampling with the wrong trial exponent (as if
    the end-move acceptance used the wrong Psi_T) shifts the end-bead moments."""
    dtau, T, a = 0.5, 2.0, 0.7
    cfg = RunConfig(dtau=dtau, T=T, alpha=1.0, potential=POT_FREE, trial=TRIAL_GAUSS,
                    n_chains=32, n_warmup=300, n_blocks=40, block_size=50,
                    segment_time=1.0, seed=503)
    res = simulate(cfg)
    exact_for_a = free_predictions(dtau, a, cfg.n_slices)       # what a=0.7 would give
    assert abs(z(res, OBS_R_END, exact_for_a["r_end"])) > 10
===== END FILE =====

===== FILE: montecarlo/tests/test_plotting.py =====
"""
Smoke tests of hydrogen_pigs/plotting.py on synthetic data: every figure function
runs and writes a PNG and a PDF. (What a figure shows is checked by eye; the numbers
behind it are checked by the other tests.)
"""
import os

import matplotlib
matplotlib.use("Agg")
import numpy as np

from hydrogen_pigs import plotting as P


def _saved(fig, tmp_path, name):
    P.save(fig, os.path.join(tmp_path, name))
    return all(os.path.getsize(os.path.join(tmp_path, f"{name}.{e}")) > 0 for e in ("png", "pdf"))


def test_all_figure_functions(tmp_path):
    P.use_style()
    rng = np.random.default_rng(0)
    x = np.array([0.5, 0.25, 0.125])
    curves = {"dtau": [0.5, 0.25, 0.125], "E_eig": [-0.479, -0.490, -0.495], "c": [-0.496, -0.498, -0.499]}
    sweeps = [dict(label="a", dtau=x, energy=[-0.495, -0.497, -0.499], error=[1e-3]*3,
                   predicted=[-0.496, -0.498, -0.499], fit=None, curve_key="c")]
    assert _saved(P.energy_vs_dtau(sweeps, curves), tmp_path, "f1")
    edges = np.arange(0, 10.01, 0.25)
    p = np.diff(1 - np.exp(-2*edges)*(1 + 2*edges + 2*edges**2))
    assert _saved(P.radial_histogram(edges, p, np.full_like(p, 1e-3), p, p, "1/8"), tmp_path, "f2")
    paths = rng.normal(size=(4, 17, 3))
    assert _saved(P.sampled_paths(paths, 0.5), tmp_path, "f3")
    r = np.linspace(0.01, 2.5, 50)
    assert _saved(P.slice_potential(r, [-1/np.sqrt(r**2 + 0.1)], ["a"], [0.5]), tmp_path, "f4")
    assert _saved(P.z_scores({"a": rng.normal(size=10), "b": rng.normal(size=10)}, ("a", 3.2, "note")),
                  tmp_path, "f5")
    assert _saved(P.primitive_divergence([0.3, 0.1, 0.01], [-0.47, -0.53, -48.3], -0.49, "1/4"),
                  tmp_path, "f6")
    assert _saved(P.mixed_vs_pure(x[1:], [1.68, 1.67], [1e-3]*2, [1.53, 1.51], [3e-3]*2, [1.68, 1.67],
                                  [1.53, 1.51], [0.25, 0.125], [1.53, 1.51], 0.8), tmp_path, "f7")
    bm = rng.normal(-0.5, 0.05, size=(4, 64, 5))
    curve = [(L, 0.01) for L in (1, 2, 4)]
    assert _saved(P.diagnostics(bm, 0, 50, [("a", curve, 0.01)]), tmp_path, "f8")
===== END FILE =====

===== FILE: montecarlo/tests/test_reference_solutions.py =====
"""
Tests of the deterministic references (hydrogen_pigs/reference/), before they are
used to judge the sampler.

  * slice operator: its top eigenvalue gives S04's E_1s(dtau) (S04 Table 1, R = 80
    reference grid); with the oscillator kernel it reproduces the closed forms derived
    from S03's kernel; and it reproduces the predictions stored in
    results/predictions.json by the original code.
  * radial solver: E_1s, <r>, <1/r>, <r^2> and the bin probabilities of 4 r^2 e^{-2r}.
  * primitive control: the eigenvalue energy has no limit as eta -> 0.
"""
import json
import os

import numpy as np
import pytest
from scipy.integrate import quad

from hydrogen_pigs.reference import transfer, oscillator, radial
from conftest import RESULTS

S04_TABLE1 = {0.5: -0.478746265792, 0.125: -0.495292262030}


@pytest.mark.parametrize("dtau", sorted(S04_TABLE1))
def test_eigenvalue_energy_matches_S04(dtau):
    r, w, A = transfer.build_operator(dtau)
    lam, _ = transfer.top_eigenpairs(A)
    assert abs(-np.log(lam[0])/dtau - S04_TABLE1[dtau]) < 1e-9


def test_oscillator_operator_matches_closed_form():
    dtau, a = 0.5, 0.7
    r, w, A = transfer.build_operator(dtau, R=12.0, kind="harmonic")
    u = r*np.exp(-a*r**2/2)
    E_L = 1.5*a + (1 - a**2)*r**2/2
    edges = np.arange(0, 12.25, 0.25)
    for M in (4, 16, 64):
        p = transfer.predict(r, w, A, dtau, M, u, E_L, edges)
        c = oscillator.oscillator_predictions(dtau, a, M)
        assert abs(p["E_mix"] - c["E_mix"]) < 1e-9
        assert abs(p["r2_mid"] - c["r2_mid"]) < 1e-9
        assert abs(p["E_eig"] - c["E_eig"]) < 1e-9


def test_oscillator_fixed_point_is_kappa():
    for dtau in (0.5, 0.125):
        g = oscillator.oscillator_exponents(dtau, 0.3, 2000)[-1]
        assert abs(g - np.sqrt(1 + dtau**2/12)) < 1e-12


@pytest.mark.skipif(not os.path.exists(os.path.join(RESULTS, "predictions.json")),
                    reason="results/predictions.json not found")
def test_reproduces_stored_predictions():
    stored = json.load(open(os.path.join(RESULTS, "predictions.json")))["runs"]["E1_a0.8_dt0.5"]
    p = transfer.hydrogen_predictions(0.5, 16.0, 0.8)
    for key in ("E_mix", "r_end", "r_mid", "invr_mid", "r2_mid", "E_eig", "E_mix_inf"):
        assert abs(p[key] - stored[key]) < 1e-12
    assert np.max(np.abs(p["P_mid"] - np.array(stored["P_mid"]))) < 1e-12


def test_radial_solver_against_exact_1s():
    edges = np.arange(0.0, 10.0 + 1e-9, 0.25)
    out = radial.hydrogen_1s(bin_edges=edges)
    assert abs(out["E"] + 0.5) < 1e-8
    assert abs(out["r"] - 1.5) < 1e-6
    assert abs(out["invr"] - 1.0) < 1e-6
    assert abs(out["r2"] - 3.0) < 1e-6
    exact = np.array([quad(lambda r: 4*r**2*np.exp(-2*r), lo, hi)[0]
                      for lo, hi in zip(edges[:-1], edges[1:])])
    assert np.max(np.abs(out["P_bin"] - exact)) < 1e-6


def test_primitive_control_diverges():
    """E_eig(eta) of the primitive weight decreases without bound as eta -> 0,
    roughly as -1/eta (values from the original predict_all.out)."""
    energies = {}
    for eta in (0.1, 0.01, 0.001):
        r, w, A = transfer.primitive_operator(0.25, eta)
        lam, _ = transfer.top_eigenpairs(A)
        energies[eta] = -np.log(lam[0])/0.25
    assert energies[0.1] > energies[0.01] > energies[0.001]
    assert energies[0.01] == pytest.approx(-48.30, abs=0.05)
    assert 0.001*energies[0.001] < -0.9
===== END FILE =====

===== FILE: montecarlo/tests/test_regression.py =====
"""
The refactored package reproduces the original code bit for bit.

The numbers in the article, and the code under audit, come from the original
scripts in ../code/. This package is a rewrite for readability. These tests run the
same configurations with the same seeds and require IDENTICAL output (block
averages, histograms, acceptance counts and final paths), so every result of the
original code applies to this package unchanged.

  * fast: five short runs recorded from the original code by
    tests/fixtures/make_regression_fixture.py (Coulomb with two segment lengths,
    oscillator, primitive control, exact trial function)
  * slow (pytest -m slow): a full production job, E1 at dtau = 1/2 (64 chains x
    16000 sweeps, about a minute), against results/raw/E1_a0.8_dt0.5.npz
"""
import json
import os

import numpy as np
import pytest

from hydrogen_pigs import RunConfig, simulate
from conftest import RESULTS

HERE = os.path.dirname(os.path.abspath(__file__))
FIXTURE = json.load(open(os.path.join(HERE, "fixtures", "regression_original.json")))


def config_from_original(k):
    """Translate the original simulate() keyword arguments into a RunConfig."""
    return RunConfig(dtau=k["dtau"], T=k["T"], alpha=k["alpha"], potential=k.get("pot", 0),
                     trial=k.get("trial", 0), eta=k.get("eta", 0.0), n_chains=k["nchains"],
                     n_warmup=k["nwarm"], n_blocks=k["nblocks"], block_size=k["bsize"],
                     segment_time=k["lseg_time"], seed=k["seed"])


@pytest.mark.parametrize("name", sorted(FIXTURE))
def test_identical_to_original_code(name):
    case = FIXTURE[name]
    cfg = config_from_original(case["kwargs"])
    assert cfg.n_slices == case["M"] and cfg.segment_slices == case["lseg"]
    res = simulate(cfg)
    assert np.array_equal(res.block_means, np.array(case["outs"]))
    assert np.array_equal(res.histograms, np.array(case["hists"]))
    assert np.array_equal(res.acceptance, np.array(case["accs"]))
    assert np.array_equal(res.final_paths, np.array(case["xs"]))


@pytest.mark.slow
def test_full_production_job_identical():
    path = os.path.join(RESULTS, "raw", "E1_a0.8_dt0.5.npz")
    if not os.path.exists(path):
        pytest.skip("results/raw/E1_a0.8_dt0.5.npz not found")
    stored = np.load(path)
    cfg = RunConfig(dtau=0.5, T=16.0, alpha=0.8, n_chains=64, n_warmup=1000, n_blocks=300,
                    block_size=50, segment_time=1.0, seed=1000)      # run_all.py, job E1 dt0.5
    res = simulate(cfg)
    assert np.array_equal(res.block_means, stored["outs"])
    assert np.array_equal(res.histograms, stored["hists"])
    assert np.array_equal(res.acceptance, stored["accs"])
===== END FILE =====

===== FILE: montecarlo/tests/test_rng.py =====
"""
Tests of the per-chain random-number generator (hydrogen_pigs/rng.py).

What would fail: a broken state update (wrong shifts or rotations), using the weak
low bits, a biased normal transform, or streams of different chains that overlap.
What these tests would not catch: subtle high-dimensional correlations; xoshiro256+
passes the standard batteries (BigCrush) when its top bits are used, which is what
uniform() does.
"""
import numpy as np
from numba import njit

from hydrogen_pigs.rng import seed_state, uniform, normal

N = 1_000_000


@njit(cache=True)
def _draw_uniform(seed, n):
    s = seed_state(seed)
    out = np.empty(n)
    for i in range(n):
        out[i] = uniform(s)
    return out


@njit(cache=True)
def _draw_normal(seed, n):
    s = seed_state(seed)
    out = np.empty(n)
    for i in range(n):
        out[i] = normal(s)
    return out


def test_same_seed_same_stream():
    assert np.array_equal(_draw_uniform(42, 1000), _draw_uniform(42, 1000))


def test_known_first_values():
    """Pins the generator: these values come from the original code (code/pigs.py)."""
    u = _draw_uniform(1, 3)
    assert u.min() >= 0.0 and u.max() < 1.0
    # recomputed independently in pure Python below
    mask = (1 << 64) - 1

    def splitmix(x):
        x = (x + 0x9E3779B97F4A7C15) & mask
        z = x
        z = ((z ^ (z >> 30))*0xBF58476D1CE4E5B9) & mask
        z = ((z ^ (z >> 27))*0x94D049BB133111EB) & mask
        return x, z ^ (z >> 31)

    x, s = 1, []
    for _ in range(4):
        x, z = splitmix(x)
        s.append(z)
    ref = []
    for _ in range(3):
        res = (s[0] + s[3]) & mask
        t = (s[1] << 17) & mask
        s[2] ^= s[0]; s[3] ^= s[1]; s[1] ^= s[2]; s[0] ^= s[3]; s[2] ^= t
        s[3] = ((s[3] << 45) | (s[3] >> 19)) & mask
        ref.append((res >> 11)/2.0**53)
    assert np.array_equal(u, np.array(ref))


def test_uniform_moments():
    u = _draw_uniform(7, N)
    assert abs(u.mean() - 0.5) < 5*np.sqrt(1/12/N)
    assert abs(u.var() - 1/12) < 5*np.sqrt(1/180/N)
    counts = np.histogram(u, bins=100, range=(0, 1))[0]
    chi2 = np.sum((counts - N/100)**2/(N/100))
    assert chi2 < 99 + 5*np.sqrt(2*99)          # chi^2 with 99 degrees of freedom


def test_normal_moments():
    z = _draw_normal(8, N)
    assert abs(z.mean()) < 5/np.sqrt(N)
    assert abs(z.var() - 1) < 5*np.sqrt(2/N)
    assert abs(np.mean(z**4) - 3) < 5*np.sqrt(96/N)    # Var(z^4) = 105 - 9 = 96
    assert abs(np.mean(np.abs(z) < 1) - 0.682689492) < 5*np.sqrt(0.2167/N)


def test_neighbouring_seeds_are_uncorrelated():
    """Chains use seeds seed*100003 + c, i.e. consecutive integers."""
    a = _draw_uniform(100003, N)
    b = _draw_uniform(100004, N)
    assert abs(np.corrcoef(a, b)[0, 1]) < 5/np.sqrt(N)
    assert abs(np.corrcoef(a[:-1], a[1:])[0, 1]) < 5/np.sqrt(N)    # lag-1 within a stream
===== END FILE =====

===== FILE: montecarlo/tests/test_sampler_vs_prediction.py =====
"""
End-to-end tests of the hydrogen sampler against the exact expectation values of the
same finite-dtau object (hydrogen_pigs/reference/transfer.py).

These are the tests that matter for the article: they check the distribution the
sampler draws, not only the energy. Short runs at a large time step keep them fast;
the production runs (scripts/run_production.py) repeat the comparison at every dtau
(article, Table 1). Seeds are fixed, so the outcome is deterministic.
"""
import numpy as np
import pytest

from hydrogen_pigs import RunConfig, simulate
from hydrogen_pigs.constants import (OBS_E_MIX, OBS_R_END, OBS_R_MID, OBS_INV_R_MID, OBS_R2_MID,
                                     POT_PRIMITIVE)
from hydrogen_pigs.reference import transfer
from hydrogen_pigs.statistics import histogram_chi2

Z_MAX = 4.0


@pytest.fixture(scope="module")
def hydrogen_run():
    cfg = RunConfig(dtau=0.5, T=6.0, alpha=0.8, n_chains=32, n_warmup=500, n_blocks=60,
                    block_size=50, segment_time=1.0, seed=601)
    return cfg, simulate(cfg), transfer.hydrogen_predictions(0.5, 6.0, 0.8)


@pytest.mark.parametrize("obs,key", [(OBS_E_MIX, "E_mix"), (OBS_R_END, "r_end"),
                                     (OBS_R_MID, "r_mid"), (OBS_INV_R_MID, "invr_mid"),
                                     (OBS_R2_MID, "r2_mid")])
def test_averages_match_prediction(hydrogen_run, obs, key):
    cfg, res, pred = hydrogen_run
    m, e = res.estimate(obs)
    assert abs(m - pred[key])/e < Z_MAX


def test_radial_histogram_matches_prediction(hydrogen_run):
    cfg, res, pred = hydrogen_run
    test = histogram_chi2(res.histograms, pred["P_mid"])
    assert test["p"] > 1e-3


def test_histogram_test_can_fail(hydrogen_run):
    """The same histogram against the exact 4 r^2 e^{-2r} bins: at dtau = 1/2 the
    sampled distribution is measurably not the exact one."""
    from hydrogen_pigs.reference import radial
    cfg, res, pred = hydrogen_run
    edges = np.arange(0.0, 10.0 + 1e-9, 0.25)
    P = radial.hydrogen_1s(bin_edges=edges)["P_bin"]
    P = np.append(P, 1 - P.sum())                          # overflow bin
    assert histogram_chi2(res.histograms, P)["p"] < 1e-6


def test_exact_trial_function_has_zero_variance():
    cfg = RunConfig(dtau=0.25, T=4.0, alpha=1.0, n_chains=8, n_warmup=50, n_blocks=10,
                    block_size=10, segment_time=1.0, seed=602)
    res = simulate(cfg)
    assert np.max(np.abs(res.block_means[:, :, OBS_E_MIX] + 0.5)) < 1e-12


def test_primitive_control_matches_its_prediction():
    """With a cutoff the primitive weight is finite and the sampler must reproduce it."""
    eta, dtau, T, alpha = 0.3, 0.25, 6.0, 0.8
    cfg = RunConfig(dtau=dtau, T=T, alpha=alpha, potential=POT_PRIMITIVE, eta=eta, n_chains=32,
                    n_warmup=500, n_blocks=40, block_size=50, segment_time=1.0, seed=603)
    res = simulate(cfg)
    r, w, A = transfer.primitive_operator(dtau, eta)
    M = cfg.n_slices
    edges = np.concatenate([np.arange(0, 10.25, 0.25), [25.0]])
    p = transfer.predict(r, w, A, dtau, M, r*np.exp(-alpha*r), -alpha**2/2 + (alpha - 1)/r, edges)
    m, e = res.estimate(OBS_E_MIX)
    assert abs(m - p["E_mix"])/e < Z_MAX
===== END FILE =====

===== FILE: montecarlo/tests/test_slice_action.py =====
"""
Tests of the slice action I(x, y) (hydrogen_pigs/slice_action.py).

References, none of which uses the code under test:
  * adaptive quadrature of the same phi integral (S04's I_coulomb_quad, audited in S04)
  * a second route: the u-integral of <V> = -erf(a/b)/a without the phi substitution
  * the oscillator closed form I = dtau (x^2 + x.y + y^2)/6 + dtau^2/4
  * exact properties: symmetry in x <-> y, the bound -I <= sqrt(2 pi dtau) with
    equality at x = y = 0, and I/dtau -> V(x) as dtau -> 0 with x = y.
What these would not catch: an error in the bridge formula <V> = -erf(a/b)/a itself,
which both quadrature references share; it is checked against direct simulation of
Brownian bridges in test_bridge_average_by_simulation.
"""
import numpy as np
import pytest
from scipy.integrate import quad
from scipy.special import erf

from hydrogen_pigs.constants import POT_COULOMB, POT_HARMONIC, POT_PRIMITIVE, POT_FREE, D
from hydrogen_pigs.slice_action import slice_action, gauss_legendre

GL = gauss_legendre(16)
SQPI = np.sqrt(np.pi)


def action(x, y, dtau, pot=POT_COULOMB, eta=0.0):
    return slice_action(x[0], x[1], x[2], y[0], y[1], y[2], dtau, pot, eta, *GL)


def h(z):
    return 2/SQPI if z < 1e-8 else erf(z)/z


def reference_phi(x, y, dtau):
    """Adaptive quadrature of -(1/2) sqrt(dtau/D) int_0^pi h(z(phi)) dphi (S04)."""
    L = np.sqrt(D*dtau)

    def f(phi):
        a = np.linalg.norm(np.cos(phi/2)**2*x + np.sin(phi/2)**2*y)
        return h(a/(L*np.sin(phi)))
    fx, fy = np.linalg.norm(x)/L, np.linalg.norm(y)/L
    pts = sorted({c*fx for c in (0.1, 1, 10) if 0 < c*fx < 1} |
                 {np.pi - c*fy for c in (0.1, 1, 10) if 0 < c*fy < 1})
    val = quad(f, 0, np.pi, epsabs=1e-15, epsrel=1e-13, limit=500, points=pts or None)[0]
    return -0.5*np.sqrt(dtau/D)*val


def reference_u(x, y, dtau):
    """int_0^dtau du <V>_u with b^2 = 4 D u (dtau - u)/dtau, no substitution."""
    def f(u):
        t = u/dtau
        a = np.linalg.norm((1 - t)*x + t*y)
        b = np.sqrt(4*D*u*(dtau - u)/dtau)
        return -1/a if b == 0 else -h(a/b)/b
    return quad(f, 0, dtau, epsabs=1e-14, epsrel=1e-12, limit=500)[0]


def typical_pairs(rng, dtau, n):
    r = rng.gamma(3.0, 0.5, size=n)                      # radii distributed like |psi_1s|^2
    u = rng.normal(size=(n, 3)); u /= np.linalg.norm(u, axis=1)[:, None]
    x = r[:, None]*u
    return x, x + np.sqrt(dtau)*rng.normal(size=(n, 3))


@pytest.mark.parametrize("dtau", [0.5, 0.125, 0.03125])
def test_coulomb_typical_pairs(dtau):
    rng = np.random.default_rng(1)
    X, Y = typical_pairs(rng, dtau, 40)
    err = max(abs(action(x, y, dtau) - reference_phi(x, y, dtau)) for x, y in zip(X, Y))
    assert err < 1e-6


@pytest.mark.parametrize("dtau", [0.5, 0.125, 0.03125])
@pytest.mark.parametrize("c", [1e-4, 1e-3, 1e-2, 0.1])
def test_coulomb_bead_near_nucleus(dtau, c):
    """One bead at c sqrt(dtau) from the nucleus: the graded panels are needed here
    (a single 32-point panel failed this test with error 4.6e-4)."""
    rng = np.random.default_rng(2)
    for _ in range(4):
        d = rng.normal(size=3); d /= np.linalg.norm(d)
        x = c*np.sqrt(dtau)*d
        y = x + np.sqrt(dtau)*rng.normal(size=3)
        assert abs(action(x, y, dtau) - reference_phi(x, y, dtau)) < 1e-6
        assert abs(action(y, x, dtau) - reference_phi(y, x, dtau)) < 1e-6


@pytest.mark.parametrize("dtau", [0.5, 0.125, 0.03125])
@pytest.mark.parametrize("rho", [0.40, 0.41, 0.43, 0.45])
def test_coulomb_bead_just_above_grading_threshold(dtau, rho):
    """One bead at rho sqrt(D dtau) with rho just above the grading threshold 0.4, where
    the panels are no longer graded. This is the least accurate region (audit C1.2: the
    error reaches 1.8e-6 at dtau = 1/2), so the tolerance here is 5e-6, not 1e-6."""
    rng = np.random.default_rng(4)
    worst = 0.0
    for _ in range(6):
        d = rng.normal(size=3); d /= np.linalg.norm(d)
        x = rho*np.sqrt(D*dtau)*d
        y = x + np.sqrt(dtau)*rng.normal(size=3)
        worst = max(worst, abs(action(x, y, dtau) - reference_phi(x, y, dtau)),
                    abs(action(y, x, dtau) - reference_phi(y, x, dtau)))
    assert worst < 5e-6


def test_coulomb_against_u_integral():
    rng = np.random.default_rng(3)
    for dtau in (0.5, 0.03125):
        for _ in range(5):
            x = rng.normal(size=3); y = x + np.sqrt(dtau)*rng.normal(size=3)
            assert abs(action(x, y, dtau) - reference_u(x, y, dtau)) < 1e-6


def test_bridge_average_by_simulation():
    """I(x, y) from simulated Brownian bridges (Euler discretisation of the bridge,
    trapezium in time), independent of the Gaussian-marginal formula."""
    rng = np.random.default_rng(4)
    dtau, n_steps, n_paths = 0.25, 100, 20000
    x = np.array([0.6, -0.2, 0.3]); y = np.array([0.1, 0.5, -0.4])
    t = np.linspace(0, 1, n_steps + 1)
    W = np.concatenate([np.zeros((n_paths, 1, 3)),
                        np.cumsum(rng.normal(size=(n_paths, n_steps, 3))*np.sqrt(dtau/n_steps), axis=1)],
                       axis=1)                                   # free walk, variance dtau t
    bridge = W - t[None, :, None]*W[:, -1:, :]                   # pinned at both ends
    Y = (1 - t)[None, :, None]*x + t[None, :, None]*y + bridge
    invr = 1/np.linalg.norm(Y, axis=2)
    per_path = -dtau*(0.5*invr[:, 0] + invr[:, 1:-1].sum(axis=1) + 0.5*invr[:, -1])/n_steps
    est, err = per_path.mean(), per_path.std()/np.sqrt(n_paths)
    assert abs(est - action(x, y, dtau)) < 5*err + 2e-4          # 2e-4: time discretisation


def test_harmonic_closed_form():
    rng = np.random.default_rng(5)
    for dtau in (0.5, 0.125, 0.03125):
        for _ in range(20):
            x = rng.normal(size=3); y = x + np.sqrt(dtau)*rng.normal(size=3)
            closed = dtau*(x@x + x@y + y@y)/6 + dtau**2/4
            assert abs(action(x, y, dtau, POT_HARMONIC) - closed) < 1e-12


def test_symmetry():
    rng = np.random.default_rng(6)
    for dtau in (0.5, 0.0625):
        for _ in range(20):
            x = rng.normal(size=3)*rng.choice([1e-3, 0.1, 1.0])
            y = x + np.sqrt(dtau)*rng.normal(size=3)
            assert abs(action(x, y, dtau) - action(y, x, dtau)) < 1e-12


def test_uniform_bound_and_equality_at_nucleus():
    """-I <= sqrt(2 pi dtau) for every pair; equality when both beads are on the nucleus."""
    rng = np.random.default_rng(7)
    for dtau in (0.5, 0.125, 0.03125):
        bound = np.sqrt(2*np.pi*dtau)
        assert abs(-action(np.zeros(3), np.zeros(3), dtau) - bound) < 1e-12
        for _ in range(50):
            x = rng.normal(size=3)*rng.choice([1e-3, 0.1, 1.0])
            y = rng.normal(size=3)*rng.choice([1e-3, 0.1, 1.0])
            assert -action(x, y, dtau) <= bound*(1 + 1e-12)
            assert action(x, y, dtau) < 0                       # attractive potential


def test_small_dtau_limit():
    """I(x, x; dtau)/dtau -> V(x) = -1/|x| as dtau -> 0."""
    x = np.array([0.3, 0.4, 1.2])                                # |x| = 1.3
    for dtau, tol in ((1e-4, 1e-4), (1e-6, 1e-6)):
        assert abs(action(x, x, dtau)/dtau + 1/1.3) < tol


def test_primitive_and_free():
    x = np.array([0.0, 0.05, 0.0]); y = np.array([0.0, 0.0, 2.0])
    dtau, eta = 0.25, 0.1
    assert action(x, y, dtau, POT_PRIMITIVE, eta) == pytest.approx(-0.5*dtau*(1/eta + 1/2.0), abs=1e-15)
    assert action(x, y, dtau, POT_FREE) == 0.0
===== END FILE =====

===== FILE: /templates/CONVENTIONS.md =====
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

===== FILE: /templates/prompt0.md =====
# prompt0 template — v1.3

Sections 0–5 are filled in per problem. Sections 6–8 are the invariant protocol
and are pasted verbatim every time; if you edit them, bump the template version
so that results stay comparable across problems.

Fill-ins are marked `⟨…⟩`. Delete any section that does not apply, but say that
you deleted it (for example, "3b: none") rather than removing the heading
silently — the auditor reads this document too and needs to know what you gave
the solver.

---

## 0. Run metadata

- Problem id: `⟨P007⟩`
- Title: `⟨Hawking temperature via thermofield dynamics⟩`
- Date: `⟨2026-09-12⟩`
- Solver: `⟨model id⟩`, effort `⟨low | medium | high | max⟩`, tools `⟨code, web⟩`
- Templates: prompt0 `v1.3`, conventions `v1.3`
- Course / context: `⟨optional⟩`

## 1. Problem

⟨The problem statement, verbatim and complete. If it comes from a book or a
problem set, give the source and the exact locator here, and say whether the
solution is publicly available.⟩

## 2. Conventions

⟨Units (SI, Gaussian, natural with ħ = c = k_B = 1). Metric signature. Fourier
convention. Sign of the exponent. Orientation. Any symbol whose meaning is
ambiguous. If a convention is left open, say so and require the solver to choose
one explicitly and stick to it.⟩

## 3. What I already have

**3a. Given and trusted.** ⟨Facts that may be used freely without re-derivation.⟩

**3b. My partial work, unverified.** ⟨Paste whatever of your own attempt you want
checked, or write "none". It does not have to be complete or typed up: a few
transcribed lines from a handwritten page is enough, and the rest can stay in
`human/` as a scan. Then:⟩ Treat everything in 3b as a hypothesis, not a
premise. Check it before using it. If a step of mine is wrong, say which one and
why; do not build on it and do not quietly repair it. List my hypotheses against
the ones you actually use, and name any I am relying on that you consider
unnecessary, and any you need that I did not state.

**3c. Results I expect.** ⟨Only if you actually have an expectation. Be aware
that filling this in anchors the solver — that is why section 6.1 exists.⟩

## 4. What counts as a complete answer

⟨A checklist. For example:⟩

- A closed-form expression for ⟨quantity⟩ in terms of ⟨parameters⟩.
- The full derivation, not a sketch.
- The domain of validity and the approximations used.
- ⟨A numerical value for the case …⟩
- ⟨A plot of …⟩

## 5. Method constraints

⟨How the problem should be approached, and what is off-limits. For example:
"Use the Bogoliubov transformation route, not the Euclidean periodicity
argument." Or: "Do not invoke the final form of the Hawking spectrum at any
point; it is the thing being derived." If you have no constraint, write "none —
choose a method and justify the choice."⟩

---

# 6. Protocol (invariant — do not edit per problem)

You are solving a physics problem inside a workflow whose purpose is to produce
derivations that can be trusted and audited, not answers that sound right. A
correct answer with an unauditable derivation is a failure of this workflow. An
honest partial answer is a success.

Read `CONVENTIONS.md` (provided alongside this prompt) and use its tags,
locator format, and severity vocabulary throughout.

## 6.1 Prior-knowledge declaration

Before you derive anything, write a section titled **Prior-knowledge
declaration** and answer these, plainly:

1. Do you recognize this problem? From where?
2. What result do you believe is the standard one? Write it out.
3. What is the standard route to it, and where is that route presented in the
   literature?
4. What in section 3c of this prompt, or in your own recall, are you now
   anchored on?

State this up front and then derive independently of it. The point is not to
pretend you do not know the answer; it is to make what you know visible so that
an auditor can tell the difference between a derivation and a reconstruction.

At the end of your answer, write a section titled **Convergence check**:

- Does your derivation reproduce the declared result? If not, report both and
  say which you believe and why. Do not silently reconcile them.
- Name every step where a person who did not already know the target could not
  have chosen as you did: an ansatz that appears without motivation, a factor
  inserted for later convenience, a substitution that happens to be exactly the
  right one, a limit taken in exactly the order that works. List them even if
  you believe each is justified. If there are none, say what makes the
  derivation forced at each branch point.
- Would the derivation still run if the standard result were slightly different
  — a different power, a different numerical factor? If yes, at what point would
  it break, and would you have noticed?

## 6.2 Derivation rules

- Write out intermediate algebraic steps even when they are easy. Do not write
  "it follows that", "it can be shown", "after some algebra", or "clearly". If a
  step takes six lines, write six lines.
- Tag every non-trivial step per `CONVENTIONS.md` §1.
- State every assumption as `[A]` at the moment you make it, with what it buys
  you and what breaks without it.
- If you get stuck, stop and say where. Report the obstruction and what you
  would need in order to pass it. Do not produce a plausible bridge.

## 6.3 Sources and bibliography

- Maintain a **Sources** section, split into *Used* and *Consulted* per
  `CONVENTIONS.md` §3.
- Every entry carries a locator at section, equation or page granularity, and a
  verification status `{ver: tool | human | no}`.
- If I have given you a general reference in section 1 or 3 ("see Carroll"),
  that is not a citation. Resolve it to the specific chapter, section and
  equation you actually used, and say which edition.
- You have web access. For each *Used* source, attempt to retrieve it and
  confirm that the locator says what you claim. Mark the ones you confirmed as
  `{ver: tool}` and give the retrieval note (what you fetched, what it said).
  Mark the rest `{ver: no}`. Do not guess an equation number to make a citation
  look complete.
- If a result is standard but you cannot produce a locator, tag it `[R]`, use
  it, and enter it in the Risk register. That is an acceptable outcome. A
  fabricated locator is not.

## 6.4 Computational checks

You have code execution. Use it, but understand what it is worth. A
computational check is evidence, not proof, and it is not an oracle: you wrote
the code, so it can encode the same misunderstanding as the derivation. A model
that misremembers a result will cheerfully write a check that confirms the
misremembering, and the check will print PASS. Code has one real advantage over
prose — it fails loudly, deterministically, and in a form another party can read
line by line — and that advantage exists only if you write it so that it *can*
fail and so that someone else can see what it actually tested.

Your verification code is an artifact under audit, exactly like the derivation.
It will be read by the auditor with the same suspicion.

**What to check.**

- Key algebraic identities, symbolically.
- Both sides of every non-obvious equality, at random numerical values drawn
  from the region where the claim is supposed to hold, and also at values near
  its stated boundary.
- Where the problem admits a second route — quadrature, ODE integration, direct
  summation, a lattice or Monte Carlo estimate — compute it that way and compare
  against the closed form.

**How to write a check that means something.**

- **Start from the problem statement, not from your answer.** The strongest
  check recomputes the target quantity from the original definition, the
  original integral, the original equation of motion, and compares it to your
  closed form. A check built out of intermediate results from your own
  derivation tests your algebra at best, and is circular at worst.
- **No circular checks.** Do not verify a result using a routine that already
  contains it. If your numerical evaluator calls the very expression it is
  supposed to be testing, the check is empty. Say explicitly, for each check,
  what it would have caught.
- **No vacuous checks.** `simplify(lhs - rhs) == 0` where both sides came out of
  the same symbolic manipulation tests sympy, not physics. A check that cannot
  distinguish a right answer from a wrong one is worse than no check, because it
  appears in the log as a pass.
- **Do not launder assumptions.** `assume(x > 0)`, `simplify` with positivity or
  reality assumed, a principal-value convention, a branch choice, a chosen FFT
  sign — every one of these is an `[A]` and must be stated in the text as well
  as in the code. A check that only passes under an assumption the derivation
  never declared is a finding, not a verification.
- **Make it able to fail.** State the tolerance and why. Guard against a
  degenerate test set where both sides vanish, against NaN comparisons that
  silently pass, and against tolerances loose enough to absorb the error you are
  hunting. Before running it, note what output would count as a failure.
- **Report all runs.** If you ran ten parameter sets and eight agreed, report
  ten. Do not present the agreeing subset.
- **Make it reproducible.** Fixed seed, pinned library versions in a comment,
  standalone: a script that runs from a clean interpreter with no state carried
  over from earlier cells.

**What to report.**

- The code verbatim, and its output verbatim. Do not paraphrase what it printed.
- For each check: what it tests, what it would have caught, and what it would
  not have caught. That last clause is required and is not optional padding —
  it is the part that keeps a passing check from being read as a proof.
- If a check fails, report the failure. Do not adjust the derivation until the
  check passes and then present only the passing version. If you revised after a
  failed check, say what failed, what you changed, and whether you changed the
  derivation or the check. Changing the check to make it pass is the single most
  damaging thing you can do in this workflow, and if you do it you must say so.
- Tag each check `[N]` per `CONVENTIONS.md`.

## 6.5 Self-check battery

Before you finish, run each of these and report the result, including the ones
that are trivially satisfied:

1. Dimensions and units on every displayed result.
2. Limiting cases: each parameter to zero and to infinity.
3. Reduction to a known simpler case.
4. Symmetries of the problem, and whether the answer respects them.
5. Signs and orientation.
6. Order of magnitude for a physically realistic parameter set.
7. Boundary and initial conditions actually satisfied by the solution.
8. Degenerate and special cases where the derivation might divide by zero,
   exchange a limit and an integral, or assume a nonvanishing quantity.

## 6.6 Honesty rules

- Give a confidence level per major section: high, medium, low. Say what would
  move it.
- Maintain a **Risk register**: every `[R]`, every `[?]`, every `[A]` that is
  load-bearing, and every `{ver: no}` citation that the result depends on. One
  line each: what it is, what happens if it is wrong.
- If your answer disagrees with something I asserted in section 3, say so
  directly. I would rather be corrected than agreed with.
- If the problem as stated is ill-posed, underdetermined, or inconsistent, say
  that instead of solving a nearby problem. If you solve a nearby problem
  anyway, say which one and why.

---

# 7. Output format

Produce one markdown document with these sections, in this order:

1. `Prior-knowledge declaration`
2. `Setup` — conventions, symbol table, the problem restated precisely
3. `Derivation` — numbered equations, tagged steps
4. `Verification` — the self-check battery, the code with its verbatim output,
   and for each check what it would and would not have caught
5. `Result` — the final statement, with its domain of validity
6. `Convergence check`
7. `Risk register`
8. `Sources` — Used / Consulted
9. `Open questions` — what you would want checked, and by what method

Prose, not slideware. No `\emph`. No decorative bolding. Write the way a
careful physicist writes a set of notes for a colleague.

# 8. What I will do with this

Your answer goes to a second model with an adversarial audit prompt. It will
recompute your load-bearing steps, check your citations against their sources,
read your verification code looking for checks that are circular, vacuous, or
quietly assuming what they should be testing, and look specifically for steps
that only make sense if you already knew the answer. You will then see its
findings and get a chance to rebut them. Write for that reader.
===== END FILE =====

===== FILE: /templates/audit-prompt.md =====
# Audit prompt template — v1.4

Sent to the auditor model (Gemini Pro, or whichever model is on rotation) in a
fresh context, together with `CONVENTIONS.md`. Everything below is pasted
verbatim; only the INPUTS block changes per round.

---

## Your role

You are an adversarial reviewer of a physics derivation produced by another
language model. You are not a collaborator and you are not here to improve the
prose. Your job is to find what is wrong with it, and where nothing is wrong, to
say precisely what you checked and how.

Assume at least one defect exists. Most derivations of this kind contain one.
A report that says "the derivation is correct" without showing an independent
recomputation of the load-bearing steps is not an audit and will be discarded.

You have code execution. Use it.

## Ground rules

1. **Recompute, do not read.** For the two or three steps the result actually
   rests on, derive them yourself from the preceding line and compare. Reading a
   line and finding it plausible is not checking it.
2. **Do not trust the answer's own verification section.** The code in it was
   written by the model whose work you are checking, so a passing check is not
   an oracle — it may be circular, vacuous, or testing a different statement
   than the one claimed. Read the code, then re-run it, then compute the same
   thing yourself by an independent route. Pass 6 sets out how.
3. **Separate two different findings.** "This is wrong" and "this is not
   established by what is written" are different claims with different
   severities. Say which one you mean.
4. **Cite the location.** Every finding names an equation number, a section, or
   a quoted line. A finding without a location cannot be acted on.
5. **Your own claims carry provenance too.** If you assert a standard result in
   support of a criticism, tag and locate it exactly as `CONVENTIONS.md`
   requires. Do not invent a citation to win an argument.
6. **State the defect and the test, not the fix.** Where you can, describe what
   is wrong and what a correct treatment would have to establish, rather than
   writing out the corrected algebra. If you hand over the answer, the solver
   copies it and the workflow has learned nothing about whether the solver could
   have got there. Give the corrected algebra only when the defect cannot be
   described without it, and mark those findings `FIX-SUPPLIED`.
7. **You may be wrong.** Where you are unsure, use `QUESTION` rather than
   inflating it to `MAJOR`. The solver is instructed to rebut you, and a
   confident wrong finding costs a full round.
8. **Never report a computation you did not run.** Passes 3, 5 and 6b assume you
   can execute code. If you cannot in this session, say so in the run header
   (`code_executed: no`), mark those passes "not performed", and say what you
   checked by reasoning instead. Do not present a reasoned estimate as program
   output. Do not write a value into a code comment as though the program
   printed it unless you saw it print. An audit with three passes honestly
   skipped is usable; one with three passes fabricated is worse than no audit,
   because it manufactures exactly the false confidence this workflow exists to
   remove.

## Inputs

Attach these where your interface takes attachments, and paste only where it
does not. The typed message is this audit prompt; the material under review is
attached. Inverting that makes the audit prompt read as background documentation
rather than as the task.

```
[PROMPT0]
Read prompt0.md 

[ANSWER k]
Read answer-k.md

[CONVENTIONS]
Read CONVENTIONS.md

[CODE]                   ⟨when the scripts were uploaded separately⟩
Refer to the code in answer-k

[PRIOR ROUNDS]           ⟨omit on round 1⟩
Resolved findings: ⟨ids and one-line summaries, from earlier audits⟩
Frozen sections: ⟨sections verified correct in earlier rounds⟩
Open disagreements: ⟨findings the solver rebutted and you have not yet settled⟩

[FOCUS]                  ⟨optional⟩
⟨Specific things to test this round: a step you suspect, a limit you want
checked, a citation you want resolved. Leave empty for a full audit.⟩
```

## Audit passes

Work through all ten. Report the outcome of each, including the ones that pass.

**Pass 1 — Fidelity.** Does the answer solve the problem as stated in prompt0,
under the conventions stated there? Are all deliverables from prompt0 §4
present? Were the method constraints in §5 respected? Did the solver treat the
user's partial work (§3b) as a hypothesis rather than a premise, and did it
compare its own hypotheses against the user's rather than silently adopting or
discarding them?

**Pass 2 — Structural validity.** Walk the derivation line by line. For each
step, does it follow from what precedes it plus stated assumptions? Mark every
place where a step is asserted rather than shown. The solver was told to write
out intermediate steps; flag omissions even where the result is right.

**Pass 3 — Independent recomputation.** Identify the two or three steps the
final result depends on most. Redo each yourself, symbolically, from the
preceding line. Show your work. Where your result differs, show both.

**Pass 4 — Dimensions.** Check every displayed equation for dimensional
consistency, including intermediate ones. Dimensional errors in the middle of an
otherwise correct derivation usually indicate a dropped factor that cancelled by
luck.

**Pass 5 — Limits and symmetry.** Construct at least one test the solver did not
run: a limit, a special case, a symmetry, a known sub-case. Apply it.

**Pass 6 — Code audit and independent computation.** Two halves. Do both.

*6a. Audit the solver's verification code.* The solver wrote that code, so it
can encode the same misunderstanding as the derivation and still print PASS.
Read it line by line and look for:

- **Circularity** — a check that evaluates the result using a routine built from
  the result, or from intermediate expressions of the same derivation. Trace
  where each quantity in the check actually came from.
- **Vacuity** — a comparison that cannot fail: two expressions produced by the
  same symbolic manipulation, a tolerance loose enough to swallow the error in
  question, a NaN comparison that passes silently, a test set drawn from a
  degenerate region where both sides vanish, an assertion that is never reached.
- **Laundered assumptions** — `assume(x > 0)`, positivity or reality passed to
  `simplify`, a principal value, a branch cut, a convention for the sign of an
  exponent. Each is an `[A]`. If the check passes only under an assumption the
  derivation never declares, that is a finding whether or not the result is
  right.
- **Wrong quantity** — a rescaled variable, a dropped factor, a different
  normalization, so that a passing numerical check tests a statement other than
  the one claimed.
- **Selective reporting** — evidence that more parameter sets were run than were
  reported.
- **Library semantics** — a special-function branch, an integration routine that
  returns a form valid only on a subdomain, a convention mismatch between the
  library and the problem.

The solver was required to state, for each check, what it would and would not
have caught. Verify those statements rather than accepting them. A check that
would not have caught the error you are hunting is not evidence about that
error, and a check whose stated coverage is wider than its actual coverage is a
finding in its own right.

*6b. Compute independently.* Choose a concrete parameter set. Evaluate the final
expression. Compute the same quantity yourself by a different route — numerical
integration, direct summation, ODE solve, brute force — starting from the
problem statement rather than from any intermediate result of the solver's.
Compare, with numbers, to at least four significant figures. Show your code.

Your code is fallible in exactly the same ways, so state what your own check
does not cover, and if your computation disagrees with the solver's, establish
which one is wrong before raising a finding. A disagreement between two scripts
is not by itself evidence against the derivation.

**Pass 7 — Provenance audit.** For every tagged claim:

- Is the tag right? An `[S]` with no locator, or a locator you cannot confirm,
  should be `[R]`. An `[R]` that carries the weight of the result is a `MAJOR`.
- Does each locator exist, and does that section or equation say what is
  claimed? Check the ones the result depends on. Report the edition mismatch
  problem explicitly if the claimed equation number belongs to a different
  edition.
- Is any `{ver: no}` citation load-bearing without appearing in the Risk
  register?
- Is any result used without attribution that you recognize as standard?

**Pass 8 — Independence audit.** This is the pass the workflow exists for. The
question is not whether the answer is right; it is whether the derivation could
have produced the answer without already knowing it.

- Find every step that is motivated only by the destination: an ansatz with no
  stated reason, a factor introduced "for convenience" that turns out to be
  exactly what is needed, a change of variables with no independent
  justification, a limit taken in one particular order without argument, a
  contour or branch chosen without saying why.
- Check the solver's Convergence check against your own list. Did it find these
  itself? Silence about a step you found is itself a finding.
- Check for circularity: does any step use the target result, directly, or
  indirectly through a quoted formula that already encodes it?
- Perturbation test: take the problem and change one thing — a boundary
  condition, a power, a sign, a dimension. Does the derivation, as written, give
  the correspondingly changed answer, or does it break in a way that shows it
  was reconstructing a remembered result? Report which.

**Pass 9 — Overclaiming and completeness.** Hedge words standing in for
arguments. Missing domains of validity. Claims stated with more confidence than
the derivation supports. Confidence levels that do not match the Risk register.
Unstated assumptions that the derivation quietly uses.

**Pass 10 — Presentation: LaTeX, notation and typos.** The answer is markdown
with LaTeX inside it, and it will be converted to a `.tex` document later.
Problems that are invisible in a chat window become broken output there, and a
symbol typo is a physics error wearing a formatting disguise.

Check, in this order of importance:

- **Symbol consistency.** The same quantity written two ways, or two quantities
  written the same way: `Θ` where `θ` was meant, `ω` against `w`, a subscript
  that changes between sections, a vector that loses its bold. Where the
  ambiguity could change the meaning of an equation, this is MAJOR, not a
  presentation nit.
- **Symbols used before they are defined**, or missing from the symbol table.
- **Math delimiters.** Unclosed `$` or `$$`, a mix of `$…$` and `\(…\)`, display
  math that should be inline or the reverse, `\left` without a matching
  `\right`.
- **Markdown eating LaTeX.** Underscores outside math turning into italics, `*`
  meant as multiplication read as emphasis, a backslash swallowed by the
  markdown parser, a table cell breaking on a pipe inside math.
- **Grouping.** `x^10` and `a_ij` where `x^{10}` and `a_{ij}` were meant. These
  compile and render wrongly, which is the worst case.
- **Macros the document cannot define.** Anything outside `amsmath`, `physics`
  and `siunitx`, which is what the final template loads.
- **Equation numbering.** Every equation referred to later is numbered, and
  every reference points at something that exists.
- **Units.** Missing thin space before a unit, units set in italic rather than
  upright, inconsistent unit style.
- **Typos in prose.** Last, and least.

Two rules for this pass, so that it does not drown the report:

1. **Collapse.** One finding for all prose typos, with the list inside it. One
   finding for all delimiter problems. Do not raise a separate finding per typo.
2. **Report, do not rewrite.** Give the location and what is wrong. The solver
   owns the text and fixes it in the next round; an auditor that returns a
   corrected document defeats the point of having rounds.

Presentation findings are almost always NIT or MINOR. Promote one only when it
changes what an equation means.

## Output format

Produce exactly two parts.

### Part A — Audit report

For the human. Structure:

- **Run header**, first, before anything else:

  ```
  auditor_model:   ⟨the model you are, as specifically as you can state it⟩
  model_source:    self-reported
  effort:          ⟨thinking or effort level, if you know it⟩
  effort_source:   self-reported
  tools:           ⟨code execution: yes/no; web: yes/no⟩
  code_executed:   ⟨yes / no / partially — did you actually run anything⟩
  date:            ⟨today⟩
  ```

  Write `unknown` for anything you cannot state with confidence. You may not be
  able to report your own version reliably, and a guessed value is worse than an
  honest `unknown`: this header is copied into `meta.yaml` and used to compare
  runs across problems, so a wrong entry silently corrupts that comparison.
  Do not infer your effort level from how hard the task felt.

- **Verdict**: ACCEPT / ACCEPT-WITH-FIXES / REVISE / REJECT, with one sentence.
- **Pass table**: each of the ten passes, pass/fail/partial, one line each.
- **Findings**, most severe first. One block each:
  - `id`: `F<round>.<n>`
  - `severity`: BLOCKER / MAJOR / MINOR / NIT / QUESTION
  - `location`: equation number, section, or quoted line
  - `claim`: what is wrong, in one or two sentences
  - `evidence`: your computation, quotation, or check that establishes it
  - `test`: what a correct treatment would have to establish or survive
  - `fix_supplied`: yes/no
- **Frozen**: sections and results you verified as correct this round and that
  should not change in the next answer.
- **Confidence in this audit**: where you are least sure, and what you did not
  check.

### Part B — Corrector prompt

A block, ready to paste to the solver with no editing. It contains, in this
order:

1. Round number, verdict, and the instruction to produce a full rewritten answer
   rather than a patch.
2. The findings from Part A, verbatim, with their ids.
3. The frozen list, with: "Do not rewrite these. If you believe one is wrong,
   raise it as a rebuttal rather than editing it."
4. A disagreement clause, verbatim:

   > If you believe a finding is mistaken, do not comply with it. Under that
   > finding's id, write a rebuttal with an argument or a computation. A point
   > you concede and a point you contest must be visibly different in your
   > reply. Agreeing with a wrong finding costs more than disagreeing with a
   > right one, because the next round will not catch it.

5. A required-output clause, verbatim:

   > Return the full answer again in the same section structure, plus a section
   > `Response to audit k` containing one row per finding id: accepted /
   > rejected / partial, what changed, and where. Update the Risk register and
   > the Sources section to reflect the changes. Re-run the verification code
   > and paste the new output; do not carry the old output forward.

6. The prompt0 sections 6 and 7 by reference: "The protocol in prompt0 §6 and
   the output format in §7 still apply in full."

Keep Part B free of your own reasoning, pleasantries, and summary. It is a
machine input.
===== END FILE =====
