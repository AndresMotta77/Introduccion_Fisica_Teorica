## 0. Run metadata

- Problem id: `P003.S15`
- Title: `A calibrated error budget for an extrapolated Monte Carlo estimate`
- Date: `⟨date sent⟩`
- Solver: `⟨model id⟩`, effort `⟨effort⟩`, tools `code, web`, context `⟨clean | project⟩`
- Attachments: `CONVENTIONS.md`
- Templates: prompt0 `v1.3`, conventions `v1.5`

## 1. Problem

A simulation with a discretisation step $h > 0$ estimates a quantity $Q(h)$. The target is the
limit $Q(0) = \lim_{h \to 0} Q(h)$. Two versions of the simulation, A and B, differ in a choice that
changes $Q_A(h)$ and $Q_B(h)$ at finite $h$ but not the limit: $Q_A(0) = Q_B(0) = Q(0)$. The form of
$Q_A(h)$ and $Q_B(h)$ is not known. It need not be analytic at $h = 0$; a term in $h^{3/2}$ is
possible. The estimates are:

| set | $h$ | estimate $y$ | standard error $\sigma$ |
|---|---|---|---|
| A | 1/2 | −0.2974700 | 0.000484 |
| A | 1/4 | −0.2993933 | 0.000400 |
| A | 1/8 | −0.3011746 | 0.000400 |
| A | 1/16 | −0.3020642 | 0.000455 |
| A | 1/32 | −0.3028652 | 0.000480 |
| B | 1/2 | −0.3071949 | 0.000534 |
| B | 1/4 | −0.3054496 | 0.000541 |
| B | 1/8 | −0.3039061 | 0.000529 |
| B | 1/16 | −0.3028599 | 0.000635 |

The following rule, R0, was fixed before these data were seen.

1. For each set separately, fit by weighted least squares, with the standard errors taken as
   exact, three models: M1, $Q_0 + a h$; M2, $Q_0 + a h + b h^2$; M3, $Q_0 + a h^p$ with $p$ free
   (no bounds; the fit is started at $p = 1$). The standard error of $Q_0$ is taken from the
   covariance matrix of the fit.
2. A fit is accepted if its $\chi^2$ has p-value above 0.05 and if its $Q_0$ changes by less than
   its own standard error when the point with the largest $h$ is removed and the same model is
   refitted.
3. The central value is $Q_0$ of the accepted model for set A with the fewest parameters (M1, then
   M2, then M3). Its standard error is the statistical entry.
4. The extrapolation entry is the largest $|Q_0(\text{other accepted model of A}) - Q_0(\text{central})|$,
   combined in quadrature with the change of the central $Q_0$ when the largest $h$ is removed.
5. The trial entry is $|Q_0^A - Q_0^B|$, with both taken from the model that gave the central value.
6. Two further entries, $2.3 \times 10^{-5}$ and $1 \times 10^{-6}$, come from separate deterministic
   estimates and are fixed.
7. All entries are combined in quadrature into a total, and the result is reported as
   central value $\pm$ total, meant as a 68% interval for $Q(0)$.

(a) Apply R0 to the data. Report every fit and the resulting interval.

(b) Find the frequentist coverage of R0's interval by simulation. State the class $\mathcal C$ of true
curves $(Q_A, Q_B)$ over which you simulate. It must contain curves with an $h^{3/2}$ term and
curves of the size and shape the data allow. Simulate data sets with the same $h$ and $\sigma$ and
run all of R0 on each, including the acceptance tests and the model selection. Report the coverage
over $\mathcal C$, and separately for each selected central model. For each entry of the budget,
find its distribution when $Q_A$ and $Q_B$ are exactly of the form M2, and say which entries
measure statistical noise rather than a systematic error.

(c) Design a rule R1 whose stated 68% interval has 68% coverage over $\mathcal C$, within the Monte
Carlo error of your simulation, and report its 95% coverage as well. Write R1 as an algorithm that
can be run without judgement. Say how R1 behaves when the true curve lies outside $\mathcal C$, and
test one such case of your choice.

(d) Apply R1 to the data. Report the 68% and 95% intervals for $Q(0)$ and compare them with the
result of (a).

## 2. Conventions

$h$ is dimensionless and $Q$ is in arbitrary units. A standard error is the standard deviation of
the sampling distribution of the estimate. The coverage of an interval rule is the probability,
over repeated data sets with the same $h$ and $\sigma$, that the interval contains the true $Q(0)$.
Every coverage statement must say for which true curves it holds.

## 3. What I already have

**3a. Given and trusted.** The nine estimates are independent and Gaussian, with means
$Q_A(h_i)$ and $Q_B(h_i)$ and the standard deviations listed. $Q_A$ and $Q_B$ are continuous on
$[0, 1/2]$ and share the value $Q(0)$. The data are blinded: one undisclosed constant has been added
to all nine values. Report every result for the blinded quantity. Nothing about the system that
produced the data is needed or available.

**3b. My partial work, unverified.** None.

**3c. Results I expect.** None.

## 4. What counts as a complete answer

- (a): a table of the six fits ($Q_0$, its standard error, the other parameters, $\chi^2$, degrees of
  freedom, p-value, change on removing the largest $h$, accepted or not), the budget entry by entry,
  and the interval.
- (b): the class $\mathcal C$, written as a parametrised family with stated ranges and a stated way of
  drawing from it; the coverage of R0 with its Monte Carlo error, overall and per selected model;
  the distribution of each budget entry in the pure-M2 case, with the derivation of any entry whose
  distribution can be obtained in closed form.
- (c): R1 written out completely; a coverage table at 68% and 95% over $\mathcal C$, with Monte Carlo
  errors; the test outside $\mathcal C$.
- (d): the two intervals for the blinded data, and the comparison with (a).
- Computations that can fail: R0 on the data reproduced by a second, independent implementation
  (for example, closed-form linear least squares for M1 and M2 and a different optimiser for M3);
  the coverage simulation run first on a case whose answer is known exactly (for example, a single
  M2 fit to data drawn from an M2 curve, where the interval $Q_0 \pm$ its standard error must cover
  68.3% of the time) before it is used on R0 and R1.

## 5. Method constraints

- R1 is fixed from simulations alone, before it is applied to the data. If you change R1 after
  applying it, report both versions and both results.
- Do not try to identify the system or to undo the blinding.
- Bayesian methods are allowed, but their intervals are judged by frequentist coverage over
  $\mathcal C$, and no prior may be centred on a guessed value of $Q(0)$.
- Do not retrieve or consult the GitHub repository AndresMotta77/Introduccion_Fisica_Teorica.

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
