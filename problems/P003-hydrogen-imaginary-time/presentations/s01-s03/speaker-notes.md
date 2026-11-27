# Speaker notes — S01–S03 deck

Copied from the `<aside>` of each slide in `artifact/slides/`, in deck order. About 1,580 words, roughly twelve minutes at 130 words a minute.

## 1. Hydrogen from imaginary time (`cover`)

Good morning. This is the second part of our project on the hydrogen ground state from imaginary time. Last time we showed why the standard path integral breaks down at the nucleus. Today we present three subproblems: that breakdown, the lower bound Kole and De Raedt use to repair it, and a test of their approximation on the harmonic oscillator. For each one we compare what we found with what the paper says.

## 2. The paper’s argument, in four subproblems (`roadmap`)

The Kole–De Raedt paper makes its argument in four steps, and we split our work the same way. S01 covers the first pages: the primitive slicing fails for hydrogen. S02 covers equations seven to sixteen: a lower bound on the propagator and the approximation built from it. S03 is the paper’s test on the harmonic oscillator, equations seventeen to twenty and Table I. S04, hydrogen itself, is prepared but not yet run. Each subproblem was solved by an AI model, checked by a second model, and then checked by us. For S02 and S03 the solver was not allowed to read the paper, so that we could compare its result with the paper afterwards.

## 3. The standard slicing is infinite for hydrogen (`s01`)

A short reminder of S01. In atomic units the primitive slicing gives each bead the weight e to the delta tau over r. Near the nucleus a single bead already gives an infinite integral: the lower bound grows like the logarithm of the cutoff, and the true growth, in the figure, is exponential in one over the cutoff. The paper only says that Monte Carlo sampling with this weight drives the beads into the nucleus. S01 shows more: the integral is infinite for every number of beads and every slice length. The exact kernel is finite, 0.91957 at the origin for tau equal to one. So the fault lies in the slicing, and that is what Kole and De Raedt set out to repair.

## 4. Average the potential along the path (`fix`)

Here is their repair. The Feynman–Kac formula writes the exact kernel as the free kernel times an average over Brownian bridges, paths that start at x and end at x prime. Jensen’s inequality says that the average of e to the minus X is at least e to the minus the average of X, for any probability measure. The free kernel is positive, so the bridges do form a probability measure. Moving the average inside the exponential gives the boxed bound, which is equation fourteen of the paper. S02 derived it twice, once from the product formula as the paper does and once from Feynman–Kac, and found the same inequality. It also shows where it would fail: in real time, or for fermions, the weight is not positive and Jensen does not apply.

## 5. A modified Trotter–Suzuki formula (`bridge`)

What is the average of V over a bridge? At each intermediate time u the bridge position is Gaussian, centred on the straight line from x to x prime, with a variance that vanishes at both ends and is largest in the middle. The figure shows a few sampled bridges and that envelope. So the potential is smeared over a Gaussian. Applying the bound to every slice of a closed path gives the approximant Z hat m, equation sixteen of the paper, and it always lies below the exact partition function. If the integral over u is replaced by the trapezium rule, only the endpoints survive and we get back the ordinary symmetric Trotter slicing. In this sense the approximant is a modified Trotter–Suzuki formula.

## 6. How tight is the bound? (`tight`)

How close is the bound? For a smooth potential S02 finds that, per slice, the logarithm of the exact kernel exceeds the bound by D tau cubed over twelve times the squared gradient of V at the midpoint. Summed over m slices this gives a relative error in Z of order one over m squared, always from below. The paper gives no error estimate at all. The solver noticed, only after deriving it, that the per-slice term is the correction term of the Takahashi–Imada fourth-order method. The figure checks this on the oscillator against the exact Mehler kernel: the tau cubed law holds over five decades, and for long slices the bound is still valid but very loose.

## 7. For Coulomb the averaged action is bounded (`coulomb`)

