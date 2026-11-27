"""content.py -- the slides of the third version, in deck order. Called by build.py."""


def build_all(g):
    eq, fig, p, h3, label, div, col, row, card, indent, step, statement, table, slide = (
        g[k] for k in ["eq", "fig", "p", "h3", "label", "div", "col", "row", "card", "indent", "step",
                       "statement", "table", "slide"])
    INK, TEXT, MUTED, BLUE, ORANGE, ORANGE_D, CARD, RULE, BG = (
        g[k] for k in ["INK", "TEXT", "MUTED", "BLUE", "ORANGE", "ORANGE_D", "CARD", "RULE", "BG"])
    SERIF, SANS = g["SERIF"], g["SANS"]

    # ------------------------------------------------------------------ 1 cover
    g["SECTIONS"]["s1"] = {"description": "The problem and the hydrogen atom as solved in the textbooks", "start": "cover"}
    g["SLIDES"].append(("cover", f"""<section id="cover" data-transition="fade" style="background:{INK};color:{BG};font-family:{SANS};padding:128px;display:flex;flex-direction:column;justify-content:space-between">
<p style="font-size:24px;font-weight:600;letter-spacing:3px;text-transform:uppercase;color:{ORANGE}">Research proposal · Project 04</p>
<div style="display:flex;flex-direction:column;gap:32px">
<h1 style="font-family:{SERIF};font-size:92px;font-weight:600;line-height:1.08;color:{BG}">The hydrogen ground state from imaginary-time path integrals</h1>
<p style="font-size:34px;line-height:1.35;color:#B9C4D6">Path-integral project guide · Universidad Nacional de Colombia, Bogotá · October 2026</p>
</div>
<p style="font-size:24px;color:#8F9BB3">Prepared by Claude in the role of principal investigator, for Felipe Ospina</p>
<aside>This talk introduces Project 04 of the path-integral project guide: computing the ground-state energy of hydrogen from an imaginary-time path integral. We start from the hydrogen atom as it is solved in the usual textbooks and look closely at the point r = 0. Then we introduce the propagator, the path integral and imaginary time, show how the path integral is divided into slices and sampled with quantum Monte Carlo, and see why the simplest division fails at the nucleus. The central reading, Kole and De Raedt, gives a way around it. We finish with goals sized for one semester.</aside>
</section>
"""))

    # ------------------------------------------------------------------ 2 problem
    def three(title, text):
        return card(h3(title), p(text, 24), gap=10, pad=30, extra=";flex:1")
    slide("problem", "The problem", "What Project 04 asks",
          div(f'<p style="font-family:{SERIF};font-size:40px;line-height:1.32;color:{INK}">Can the ground-state energy of V(r) = −1/r be extracted from a path-integral representation without confusing an executable calculation with a valid probabilistic measure? The primitive finite-step discretisation contains, near the origin, a factor exp(Δτ/r) whose local radial integral diverges.</p>',
              style=f"border-left:6px solid {ORANGE};padding:6px 0px 6px 36px") + "\n" +
          row(three("Result", "E(1s) with an error budget, from one controlled treatment of the singularity."),
              three("Method", "The guide allows guided diffusion Monte Carlo or a Coulomb effective action. We take the effective action of Kole and De Raedt."),
              three("Checks", "An independent solution of the radial equation, and the radial distribution with the measure 4πr² dr."),
              gap=28),
          """This is the problem statement from the course guide, translated from the Spanish. The deliverable is the 1s energy with an error budget, obtained with a controlled treatment of the Coulomb singularity and compared with an independent solution of the radial equation. The guide allows either guided diffusion Monte Carlo or a Coulomb effective action; we choose the effective action of Kole and De Raedt, the central reading. The guide also asks that the radial distribution be plotted with the measure 4 pi r squared dr, and that an energy that agrees with the exact one is not taken as proof that the distribution was sampled correctly.""",
          gap=40)

    # ------------------------------------------------------------------ 3 radial equation
    slide("radial", "Hydrogen in the textbooks", "The radial equation",
          row(col(p("Nonrelativistic, point nucleus, no spin. The potential is central, so H commutes with L² and with each component of L.", 26),
                  gap=8, extra=";flex:1"),
              eq("H", 0.9), gap=48, align="center") + "\n" +
          step("1", "Separate the angles", indent(eq("sep", 0.9), eq("radial", 0.9), pad=0, gap=8),
               p("The condition u(0) = 0: otherwise ψ ∝ 1/r near the origin, and ∇²(1/r) = −4πδ³(r) is not a solution.", 24, MUTED)) + "\n" +
          step("2", "Atomic units, ħ = μ = e = 1, and a bound state, E &lt; 0",
               row(eq("radial-au", 0.9), p("then, dividing by κ²,", 24, MUTED), gap=28, align="center"),
               eq("radial-rho", 0.9), gap=8),
          """All three textbooks solve the atom the same way: Zettili section 6.3.5, Shankar chapter 13, Sakurai and Napolitano section 3.7. The two-body problem reduces to the relative coordinate with the reduced mass mu. Because the potential is central, the angular part is a spherical harmonic and the radial function u = rR obeys a one-dimensional equation with an effective potential. The boundary condition u(0) = 0 is not optional: a nonzero u(0) would make psi behave like 1 over r, and the Laplacian of 1 over r is a delta function, so the equation would fail at the origin. In atomic units, with kappa the square root of minus 2E and rho = kappa r, the equation depends on a single number rho_0 = 2 over kappa. Finding the allowed energies means finding the allowed rho_0.""",
          gap=20, sub="Zettili §6.3.5 · Shankar ch. 13 · Sakurai and Napolitano §3.7", section=None)

    # ------------------------------------------------------------------ 4 asymptotics and v equation
    slide("asymptotics", "Hydrogen in the textbooks", "Factoring out the behaviour at the ends",
          step("3", "Behaviour at the ends", eq("ends")) + "\n" +
          step("4", "Substitute u = f v", eq("f-def", 0.9), eq("u-pp", 0.9),
               p("Set this equal to [1 − ρ₀/ρ + ℓ(ℓ+1)/ρ²] f v. The terms 1 and ℓ(ℓ+1)/ρ² cancel against f″/f:", 24, MUTED),
               eq("v-mid", 0.9),
               p("Multiplying by ρ:", 24, MUTED),
               eq("v-eq", 0.95), gap=10),
          """Near the origin the centrifugal term dominates and u behaves like rho to the l plus 1; the other solution, rho to the minus l, violates u(0) = 0. Far away the equation becomes u'' = u, and only the decaying exponential is normalisable. So we write u as the product of f = rho^(l+1) e^(-rho) and an unknown function v. The derivatives of f are written out on the slide. Substituting, the constant term and the centrifugal term of the equation are exactly cancelled by the corresponding terms in f''/f, which is the reason for choosing this f. What remains, multiplied by rho, is Laguerre's equation for v. Every step here is checked symbolically in check 10 of the repository.""",
          gap=28)

    # ------------------------------------------------------------------ 5 series
    slide("series", "Hydrogen in the textbooks", "The series must stop, and that fixes the energy",
          step("5", "Power series", row(eq("series", 0.9), p("and collect each power of ρ:", 24, MUTED), gap=32, align="center"),
               eq("series-terms", 0.88), eq("recursion", 0.9), gap=10) + "\n" +
          step("6", "If it does not stop, u is not normalisable", eq("ratio", 0.88),
               p("Then u ∼ ρ^(ℓ+1) e^(+ρ). The series must stop at some j = nᵣ.", 24, MUTED)) + "\n" +
          card(eq("quantise", 0.95), pad=18, extra=";align-items:center"),
          """Putting the power series into Laguerre's equation and collecting each power of rho gives a two-term recursion; the three contributions that make it up are written out in the middle line. For large j the ratio of successive coefficients goes like 2 over j, which is the ratio for the series of e to the 2 rho. If the series did not stop, v would grow like e^(2 rho) and u like e^(+rho): not normalisable. So the series must terminate, which happens when rho_0 equals 2 times an integer n = n_r + l + 1. Since rho_0 = 2 over kappa, kappa = 1 over n and E = -kappa squared over 2 = -1 over 2 n squared hartree. This is the whole quantisation, and it comes entirely from the behaviour at infinity.""",
          gap=18)

    # ------------------------------------------------------------------ 6 results
    slide("results", "Hydrogen in the textbooks", "Results",
          row(col(label("Spectrum"), eq("En", 0.82), eq("qn", 0.82),
                  label("Eigenfunctions (atomic units)"), eq("Rnl", 0.82),
                  label("Expectation values"), eq("expect", 0.8),
                  gap=12, extra=";flex:1"),
              col(card(fig("radial-probability.png", 600, 402, "Radial probability densities r squared R squared for 1s, 2s and 2p; the 1s curve peaks at r = a0"), pad=16),
                  p("Radial probability r²|R|². The 1s curve, 4r² e^(−2r), is the one the project must reproduce.", 24, MUTED),
                  gap=12, extra=";width:640px"),
              gap=40) + "\n" +
          p("Against experiment (Shankar §13.3): the reduced mass shifts E(n) by the electron-to-proton mass ratio, about 5 × 10⁻⁴; fine structure is of order α² ≈ 5 × 10⁻⁵. The project uses an infinitely heavy nucleus: E(1) = −13.606 eV (−13.598 eV with μ).", 24, MUTED),
          """The results the project uses as its reference. The energies depend only on n, with degeneracy n squared, larger than rotational symmetry alone explains; that extra degeneracy comes from the Runge-Lenz vector, next slide. The three lowest radial functions are written out; the 1s function 2 e^(-r) is the one the path integral must reproduce, and its radial probability 4 r squared e^(-2r) is the curve the project's histogram is compared with. Expectation values follow from the Laguerre functions; the virial theorem gives the potential energy as twice the total. Against experiment, the reduced-mass correction is about five parts in ten thousand and fine structure about five parts in a hundred thousand. Since the reference is computed with the same model, an infinitely heavy nucleus, neither matters here.""",
          gap=24)

    # ------------------------------------------------------------------ 7 other routes
    def route(title, *children):
        return card(h3(title), *children, gap=16, pad=36, extra=";flex:1")
    slide("routes", "Hydrogen in the textbooks", "Other routes to the same spectrum",
          row(route("Algebraic", eq("runge-lenz", 0.8),
                    p("is conserved. With L it generates an SO(4) symmetry that fixes E(n) and the n² degeneracy without solving a differential equation (Pauli, 1926; Shankar §13.2; Sakurai §4.1).", 24)),
              route("Numerical", p("Finite differences for u(r) with u(0) = 0. Our reference solver gives E(1s) to 4 × 10⁻¹⁰ hartree, and E(2s), ⟨r⟩ and P(r) to similar accuracy.", 24),
                    p("This is the independent check the guide asks for.", 24, MUTED)),
              route("Path integral", p("Duru and Kleinert (1979): with a new time variable, dt = r ds, and r = |u|², the Coulomb problem at fixed energy becomes a four-dimensional oscillator.", 24),
                    p("Exact, but at fixed energy: it is not a sampling method for E(1s).", 24, MUTED)),
              gap=28) + "\n" + statement("All of them give the same spectrum, E(n) = −1/(2n²) hartree with degeneracy n². The path-integral calculation has to reproduce the lowest of these numbers.", BLUE),
          """Three other ways to get the same spectrum. Pauli solved hydrogen algebraically in 1926, before the Schrödinger equation was in use, with the conserved Runge-Lenz vector; together with angular momentum it generates SO(4), and that symmetry fixes both the energies and their n squared degeneracy. Numerically, a finite-difference solution of the radial equation is the independent reference the guide requires; ours is already written and reaches E(1s) to a few parts in ten to the ten. Finally, the hydrogen path integral itself was solved exactly by Duru and Kleinert in 1979 with a change of time and of coordinates that turns it into an oscillator in four dimensions. That solution is for fixed energy, so it does not give a sampling method, but it shows the path integral of hydrogen exists and can be done.""",
          gap=40)

    # ------------------------------------------------------------------ 8 r = 0 integrable
    slide("rzero-integrable", "The point r = 0", "The potential is singular; the integrals are not",
          statement("The potential V = −e²/r goes to −∞ at the nucleus. Classically a particle with ℓ = 0 can fall to r = 0, its kinetic energy growing without limit. In the Schrödinger equation nothing of the kind happens, for three reasons.", ORANGE) + "\n" +
          step("1", "The singularity is integrable", eq("V-exp"),
               p("The volume element r² dr outweighs 1/r: the integrand vanishes at the nucleus. For 1s in atomic units,", 24, MUTED),
               eq("V-1s")) + "\n" +
          row(*[card(p(t, 24, (INK if i == 0 else MUTED), (";font-weight:600" if i == 0 else "")), pad=22, extra=";flex:1", top=(ORANGE if i == 0 else None))
                for i, t in enumerate(["1. The singularity is integrable (this slide)", "2. The wave function adapts: the cusp", "3. The kinetic energy bounds H from below"])], gap=20),
          """The question for the rest of the talk is what happens at r = 0, so it is worth seeing why the Schrödinger treatment has no trouble there. Classically, a particle with zero angular momentum in an attractive 1 over r potential can fall onto the centre. Quantum mechanically there are three separate reasons this does not happen, and they will matter later because the time-sliced path integral loses the third one. The first is simply that the singularity is integrable in three dimensions: the volume element r squared dr beats 1 over r, so the expectation value of the potential is finite. For the ground state it is minus one hartree, twice the energy, as the virial theorem says.""",
          gap=36, section="The point r = 0: why the Coulomb singularity is harmless in the Schrödinger equation")

    # ------------------------------------------------------------------ 9 cusp
    slide("cusp", "The point r = 0", "The wave function adapts: the cusp",
          step("2", "Expand near the nucleus (ℓ = 0, atomic units)",
               row(p("The radial equation is", 24, MUTED), eq("cusp-eq"), gap=24, align="center"),
               eq("cusp-exp"),
               p("The constant terms must agree:", 24, MUTED),
               eq("cusp-res"),
               p("The −1/r of the potential is cancelled by a −1/r from the kinetic term:", 24, MUTED),
               eq("cusp-local")) + "\n" +
          p("This is Kato's cusp condition (1957). It keeps Hψ/ψ finite at the nucleus, and it will reappear as a requirement on the trial function in diffusion Monte Carlo.", 26),
          """The second reason: the wave function adjusts to the singularity. Write u near the origin as r plus c_2 r squared and put it into the radial equation. The left side starts with the constant 2 c_2; the right side starts with minus 2, from the minus 2 over r term multiplying r. Equating them gives c_2 = -1, so R = u over r starts as 1 - r, that is, R'(0) over R(0) = -1 over a_0. This kink at the origin is the cusp. Its effect shows in the last line: the kinetic term contributes plus 1 over r near the nucleus, which exactly cancels the minus 1 over r of the potential, so H psi over psi, the local energy, stays finite. Any trial function used later must have this cusp, or the local energy diverges at the nucleus.""",
          gap=28)

    # ------------------------------------------------------------------ 10 uncertainty estimate
    slide("uncertainty", "The point r = 0", "The kinetic energy keeps the electron away",
          row(step("3", "The energy is bounded below",
                   p("Confining the electron within a distance r gives it a momentum of order ħ/r, so", 24, MUTED),
                   indent(eq("E-r"), eq("dE-dr"), eq("E-a0"), pad=0, gap=18),
                   p("Moving closer costs more kinetic energy than it gains in potential energy.", 26)),
              col(card(fig("kinetic-vs-potential.png", 640, 428, "Kinetic estimate 1/2r squared, potential -1/r and their sum, with a minimum at r = a0 and E = -1/2 hartree"), pad=16),
                  gap=12, extra=";width:680px"),
              gap=48),
          """The third reason is the one that matters for the path integral. Squeezing the electron into a region of size r costs kinetic energy of order h-bar squared over 2 mu r squared, which grows faster than the potential energy minus e squared over r falls. The sum has a minimum at r = a_0, the Bohr radius, with energy minus e squared over 2 a_0, which is exactly the ground-state energy; the estimate is lucky to be exact, but its form is the point. As r goes to zero the kinetic term wins. The next slide makes this rigorous.""",
          gap=32)

    # ------------------------------------------------------------------ 11 Hardy
    slide("hardy", "The point r = 0", "The rigorous version: H ≥ −2 hartree",
          col(p("Hardy's inequality in three dimensions bounds the kinetic energy by ⟨1/r²⟩:", 26), indent(eq("hardy", 0.95)),
              p("A completed square bounds 1/r by 1/r² plus a constant:", 26), indent(eq("square", 0.95)),
              p("Together:", 26), indent(eq("H-bound", 0.95)), gap=8) + "\n" +
          card(h3("What this means for the path integral"),
               p("The protection comes from the kinetic energy. In the time-sliced path integral the kinetic energy enters only through Gaussian springs between neighbouring beads, and a bead can sit at the nucleus at a bounded spring cost. That is why the divergence of the primitive weight appears.", 26),
               top=ORANGE, pad=30, gap=10),
          """Hardy's inequality says that the integral of the squared gradient of psi is at least one quarter of the integral of psi squared over r squared, in three dimensions; with T equal to one half the squared gradient, the kinetic energy is at least one eighth of the expectation of 1 over r squared. The completed square shows that 1 over r never exceeds 1 over 8 r squared plus 2. Subtracting, the 1 over r squared terms cancel and the energy is at least minus 2 hartree for every normalisable state. The true bound is minus one half, but any finite bound is enough: the Hamiltonian is bounded below. Keep in mind where the bound came from, the kinetic energy, because in the sliced path integral the kinetic energy appears only as springs between beads, and those springs cannot stop a single bead from sitting on the nucleus.""",
          gap=20)

    # ------------------------------------------------------------------ 12 propagator
    def pc(title, text, key, scale=0.9):
        return card(row(h3(title, 26), p(text, 24, MUTED, ";flex:1"), gap=16, align="baseline"), eq(key, scale), gap=8, pad=22, extra=";flex:1")
    slide("propagator", "Propagator and path integral", "The propagator",
          card(row(p("Definition", 26, BLUE, ";font-weight:600"), eq("K-def"), gap=40, align="center"), pad=20, extra=";align-items:center") + "\n" +
          row(pc("Evolution", "the amplitude to go from one point to the other", "K-evolve"),
              pc("Composition", "a complete set of positions at an intermediate time", "K-compose", 0.9),
              gap=24) + "\n" +
          row(pc("Spectral form", "knowing K is knowing the spectrum", "K-spectral"),
              pc("Free particle", "one dimension; every slice is built from it", "K-free"),
              gap=24),
          """The propagator is the matrix element of the time-evolution operator between position states. It is the amplitude for a particle at x_a at time t_a to be found at x_b at t_b, and it evolves any wave function by an integral. Two properties carry the whole construction: composition, which follows from inserting a complete set of positions at an intermediate time, and the spectral form, which follows from inserting the energy eigenstates, so that knowing the propagator is the same as knowing the spectrum. The free-particle propagator, a Gaussian in the distance travelled, is what each short slice will be built from. References: Sakurai and Napolitano section 2.6 and Shankar chapter 8.""",
          gap=20, section="From the propagator to the imaginary-time path integral", sub="Sakurai and Napolitano §2.6 · Shankar ch. 8")

    # ------------------------------------------------------------------ 13 slicing
    slide("slicing", "Propagator and path integral", "From the propagator to the path integral",
          step("1", "Divide the time (exact for every N)", eq("slice-time", 1.0)) + "\n" +
          step("2", "Approximate each short step",
               row(eq("trotter1"), p("the error comes from [T, V]. Since V acts on |xₖ⟩ by multiplication,", 24, MUTED), gap=28, align="center"),
               eq("short-time", 1.0)) + "\n" +
          step("3", "Collect the errors",
               row(eq("error-count"), p("For a smooth, bounded V this is the Trotter product formula.", 24, MUTED), gap=28, align="center")),
          """The construction has three steps. First, apply the composition rule N minus 1 times: the propagator over time t becomes an integral over N minus 1 intermediate positions of a product of N short-time propagators. Nothing is approximated yet. Second, for a short step epsilon, split the exponential of T plus V into a kinetic and a potential exponential; the error is of order epsilon squared and comes from the commutator of T and V. The potential factor acting on a position state is just a number, so each short-time propagator becomes the free propagator times a phase from the potential at one point. Third, there are N steps, each wrong by order epsilon squared, so the total error is of order epsilon and vanishes as N grows. For smooth bounded potentials this is the Trotter product formula; for the Coulomb potential this step is exactly what will need care.""",
          gap=30)

    # ------------------------------------------------------------------ 14 Feynman
    def note(title, text):
        return card(h3(title, 26), p(text, 24), gap=8, pad=26, extra=";flex:1")
    slide("feynman", "Propagator and path integral", "Feynman's path integral",
          p("Multiply the N short-time factors. The exponents add:", 26) + "\n" + indent(eq("feyn-limit", 0.9)) + "\n" +
          p("and the sum in the exponent is a Riemann sum for the classical action:", 26) + "\n" + indent(eq("riemann", 0.9)) + "\n" +
          row(card(eq("path-integral", 1.15), pad=28, extra=";align-items:center;justify-content:center", top=BLUE),
              note("Every path counts", "Each path contributes a phase e^(iS/ħ); when S ≫ ħ the phases cancel except near the classical path."),
              note("Not yet samplable", "The weights are complex phases of modulus one, so they cannot be read as probabilities."),
              gap=24) + "\n" +
          p("Shankar §8.5 recovers the Schrödinger equation from the short-time formula, assuming V varies little over the width √(ħε/m) of the free kernel. Near a Coulomb singularity that assumption fails.", 24, MUTED),
          """Multiplying the N short-time factors, the prefactors give the power N over 2 and the exponents add. The sum in the exponent is epsilon times the Lagrangian evaluated along the broken-line path through the intermediate points, which tends to the classical action. Feynman's path integral is the formal limit: a sum over all paths from x_a to x_b, each weighted by e^(iS/h-bar). Two remarks. Shankar section 8.5 recovers the Schrödinger equation from the short-time formula, assuming V varies little over the width of the free kernel, the square root of h-bar epsilon over m; near a Coulomb singularity that assumption fails. And the weights are phases, not probabilities, so this integral cannot be sampled by Monte Carlo. Imaginary time removes that obstacle.""",
          gap=20)

    # ------------------------------------------------------------------ 15 imaginary time
    slide("imaginary-time", "Propagator and path integral", "Imaginary time",
          step("1", "Wick rotation", eq("wick-sub", 0.9), eq("wick", 0.9),
               p("Kinetic and potential energy now enter with the same sign: this is the Euclidean action.", 24, MUTED)) + "\n" +
          step("2", "The density matrix: the imaginary-time propagator", eq("rho-def", 0.9),
               row(p("Free kernel in three dimensions:", 24, MUTED), eq("rho-free", 0.9), gap=24, align="center")) + "\n" +
          statement("Every path now has a positive real weight, so the weights can be read as a probability over paths, and Monte Carlo becomes possible.", BLUE),
          """Substitute t = -i tau. The time element picks up a factor -i and the velocity a factor i, so the squared velocity changes sign. Multiplying through, the phase i S over h-bar becomes minus the Euclidean action over h-bar, in which kinetic and potential energy are added rather than subtracted. The same construction now gives the density matrix, the matrix element of e^(-beta H), as an integral over paths of imaginary duration h-bar beta with real, positive weights. That positivity is the whole reason for the rotation: a positive weight, if it is also normalisable, is a probability, and probabilities can be sampled. The free kernel becomes a real Gaussian, the heat kernel.""",
          gap=26)

    # ------------------------------------------------------------------ 16 projection
    slide("projection", "Propagator and path integral", "What the imaginary-time propagator gives",
          p("Spectral form (for hydrogen the sum includes the continuum):", 26) + "\n" + indent(eq("rho-spectral", 0.88)) + "\n" +
          row(card(h3("Closed paths: the partition function", 26), eq("Z", 0.82),
                   p("For an isolated atom Z diverges; closed paths need a box.", 24, MUTED), gap=10, pad=26, extra=";width:560px"),
              card(h3("Open paths, with a trial function at both ends", 26), eq("open-1", 0.8), eq("open-2", 0.8),
                   p("This is the form the project uses.", 24, MUTED), gap=10, pad=26, extra=";flex:1"),
              gap=24),
          """Expanding in eigenstates, the density matrix is a sum of exponentials e^(-beta E_n). Factor out the ground-state term: every other term decays relative to it at the rate E_n - E_0, so at long imaginary times only the ground state survives. There are two ways to use this. Closing the paths and integrating gives the partition function, but for an isolated hydrogen atom it diverges, because the bound states alone contribute n squared e^(beta over 2 n squared) for every n. The project instead uses open paths with a trial function at both ends: the overlap is a sum of exponentials, minus the log over beta tends to E_0, and the corrections vanish exponentially in beta times the gap. From here on, atomic units.""",
          gap=22)

    # ------------------------------------------------------------------ 17 division
    def dstep(num, title, text):
        return card(row(f'<p style="font-size:24px;font-weight:600;color:{CARD};background:{BLUE};border-radius:22px;padding:4px 15px">{num}</p>',
                        col(h3(title, 28), p(text, 24), gap=6, extra=";flex:1"), gap=20), pad=22, extra=";flex:1")
    slide("division", "Dividing and sampling", "How the path integral is divided",
          card(fig("time-slicing-chain.png", 1080, 429, "An open chain of beads at imaginary times tau 0 to tau 6 joined by springs, with the trial function at both ends; one bead close to the nucleus line carries an unbounded potential factor"), pad=20, extra=";align-items:center") + "\n" +
          row(dstep("1", "In time (exact)", "N short slices of length Δτ = τ/N, integrated over the N − 1 intermediate beads."),
              dstep("2", "Within each slice (approximate)", "A kinetic factor, the spring between neighbours, and a potential factor on the beads."),
              gap=24),
          """This is the picture to keep in mind. Imaginary time runs to the right and is cut into N slices of length delta tau; the position at the end of each slice is an integration variable, drawn as a bead. The path integral is divided twice. First in time, which is exact: the propagator for tau is the product of N short-slice propagators. Second within each slice, which is approximate: each short propagator is split into a kinetic factor, the free Gaussian, drawn as a spring between neighbouring beads, and a potential factor sitting on the beads. The chain is open, with the trial function at its ends; for the partition function it would close into a ring. The orange bead is the problem: with V = -1/r its factor e^(delta tau over r) is unbounded as the bead approaches the nucleus.""",
          gap=22, section="How the path integral is divided and sampled with quantum Monte Carlo")

    # ------------------------------------------------------------------ 18 discretised
    slide("discretised", "Dividing and sampling", "The discretised path integral",
          step("1", "Divide the time (exact)", eq("step-time", 0.85)) + "\n" +
          step("2", "Divide each slice (approximate)",
               row(eq("step-split", 0.85), p("error from [T,[T,V]] and [V,[T,V]]", 24, MUTED), gap=28, align="center"),
               eq("rho-P", 0.85), gap=8) + "\n" +
          step("3", "The weight of a chain: springs plus potential",
               eq("S-N", 0.85), eq("S-E", 0.85), gap=8),
          """The two divisions in formulas, now in atomic units. The first is exact: insert N minus 1 complete sets of positions. The second uses the symmetric splitting, half the potential on each side of the kinetic factor, whose error is third order in delta tau and comes from double commutators. Between position states it gives the primitive weight: the free Gaussian, which is the spring, times the potential at the two beads with weight one half each. Multiplying N such factors, each interior bead gets its full potential and each end bead half, and the weight of a chain is e^(-S_N) with the discrete action on the slide. As delta tau goes to zero, S_N is a Riemann sum for the Euclidean action.""",
          gap=20)

    # ------------------------------------------------------------------ 19 QMC
    slide("qmc", "Dividing and sampling", "Quantum Monte Carlo: sampling the paths",
          p("A chain has 3(N + 1) coordinates: with N = 100 slices, 303. A grid with 10 points per axis would need 10³⁰³ evaluations. Instead, read a positive, normalisable weight as a probability over chains:", 26) + "\n" +
          indent(eq("P-chain", 0.9)) + "\n" +
          p("and estimate averages from M sampled chains, with an error that does not depend on the dimension:", 26) + "\n" +
          indent(eq("mc-average", 0.9)) + "\n" +
          row(card(h3("Energy", 26), eq("local-energy", 0.8), p("local energy at the end bead", 24, MUTED), gap=8, pad=24, extra=";flex:1"),
              card(h3("Radial distribution", 26), p("Histogram of the middle bead, distributed as |φ₀|², plotted with 4πr² dr.", 24), gap=8, pad=24, extra=";flex:1"),
              card(h3("Errors", 26), p("Statistical: block averages. Systematic: Δτ and the projection time τ.", 24), gap=8, pad=24, extra=";flex:1"),
              gap=20),
          """Why Monte Carlo: the integral over a chain has three coordinates per bead, hundreds of dimensions, and no grid can cover that. But if the weight is positive and normalisable, dividing by its integral gives a probability density over chains, with the trial function at the ends. Averages then become sample means over chains drawn from that density, and the statistical error falls as one over the square root of the number of effectively independent samples, whatever the dimension. Successive chains are correlated, so the effective number is smaller than the number of chains. Two quantities are measured: the energy, from the local energy at an end bead, and the radial distribution, from the middle bead, which is distributed as the ground state squared and must be plotted with the 4 pi r squared measure. Everything rests on P being a normalisable probability. For the primitive Coulomb weight it is not.""",
          gap=18)

    # ------------------------------------------------------------------ 20 PIMC
    slide("pimc", "Dividing and sampling", "Path-integral Monte Carlo: the Metropolis algorithm",
          row(col(step("1", "Propose", eq("pimc-move", 0.85), p("for one bead k; δ is tuned so that about half the moves are accepted.", 24, MUTED)),
                  step("2", "Compute the change of the action", eq("pimc-dS", 0.8),
                       p("Only the two springs of bead k and its potential change. An end bead has one spring, and the logarithm of the trial function enters.", 24, MUTED)),
                  step("3", "Accept or keep", row(eq("pimc-accept", 0.85), p("then sweep over all beads; discard the first sweeps.", 24, MUTED), gap=24, align="center")),
                  gap=24, extra=";flex:1"),
              card(h3("With the primitive Coulomb weight", 26),
                   p("Moving a bead to a distance r from the nucleus gives", 24), eq("collapse", 0.85),
                   p("Such moves are always accepted, and the chain collapses onto the nucleus (Kole and De Raedt, 2001).", 24),
                   p("Detailed balance makes the chains distributed as P; moving many beads at once (staging, bisection) reduces the correlation between chains (Ceperley, 1995).", 24, MUTED),
                   gap=12, pad=28, top=ORANGE, extra=";width:520px"),
              gap=40),
          """The standard way to sample chains is Metropolis. Pick a bead, move it by a random amount, and compute the change in the discrete action; only the two springs attached to that bead and its own potential change, which is why the update is cheap. Accept the move with probability the minimum of one and e^(-delta S). Detailed balance then guarantees that, after a burn-in, chains are distributed according to P. In practice one tunes the step to accept about half the moves and moves several beads together to decorrelate faster. With the primitive Coulomb weight there is a problem: moving a bead close to the nucleus lowers the action by about delta tau over r, without bound. Those moves are always accepted, and the chain collapses. This is the diagnosis in Kole and De Raedt.""",
          gap=28)

    # ------------------------------------------------------------------ 21 DMC
    slide("dmc", "Dividing and sampling", "Diffusion Monte Carlo",
          p("The same slicing, built one slice at a time by a population of walkers. Each walker is the current end of a chain. In each time step:", 26) + "\n" +
          row(col(step("1", "Move: the kinetic factor, with guidance", eq("dmc-move", 0.85), p("χ is a vector of standard normal numbers.", 24, MUTED)),
                  step("2", "Branch: the potential factor", eq("dmc-branch", 0.85), p("The walker is replaced by ⌊w + ξ⌋ copies, ξ uniform in [0, 1).", 24, MUTED)),
                  step("3", "Adjust the reference energy to keep the population stable"),
                  gap=22, extra=";flex:1"),
              card(p("After many steps the walkers are distributed as the trial function times φ₀, and the average local energy over the walkers is E₀, exact as Δτ → 0.", 24),
                   p("The local energy is bounded at the nucleus only if the trial function has the cusp; otherwise the branching factor has no finite mean.", 24),
                   p("Other averages are mixed:", 24), eq("dmc-mixed", 0.85),
                   gap=14, pad=28, extra=";width:600px"),
              gap=40),
          """Diffusion Monte Carlo uses the same short-time splitting but builds the chain one slice at a time, with a population of walkers. Each step moves every walker by a Gaussian random step plus a drift toward where the trial function is large, which is the kinetic factor with importance sampling, and then replicates or removes it according to the local energy, which is the potential factor. A reference energy is adjusted to keep the population stable. In the long run the walkers are distributed as the product of the trial function and the ground state, and the average local energy is the ground-state energy. Two cautions from the guide: the trial function must have the cusp, or the local energy and the branching factor blow up at the nucleus, and averages of other quantities such as r are mixed, not ground-state, averages.""",
          gap=24)

    # ------------------------------------------------------------------ 22 comparison
    slide("comparison", "Where the models part", "The two models side by side",
          table(["", "Textbook treatment", "Path-integral treatment"],
                [["Basic object", "eigenvalue equation Hψ = Eψ", "propagator ⟨r| e^(−τH) |r′⟩"],
                 ["Method", "separation of variables, series", "slicing, splitting, Monte Carlo"],
                 ["Output", "all E(n) and wave functions, exactly", "E(1s) from long τ; the 1s distribution"],
                 ["Ground state chosen by", "the quantum numbers", "long imaginary time"],
                 ["Where r = 0 enters", "u(0) = 0 and the cusp", "the factor e^(Δτ/r) on each bead"],
                 ["The singularity is", "harmless: H ≥ −2 hartree", "decisive: the primitive weight is not integrable"],
                 ["Errors", "none within the model", "Δτ and τ (systematic), sampling (statistical)"],
                 ["Used for", "the exact reference", "many electrons, finite temperature"]],
                [24, 36, 40], size=28),
          """Same Hamiltonian, different objects. The textbook route solves the eigenvalue problem and gets everything exactly; the point r = 0 enters only through the boundary condition and the cusp, and causes no trouble, because the Hamiltonian is bounded below. The path-integral route computes the propagator, gets the ground state from long imaginary times, and has systematic and statistical errors to control. The singularity enters through a factor on each bead, and there it is decisive. The last row is the reason to do this at all: path-integral and diffusion Monte Carlo are what is used for many electrons or finite temperature, where there is no closed form, and hydrogen is the one case where their treatment of the Coulomb attraction can be checked exactly.""",
          gap=36, section="Where the two models part: the Coulomb singularity")

    # ------------------------------------------------------------------ 23 primitive divergence
    slide("primitive", "Where the models part", "The primitive weight is not integrable at the nucleus",
          row(col(p("With V = −1/r each bead carries e^(+Δτ/rₖ). Keep the other beads inside the unit ball:", 26),
                  indent(eq("spring-bound", 0.85)),
                  p("One bead within ε of the nucleus then contributes, using eˣ ≥ x³/6,", 26),
                  indent(eq("divergence", 0.85)),
                  p("for every N and every Δτ: more slices do not help. Kleinert calls it path collapse. The splitting error also diverges:", 26),
                  indent(eq("commutator", 0.85)),
                  gap=12, extra=";flex:1"),
              col(card(fig("primitive-plateau.png", 600, 401, "log10 of the integral of r squared e^(dtau/r) from delta to 1 against the inner cutoff delta, for dtau = 0.2, 0.1 and 0.05: flat, then rising steeply"), pad=16),
                  p("With an inner cutoff δ the integral looks converged until δ ≈ Δτ/15, then grows by forty orders of magnitude.", 24, MUTED),
                  gap=12, extra=";width:640px"),
              gap=40),
          """Here is the failure. Put all beads except one inside the unit ball; then every spring is bounded below by a fixed positive number, so the springs cannot help. The remaining bead contributes the radial integral of r squared e^(delta tau over r) near the origin. Since e^x is at least x cubed over 6, the integrand is at least delta tau cubed over 6 r, and the integral of 1 over r diverges logarithmically. This holds for every number of slices and every slice length, so refining the slicing does not cure it. The commutator that controls the splitting error is |grad V| squared = 1 over r to the fourth, whose ground-state expectation is also infinite. The figure shows why this is easy to miss: with a small inner cutoff the integral looks perfectly converged, until the cutoff passes about delta tau over 15.""",
          gap=28)

    # ------------------------------------------------------------------ 24 exact finite
    slide("continuum", "Where the models part", "The exact propagator is finite",
          row(col(step("1", "Feynman–Kac: an average over Brownian paths Bₛ started at r", eq("feynman-kac", 0.85)),
                  step("2", "Time near the nucleus is short", eq("gauss-avg", 0.8),
                       p("for y Gaussian with mean x and variance s per axis.", 24, MUTED)),
                  step("3", "Khasminskii's lemma", eq("khasminskii", 0.78),
                       p("Applied to U = 1/r on short intervals and chained, the amplitude is finite.", 24, MUTED)),
                  gap=22, extra=";flex:1"),
              card(h3("What the discretisation changes", 26),
                   p("The primitive weight replaces the time integral by a sum over the beads:", 24),
                   eq("discretised-sum", 0.8),
                   p("Path by path the sum converges to the integral, but its mean is infinite for every N. Runs of practical length rarely meet the large values, so the output looks normal.", 24),
                   gap=12, pad=28, top=ORANGE, extra=";width:500px"),
              gap=36),
          """The exact propagator is fine; the problem is the discretisation. The Feynman-Kac formula writes the imaginary-time amplitude as an average over Brownian paths of the exponential of the time integral of 1 over |B_s|. The Gaussian average of 1 over |y| is an error function divided by |x|, bounded by the square root of 2 over pi s, so the expected time-integral of 1 over r over a short interval is small. Khasminskii's lemma turns a small expected integral into a bounded expected exponential, and chaining short intervals bounds the whole amplitude. The primitive weight replaces the time integral by a Riemann sum over the bead positions. Path by path the sum converges, but its mean is infinite for every N. A program that averages it is estimating an infinite mean, and because the large values are rare, short runs look normal.""",
          gap=24)

    # ------------------------------------------------------------------ 25 KDR method
    slide("kdr-method", "Central reading", "Kole and De Raedt (2001): the method",
          row(col(p("<b>Diagnosis.</b> With the Trotter–Suzuki weight the beads “end up very close to the origin” and importance sampling fails (their eq. 6).", 26),
                  p("<b>Construction.</b> Keep the slices and the springs; change the potential factor. The exact slice is an average over free paths (Brownian bridges) Xᵤ from r to r′:", 26),
                  indent(eq("exact-slice", 0.85)),
                  row(p("Jensen's inequality", 26), eq("jensen", 0.85), p("gives (their eq. 14)", 26), gap=20, align="center"),
                  indent(eq("kdr-bound", 0.85)),
                  p("Replacing the bridge average by the trapezoidal rule at the two beads gives back the symmetric Trotter weight.", 24, MUTED),
                  gap=14, extra=";flex:1"),
              col(card(fig("bridge-average.png", 600, 437, "Free Brownian bridges across one slice from bead r to bead r-prime, with the band of plus or minus two standard deviations; the primitive weight uses V at the two beads only, the Jensen weight averages V over the band"), pad=16),
                  p("The primitive weight uses V only at the two beads; the Jensen weight averages V over all free paths between them.", 24, MUTED),
                  gap=12, extra=";width:640px"),
              gap=40),
          """Kole and De Raedt, Physical Review E 64, 016704, 2001, arXiv physics/0102015, is the central reading. They start from the same diagnosis: with the Trotter-Suzuki weight the beads end up at the origin and the sampling fails. Their fix keeps everything except the potential factor. The exact short-slice propagator is the free propagator times the average, over Brownian bridges from r to r-prime, of the exponential of minus the integrated potential. Jensen's inequality, the average of an exponential is at least the exponential of the average, gives a lower bound in which the potential is averaged over the bridges instead of evaluated at the beads. If that average is approximated by the trapezoidal rule using only the two endpoints, the primitive weight comes back, which shows exactly what the primitive weight throws away.""",
          gap=28, section="The method of Kole and De Raedt (2001)",
          sub="Phys. Rev. E 64, 016704 · arXiv:physics/0102015")

    # ------------------------------------------------------------------ 26 KDR oscillator
    slide("kdr-oscillator", "Central reading", "Kole and De Raedt: the harmonic-oscillator test",
          row(col(p("For V = x²/2 (one dimension, ħ = M = ω = 1) the bridge at time u is Gaussian:", 26),
                  indent(eq("bridge-moments", 0.9)),
                  p("so", 26), indent(eq("bridge-integrals", 0.9)),
                  p("and the slice exponent is", 26), indent(eq("osc-exponent", 0.95)),
                  p("The first part is the average of V along the straight line between the beads; τ/2 comes from the spread of the paths.", 24, MUTED),
                  gap=12, extra=";flex:1"),
              col(table(["β", "m", "Primitive", "Exact", "Jensen"],
                        [["1", "1", "1.00000", "1.08198", "1.16667"], ["1", "100", "1.08197", "1.08198", "1.08199"],
                         ["10", "1", "0.10000", "0.50005", "1.76667"], ["10", "100", "0.49942", "0.50005", "0.50064"]],
                        [12, 14, 25, 24, 25], size=26, align=["left", "left", "right", "right", "right"]),
                  p("Energies from their Table I, reproduced to five decimals from our own derivation. The primitive energy lies below the exact value ½ coth(β/2) and the Jensen energy above it; both errors fall as 1/m².", 24, MUTED),
                  gap=16, extra=";width:700px"),
              gap=48),
          """The oscillator is the best way to understand the construction, and it is worth doing by hand. The bridge between two beads is Gaussian at each intermediate time, with its mean on the straight line between them and a variance u(tau - u)/tau that vanishes at the ends. The average of x squared is the mean squared plus the variance; integrating each over the slice gives the two results on the slide, and the slice exponent follows. Since everything is Gaussian, the ring of m beads can be integrated exactly. We did this independently and recovered all four rows of their Table I to five decimals. The two approximants bracket the exact energy with errors of opposite sign that both fall as one over m squared. For the oscillator both exist; for hydrogen only the Jensen one does.""",
          gap=28)

    # ------------------------------------------------------------------ 27 KDR Coulomb
    slide("kdr-coulomb", "Central reading", "Kole and De Raedt: the Coulomb slice",
          row(col(p("For V = −1/r the bridge average is the Gaussian average of the Feynman–Kac slide:", 26),
                  indent(eq("coulomb-slice", 0.8)),
                  p("At r = r′ = 0 the mean mᵤ vanishes and the integrand tends to −√(2/πσᵤ²), with σᵤ² = u(Δτ − u)/Δτ. Substitute", 26),
                  indent(eq("substitution", 0.72)),
                  indent(eq("sub-integral", 0.8)),
                  row(p("Divided by Δτ:", 26), eq("veff0", 0.8), gap=24, align="center"),
                  p("Since erf(a) ≤ 2a/√π, the integrand never exceeds its value at mᵤ = 0, so the slice exponent is at most √(2πΔτ) for every pair of beads.", 24, MUTED),
                  gap=12, extra=";flex:1"),
              col(card(fig("smeared-potential.png", 560, 375, "The averaged potential on the diagonal for dtau = 0.05, 0.2 and 0.5 compared with -1/r: it follows -1/r away from the nucleus and stays finite at r = 0"), pad=16),
                  p("The averaged potential on the diagonal r = r′. It follows −1/r away from the nucleus and stays bounded at r = 0.", 24, MUTED),
                  gap=12, extra=";width:600px"),
              gap=40),
          """For the Coulomb potential the bridge average at each intermediate time is the Gaussian average we met on the Feynman-Kac slide: an error function divided by the distance of the bridge mean from the nucleus. Integrating over the slice gives the effective potential. The worst case is both beads at the nucleus. Then the mean is zero, the integrand is minus the square root of 2 over pi sigma squared, and the substitution u = delta tau sine squared phi makes the integral elementary: it equals the square root of 2 pi delta tau. Dividing by delta tau, the averaged potential at the nucleus is minus the square root of 2 pi over delta tau, large but finite. Because the error-function bound holds for every mean, this is also the worst case for any pair of beads, so the weight is bounded and the path integral is finite.""",
          gap=28)

    # ------------------------------------------------------------------ 28 KDR results
    slide("kdr-results", "Central reading", "Kole and De Raedt: results and what is left open",
          row(col(table(["", "β", "m", "Energy (hartree)"],
                        [["Hydrogen", "20", "400", "−0.496 ± 0.004"], ["", "20", "800", "−0.503 ± 0.005"], ["", "40", "800", "−0.498 ± 0.006"],
                         ["Helium", "10", "400", "−2.84 ± 0.02"], ["", "10", "800", "−2.88 ± 0.02"], ["", "10", "1200", "−2.92 ± 0.03"]],
                        [30, 14, 16, 40], size=26, align=["left", "right", "right", "right"]),
                  p("From their paper; m is the number of slices and β/m the slice length. Exact hydrogen value −0.5; accurate nonrelativistic helium value −2.9037.", 24, MUTED),
                  gap=16, extra=";width:720px"),
              card(h3("Open points"),
                   f'<ul style="font-size:24px;line-height:1.4;color:{TEXT}">'
                   "<li>Errors of about 1 %: the dependence on the slice length β/m is not resolved.</li>"
                   "<li>The bound covers the free energy, not the energy estimator.</li>"
                   "<li>Finite β in unbounded space, where Z of an isolated atom diverges.</li>"
                   "<li>No radial distribution is reported.</li>"
                   "<li>The helium values change with m by more than twice their errors.</li>"
                   "<li>The arXiv version cites Duru and Kleinert as B84, 30; the published page is 185.</li></ul>",
                   gap=14, pad=32, top=ORANGE, extra=";flex:1"),
              gap=40) + "\n" +
          p("The project's hydrogen goals address the first and fourth points: three slice lengths with error bars, and the radial distribution.", 26),
          """Their hydrogen results agree with minus one half at the level of one per cent, and the helium results approach the accurate value from above as the number of slices grows. What they do not establish is as important for us as what they do. The dependence on the slice length is not resolved at this precision. The Jensen bound is a bound on the partition function, not on the energy estimator. They work at finite beta in unbounded space, where the partition function of an isolated atom diverges, so the meaning of the finite-beta numbers needs care. There is no radial distribution. The helium values drift with m by more than their error bars. And a small bibliographic point: the arXiv version gives the wrong page for Duru and Kleinert. Our goals target the first and fourth points.""",
          gap=28)

    # ------------------------------------------------------------------ 29 other approaches
    slide("others", "Context", "Other approaches",
          table(["Approach", "What changes", "Comment"],
                [["Exact pair density matrix", "The slice weight is the exact Coulomb propagator, computed and tabulated (Storer 1968, Pollock 1988)", "Exact for hydrogen at any Δτ; used in current path-integral studies of warm dense hydrogen"],
                 ["Guided diffusion Monte Carlo", "Walkers steered by the trial function; V enters only through the local energy", "Needs the cusp; otherwise the branching factor has no mean"],
                 ["Duru–Kleinert transformation", "Time dt = r ds; with r = |u|² the Coulomb problem at fixed E becomes a 4D oscillator", "Exact at fixed energy (Duru and Kleinert 1979); not a sampling method for E(1s)"],
                 ["Truncated potential", "V → −1/max(r, δ)", "Shifts the energy by (2/3)δ²; the limits Δτ → 0 and δ → 0 do not commute"]],
                [22, 40, 38], size=26),
          """Kole and De Raedt are not the only way around the singularity. The standard approach in production path-integral codes is the exact pair density matrix: compute the exact two-body Coulomb propagator for one slice and tabulate it, which makes hydrogen exact at any slice length. Guided diffusion Monte Carlo avoids the issue differently, since the potential enters only through the local energy, provided the trial function has the cusp. Duru and Kleinert solve the problem exactly at fixed energy. And truncating the potential at a small radius shifts the energy by two thirds delta squared, but the order of the limits matters. These are context for the project, not goals.""",
          gap=36, section="Other approaches and the plan for the semester")

    # ------------------------------------------------------------------ 30 goals
    def goal(num, title, text):
        return card(row(f'<p style="font-size:24px;font-weight:600;color:{CARD};background:{BLUE};border-radius:22px;padding:4px 15px">{num}</p>',
                        col(h3(title, 30), p(text, 26), gap=10, extra=";flex:1"), gap=20), pad=32, extra=";flex:1")
    slide("goals", "The proposal", "Goals for the semester",
          p("Planned for about four hours per student per week alongside other courses: roughly 190 team-hours over 16 weeks.", 26, MUTED) + "\n" +
          div(goal("1", "Reference values", "Solve the radial equation by finite differences; reproduce E(1s), E(2s), ⟨r⟩ and P(r) = 4r² e^(−2r)."),
              goal("2", "The problem", "Show in half a page, and with one plot, that the primitive bead integral diverges at the nucleus."),
              goal("3", "Test case", "Path-integral Monte Carlo for the harmonic oscillator with the primitive and the Kole–De Raedt weights; reproduce one row of their Table I."),
              goal("4", "Hydrogen", "The same code with the Kole–De Raedt weight: E(1s) within about 1 % at three values of Δτ, and the radial distribution compared with 4r² e^(−2r)."),
              style="display:grid;grid-template-columns:1fr 1fr;gap:24px") + "\n" +
          row(p("Optional, if time allows", 24, ORANGE_D, ";font-weight:600"),
              p("Extrapolation Δτ → 0 with more slice lengths · guided diffusion Monte Carlo as a second method · mixed and pure estimates of ⟨r⟩", 26, MUTED, ";flex:1"),
              gap=24, align="start"),
          """The goals are sized for a team that has other courses: about four hours per student per week, which over a sixteen-week semester is roughly 190 team-hours. Four goals are required. The first gives the reference numbers. The second is the guide's decisive test, done on paper and with one plot before any sampler is run. The third is the control case: the oscillator, where the exact answer is known and both weights can be compared, reproducing one row of Kole and De Raedt's Table I. The fourth is hydrogen itself with the Kole-De Raedt weight, at three slice lengths, aiming at one per cent, together with the radial distribution. The optional goals are started only if the plan is on schedule at week 12.""",
          gap=24, )

    # ------------------------------------------------------------------ 31 plan
    slide("plan", "The proposal", "Work plan",
          table(["Weeks", "Task", "Product", "Team hours"],
                [["1–3", "Textbook solution, radial solver; read Kole and De Raedt", "Reference values and P(r)", "30"],
                 ["4–5", "Divergence of the primitive weight; oscillator with the primitive weight", "Proof, plateau plot, first Monte Carlo code", "30"],
                 ["6", "First presentation", "The divergence and the oscillator control case", "10"],
                 ["7–9", "Kole–De Raedt weight for the oscillator; tabulate the Coulomb slice integral", "One row of Table I reproduced", "35"],
                 ["10–12", "Hydrogen at three values of Δτ, error bars by block averages", "E(1s) and P(r)", "45"],
                 ["13", "Second presentation", "Biases and the comparison with the radial solver", "10"],
                 ["14–16", "Article (10–12 pages), repository, interviews", "Article and code", "30"]],
                [10, 44, 34, 12], size=26, align=["left", "left", "left", "right"]) + "\n" +
          p("Each run takes minutes on a laptop. Weeks 10–12 leave room for exam periods in other courses; the optional goals are only started if week 12 is reached on schedule.", 24, MUTED),
          """The plan follows the guide's phases and its two presentations, in weeks 6 and 13. The first three weeks produce the reference values and the reading of the paper. Weeks 4 and 5 produce the divergence proof and a first Monte Carlo code on the oscillator with the primitive weight, which is the control case for the first presentation. Weeks 7 to 9 add the Kole-De Raedt weight, checked on the oscillator, and tabulate the Coulomb slice integral. Weeks 10 to 12, the largest block, are hydrogen at three slice lengths with error bars, deliberately placed where there is slack for exams. The second presentation covers biases and the comparison with the radial solver, as the guide asks, and the last weeks are for the article, the repository and the interviews.""",
          gap=32)

    # ------------------------------------------------------------------ 32 resources
    slide("resources", "The proposal", "Resources and expected results",
          row(card(h3("Resources"), f'<ul style="font-size:28px;line-height:1.5;color:{TEXT}">'
                   "<li>Three students, about four hours a week each</li>"
                   "<li>Laptops with Python (NumPy, SciPy, Matplotlib)</li>"
                   "<li>The textbook chapters and the Kole–De Raedt paper</li>"
                   "<li>A short meeting with the advisor at the end of each phase</li></ul>", gap=16, pad=36, extra=";flex:1", top=BLUE),
              card(h3("Expected results"), f'<ul style="font-size:28px;line-height:1.5;color:{TEXT}">'
                   "<li>Reference values from the radial equation</li>"
                   "<li>A short proof and a plot of the divergence of the primitive weight</li>"
                   "<li>The oscillator test reproduced</li>"
                   "<li>E(1s) within about 1 % at three slice lengths, with error bars</li>"
                   "<li>The radial distribution, plotted with the correct measure</li>"
                   "<li>Code that regenerates every figure, and the article</li></ul>", gap=16, pad=36, extra=";flex:1", top=ORANGE),
              gap=28),
          """The resources are modest on purpose: three students at about four hours a week, laptops, the textbook chapters and one paper. Every calculation in the plan runs in minutes. The expected results match the four required goals one to one, plus the article and code that regenerates every figure, which the guide requires for reproducibility.""",
          gap=40)

    # ------------------------------------------------------------------ 33 summary
    sumtxt = [
        "Standard quantum mechanics solves the hydrogen atom exactly. The singularity at r = 0 is harmless there because the kinetic energy keeps the electron off the nucleus.",
        "The path integral represents the propagator. In imaginary time it becomes an average over paths with positive weights, evaluated by Monte Carlo after dividing the time into slices and each slice into kinetic and potential factors.",
        "In the simplest division the potential factor e^(Δτ/r) is not integrable at the nucleus for any number of slices, although the exact propagator is finite.",
        "Kole and De Raedt average the potential over the free paths within each slice. The weight becomes finite and bounds the exact slice from below.",
        "This semester: reference values, the divergence shown, the oscillator test, and E(1s) within about 1 % with the Kole–De Raedt weight, together with the radial distribution.",
    ]
    body = "\n".join(f'<p style="font-size:28px;line-height:1.45;color:#D7DEEA">{t}</p>' for t in sumtxt)
    body += '\n<p style="font-size:24px;line-height:1.4;color:#8F9BB3">Prepared by Claude (configured model claude-opus-5-5) as principal investigator. Derivations and references are in the accompanying proposal; the proofs have not yet been read by a second person.</p>'
    slide("summary", "In short", "Summary", body,
          """To summarise. The textbook solution is exact, and the point r = 0 is harmless there because the kinetic energy bounds the Hamiltonian from below. The path integral represents the propagator; in imaginary time its weights are positive and can be sampled, after dividing the time into slices and each slice into a kinetic spring and a potential factor. In the simplest division the potential factor is not integrable at the nucleus, for any number of slices, even though the exact propagator is finite. Kole and De Raedt replace it by the potential averaged over the free paths within each slice, which is finite and gives a rigorous bound. The semester's goals are the reference values, the divergence, the oscillator test, and the hydrogen energy at the one per cent level with the radial distribution.""",
          gap=26, dark=True)
