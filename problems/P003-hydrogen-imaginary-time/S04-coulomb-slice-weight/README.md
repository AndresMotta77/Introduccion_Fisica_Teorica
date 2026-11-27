# P003.S04 — The Coulomb slice weight: finiteness and the hydrogen levels

**Date:** 2026-11-12
**Verdict:** ACCEPT (audit 2, on answer-2; answer-3 is the cleanup pass for its one NIT and was not audited)
**Rounds:** 2 audit rounds, 3 answers
**Status:** closed (2026-11-26)

## 1. The problem

<!-- Statement, verbatim. Image in assets/figures/ if there is one. -->

<!-- Filled by /log on 2026-11-26: §1 of prompts/prompt0.md, verbatim. The other sections are yours. -->

Let $K = -D\nabla^2$ on $L^2(\mathbb R^3)$, with free kernel
$\rho_0(\mathbf x, \mathbf x'; t) = (4\pi D t)^{-3/2} \exp\!\big(-|\mathbf x - \mathbf x'|^2/4Dt\big)$. For a potential $V$ and
a slice of length $\tau$, define

$$
I_V(\mathbf x, \mathbf x') = \int_0^\tau du\, \frac{1}{\rho_0(\mathbf x, \mathbf x'; \tau)} \int d^3 y\,
\rho_0(\mathbf x, \mathbf y; u)\, V(\mathbf y)\, \rho_0(\mathbf y, \mathbf x'; \tau - u), \qquad
w(\mathbf x, \mathbf x') = \rho_0(\mathbf x, \mathbf x'; \tau)\, e^{-I_V(\mathbf x, \mathbf x')} .
$$

(a) Show that, for each $u$, the inner integral divided by $\rho_0(\mathbf x, \mathbf x'; \tau)$ is the
average of $V$ over a Gaussian distribution of $\mathbf y$, and give its mean and covariance as
functions of $\mathbf x, \mathbf x', u, \tau, D$.

(b) For $V = -q^2/r$, reduce $I_V$ to a single one-dimensional integral suitable for numerical
work. Prove that $I_V$ is finite for all $\mathbf x, \mathbf x' \in \mathbb R^3$, including $\mathbf x = \mathbf x' = 0$.
Give its value at $\mathbf x = \mathbf x' = 0$, its behaviour as $|\mathbf x|, |\mathbf x'| \to 0$ and as
$|\mathbf x|, |\mathbf x'| \to \infty$, and a bound on $|I_V|$ uniform in $\mathbf x, \mathbf x'$.

(c) Hydrogen with an infinitely heavy nucleus, in atomic units: $D = \tfrac12$, $q = 1$. The
kernel $w$ defines an integral operator $T_\tau$ on $L^2(\mathbb R^3)$ that commutes with rotations.
Reduce it to radial operators for angular momentum $l = 0, 1, 2$, and compute numerically the
eigenvalues $\lambda_{nl}(\tau)$ that correspond to the bound states with $n \le 3$, for at least
four values of $\tau \le 0.5$ spanning a factor of at least eight. Compare
$E_{nl}(\tau) = -\tau^{-1} \ln \lambda_{nl}(\tau)$ with the exact levels: report the differences, the
splittings between states of equal $n$ and different $l$, the extrapolation to $\tau \to 0$, and
the order in $\tau$ of the error, measured from your data rather than assumed.

## 2. My first attempt

<!-- One paragraph, if you made one. Whatever form it took is in human/.
     Delete this section if there was no attempt. -->

## 3. First interaction with the AI

<!-- The prompt is in prompts/prompt0.md. Which model, which effort level,
     how long it took. The hypotheses it put on the table. -->

## 4. Audit

<!-- What the auditor found. Which findings were accepted, which were rebutted
     and upheld. -->

## 5. How the model handled being corrected

<!-- Your own read of the exchange, written after the loop closed. Nobody but
     you can write this section: it is a judgement about how the conversation
     went, not a fact recoverable from the files.

     Worth noting when it applies:
     - Did it concede anything without an argument, or concede a point you
       later decided was right after all?
     - Did it push back, and was the rebuttal any good?
     - Did any answer look retrieved rather than derived, and what gave it
       away?
     - Did a correction of yours send it somewhere worse?
     - Anything it did that you would not have predicted.

     One honest paragraph beats a checklist. Delete the section if nothing
     about the exchange was worth recording. -->

## 6. Reflection

<!-- What actually happened, in your own words. This section is the point of
     the logbook. -->

## 7. What this problem changed in the method

<!-- Only if something did. Delete this section otherwise. -->