Now the Coulomb potential. The average of one over r over a Gaussian has a closed form with the error function, and it is never larger than the square root of two over pi divided by sigma. Integrating over the slice gives a bound on the whole averaged action: q squared times the square root of pi tau over D, reached at the nucleus. So the slice weight is finite everywhere, where the primitive one was infinite. The figure compares this bound with S01’s exact kernel at the origin. The bound lies below, as it must, and is close for short slices; at tau equal to one it gives 0.779 against the exact 0.920. One caution: near the nucleus the error per slice is of order tau, so the one over m squared estimate does not hold there.

## 8. The bound is right; three misprints in its derivation (`paper02`)

This is how S02 compares with the paper. The main result, equation fourteen, agrees. Three things in the derivation do not. In equation twelve the free kernel is printed with the wrong sign in the exponent. In equation thirteen the two kernels around a bead carry the wrong times, and an equality is written as an inequality. After equation fourteen the text says the left-hand side reduces to Trotter, where it is the right-hand side. All three are misprints, and the intended argument is clear. The paper also asserts without proof that the bound is finite for Coulomb, and gives no error estimate; S02 supplies both. These labels come from our discrepancy ledger. We read the arXiv version; the published one may already correct some of them.

## 9. The test case in closed form (`osc`)

S03 tests the approximation where everything is known exactly, the harmonic oscillator. The bridge average of x squared over two gives the slice weight, which matches the paper’s equation seventeen. Closing a ring of m beads and diagonalising with Fourier modes gives Z hat m in closed form, and the primitive slicing gives the familiar arcsinh formula. Two problems with the paper. It defines the potential as M omega squared x squared without the factor one half, although its own equation seventeen and its exact energy use the one half. And in equations eighteen and nineteen the Fourier factor should carry m squared. As printed, equation nineteen grows with m, to 4.84 at beta equal to one and m equal to one hundred, where the exact value is 1.08.

## 10. Table I, recomputed (`table1`)

With the corrected formulas we recomputed Table I. Of the thirty approximate energies printed, twenty-two agree to every digit, four differ in the last digit, and four do not reproduce. These are the four in the middle of the table. Our own earlier check, which builds the matrices directly, gives the same numbers as S03, so the disagreement is with the printed table. Two of the bad entries, at beta five and m one hundred, are close to the m equal to five hundred values; the one at beta ten, m ten, looks like a dropped digit. The table also shows a pattern: the bridge energy is always above the exact value and the primitive one below, by about the same amount once m is ten or more.

## 11. The levels of one slice (`levels`)

S03 also went beyond the paper, which only looks at thermal energies. The slice operator of the bridge weight has a Mehler-type spectrum, so its levels are known exactly. To second order in tau the bridge levels are too high by two n plus one over forty-eight times tau squared, and the primitive levels too low by the same amount. That explains a remark the paper makes without explanation, that the average of the two energies is remarkably close to the exact one. So for a smooth potential the bridge weight is no more accurate than the primitive one; what it adds is the bound and, for Coulomb, finiteness. For tau larger than root six the operator stops being positive, which affects two m equal to one rows of Table I.

## 12. How far these results can be trusted (`checks`)

A word on how far these results can be trusted. For S02 and S03 the solver was Claude Opus 5.5, in a chat outside our project, told not to read the paper. It recognised the construction in outline and said so before deriving. The auditor was Gemini, without code execution. It accepted S02 with one question about notation, and S03 with one typesetting fix. Independently, our own checks reproduce the S03 table, the S03 level formula and the S02 Coulomb bound, and S01’s exact kernel lies above S02’s bound wherever we compared. What has not been done: the targeted tests we had prepared for the auditor were not sent, so the perturbation test did not run, and nobody has yet compared against the published version of the paper.

## 13. What S01 to S03 established (`summary`)

To sum up. The primitive path integral of hydrogen is infinite, while the exact kernel is finite. The Kole–De Raedt bound holds, and their approximant converges to the exact partition function from below, as one over m squared for smooth potentials. For Coulomb the averaged action is bounded, so the weight is finite at the nucleus. On the oscillator their formulas hold once three misprints are fixed, and four entries of Table I do not reproduce. Next is S04: the Coulomb weight in the paper’s form, equation twenty-five, and the hydrogen levels from the slice operator. After that, whether the hydrogen weight can be sampled at all, and the Monte Carlo code. Thank you.
