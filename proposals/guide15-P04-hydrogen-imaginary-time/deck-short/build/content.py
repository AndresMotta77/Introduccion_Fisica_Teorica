"""content.py -- the five-minute deck: seven slides for students who are not on the project."""


def build_all(g):
    eq, fig, p, h3, label, div, col, row, card, indent, step, statement, slide = (
        g[k] for k in ["eq", "fig", "p", "h3", "label", "div", "col", "row", "card", "indent", "step",
                       "statement", "slide"])
    INK, TEXT, MUTED, BLUE, ORANGE, ORANGE_D, CARD, BG = (
        g[k] for k in ["INK", "TEXT", "MUTED", "BLUE", "ORANGE", "ORANGE_D", "CARD", "BG"])
    SERIF, SANS = g["SERIF"], g["SANS"]

    # ------------------------------------------------------------------ 1 cover
    g["SECTIONS"]["s1"] = {"description": "The hydrogen atom as solved in the textbooks", "start": "cover"}
    g["SLIDES"].append(("cover", f"""<section id="cover" data-transition="fade" style="background:{INK};color:{BG};font-family:{SANS};padding:128px;display:flex;flex-direction:column;justify-content:space-between">
<p style="font-size:24px;font-weight:600;letter-spacing:3px;text-transform:uppercase;color:{ORANGE}">Five-minute overview · Path-integral project guide, Project 04</p>
<div style="display:flex;flex-direction:column;gap:32px">
<h1 style="font-family:{SERIF};font-size:92px;font-weight:600;line-height:1.08;color:{BG}">Hydrogen from imaginary-time path integrals</h1>
<p style="font-size:36px;line-height:1.35;color:#B9C4D6">Why the simplest version of a standard method gives an infinite answer for the simplest atom</p>
</div>
<p style="font-size:24px;color:#8F9BB3">Universidad Nacional de Colombia, Bogotá · October 2026</p>
<aside>About 15 seconds. Our project is about computing the ground state of hydrogen in a way that seems unnecessary, since we already know the answer exactly. The point is that the method we use is the one used for atoms and molecules where nobody knows the answer, and hydrogen shows a problem with it very clearly. Three parts: the atom as you know it, the new way of computing it, and where that new way breaks.</aside>
</section>
"""))

    # ------------------------------------------------------------------ 2 the textbook atom
    slide("textbook", "1 · The atom we know", "The hydrogen atom in the textbooks",
          row(col(p("One electron in the Coulomb field of a proton:", 28),
                  indent(eq("short-H", 0.95)),
                  p("Separating variables in spherical coordinates gives a radial equation that has normalisable solutions only for special energies:", 28),
                  indent(eq("short-En", 0.8)),
                  statement("Exact, for every state. Any other method has to reproduce these numbers.", BLUE),
                  gap=18, extra=";flex:1"),
              col(card(fig("radial-probability.png", 600, 402, "Radial probability densities for the 1s, 2s and 2p states of hydrogen; the 1s curve peaks at r = a0"), pad=16),
                  p("Probability of finding the electron at distance r. For the ground state, P(r) = 4r² e^(−2r) in units of a₀.", 24, MUTED),
                  gap=12, extra=";width:640px"),
              gap=48),
          """About 45 seconds. This is the hydrogen atom from any quantum mechanics course: Zettili, Shankar or Sakurai. The Hamiltonian is the kinetic energy plus the Coulomb attraction. In spherical coordinates the Schrödinger equation separates, and the radial equation only has solutions that vanish at infinity for the energies minus one half over n squared, in hartree, which is minus 13.6 electronvolts over n squared. The ground state is an exponential with the Bohr radius as its length scale, and the plot shows where the electron is likely to be found. The important thing for us is that all of this is exact, so it is the reference our calculation has to match.""",
          gap=36)

    # ------------------------------------------------------------------ 3 r = 0 is harmless
    slide("nucleus", "1 · The atom we know", "Why the electron does not fall into the nucleus",
          statement("The potential −e²/r is infinitely deep at r = 0. Classically the electron could fall in. Quantum mechanically it does not:", ORANGE) + "\n" +
          row(col(p("Squeeze the electron into a region of size r. Its momentum is then about ħ/r, so", 26),
                  indent(eq("E-r", 0.85), eq("dE-dr", 0.85), eq("E-a0", 0.85), gap=14),
                  p("Moving closer costs more kinetic energy than it gains in potential energy. The exact statement: H ≥ −2 hartree for every state.", 26),
                  gap=14, extra=";flex:1"),
              col(card(fig("kinetic-vs-potential.png", 600, 402, "Kinetic estimate, potential and their sum against the size of the region; the sum has a minimum at r = a0 with E = -1/2 hartree"), pad=16),
                  gap=12, extra=";width:640px"),
              gap=48) + "\n" +
          p("Keep this in mind: the kinetic energy is what protects the atom.", 28, INK, ";font-weight:600"),
          """About 45 seconds. The Coulomb potential goes to minus infinity at the nucleus, so why doesn't the electron fall in? The uncertainty principle answers it. If you confine the electron to a region of size r, its momentum is at least of order h-bar over r, so its kinetic energy grows like one over r squared, faster than the potential energy falls. The total has a minimum at the Bohr radius, at exactly the ground-state energy. A rigorous version, Hardy's inequality, shows that no state has energy below minus two hartree. Remember the last line: it is the kinetic energy that keeps the electron away from the nucleus. That is exactly what we lose in a moment.""",
          gap=28)

    # ------------------------------------------------------------------ 4 imaginary time
    slide("imaginary-time", "2 · The new model", "Another way to get E₀: imaginary time",
          col(p("Let the Schrödinger equation run in imaginary time, t = −iτ (atomic units). Every state decays, and the ground state decays slowest:", 26),
              indent(eq("short-imag", 0.9)),
              p("so E₀ can be read from how fast a trial state decays:", 26),
              indent(eq("short-energy", 0.9)),
              p("Feynman: this propagator is a sum over all paths, each with a positive weight:", 26),
              indent(eq("short-pathint", 0.9)),
              gap=12) + "\n" +
          card(p("Positive weights can be read as probabilities, so the integral over paths can be sampled by Monte Carlo. This is how quantum Monte Carlo computes atoms, molecules and solids that have no exact solution.", 26, INK),
               pad=26, top=BLUE),
          """About 50 seconds. Now the other way of getting the same number. Replace real time by imaginary time in the Schrödinger equation. Instead of oscillating, every component of the state decays exponentially, at a rate equal to its energy, so after a long imaginary time only the ground state is left, and how fast the state decays tells us the ground-state energy. Feynman's path integral writes this imaginary-time evolution as a sum over all paths the electron could take, and in imaginary time every path has a positive weight. Positive weights are probabilities, so instead of integrating we can sample paths at random. That is quantum Monte Carlo, which is used for real atoms, molecules and materials. For hydrogen we can compare with the exact answer, which is why it is a good test.""",
          gap=24, section="The path-integral model of the same atom")

    # ------------------------------------------------------------------ 5 beads and springs
    slide("beads", "2 · The new model", "In practice: a chain of beads joined by springs",
          card(fig("time-slicing-chain.png", 1160, 461, "An open chain of beads at imaginary times tau 0 to tau 6 joined by springs, with the trial function at both ends; one bead close to the nucleus line carries an unbounded potential factor"), pad=18, extra=";align-items:center") + "\n" +
          row(p("Cut τ into N slices of length Δτ. A path becomes a chain of beads: neighbours are joined by springs, which carry the kinetic energy, and each bead feels the potential (the two end beads with weight ½). Monte Carlo moves the beads and averages.", 26, TEXT, ";flex:1"),
              eq("short-weight", 0.85), gap=40, align="center"),
          """About 45 seconds. To put this on a computer we cut the imaginary time into N short slices. A path is then just the list of positions at the ends of the slices, which we draw as beads. Between neighbouring beads there is a Gaussian factor, like a spring: this is where the kinetic energy went. On each bead there is a factor e to the minus delta tau times the potential. The weight of a chain is the product of all these factors, and Monte Carlo moves beads around, accepting or rejecting moves according to that weight. Notice the orange bead close to the nucleus line: that is the next slide.""",
          gap=24)

    # ------------------------------------------------------------------ 6 the divergence
    slide("divergence", "3 · The divergence", "The bead factor blows up at the nucleus",
          row(col(indent(eq("short-bead", 0.85), pad=0),
                  p("The springs cost only a finite amount, so nothing stops one bead from sitting on the nucleus. Its integral, using eˣ ≥ x³/6, is", 26),
                  indent(eq("divergence", 0.82)),
                  p("infinite, for every number of slices and every Δτ. The weights are no longer a probability, and a simulation sees the chain collapse onto the nucleus.", 26),
                  gap=14, extra=";flex:1"),
              col(card(fig("primitive-plateau.png", 560, 374, "log10 of the bead integral with an inner cutoff delta, for three slice lengths: flat, then rising by forty orders of magnitude"), pad=16),
                  p("With a cutoff δ the integral looks converged, then grows by forty orders of magnitude once δ < Δτ/15. A calculation can look fine and be meaningless.", 24, MUTED),
                  gap=12, extra=";width:600px"),
              gap=44) + "\n" +
          statement("In the textbook atom the kinetic energy kept the electron away. In the chain it enters only through the springs, and that protection is lost.", ORANGE),
          """About 60 seconds; this is the main point. With the Coulomb potential, the factor on each bead is e to the plus delta tau over r, which goes to infinity at the nucleus. In the real atom the kinetic energy would prevent the electron from getting there, but in the chain the kinetic energy only appears in the springs, and a spring between two beads costs a bounded amount however close one bead is to the nucleus. So hold the other beads somewhere reasonable and let one bead approach the nucleus: since e to the x is larger than x cubed over six, the radial integral is at least a constant times the integral of dr over r, which diverges logarithmically. This happens for every number of slices and every slice length, so refining the calculation does not help. The plot shows why it is dangerous: with a small cutoff the result looks perfectly stable until the cutoff passes a critical size, and then it explodes. The exact path integral is finite; it is the simplest discretisation that fails.""",
          gap=24, section="Where it breaks: the divergence at the nucleus, and the way out")

    # ------------------------------------------------------------------ 7 the way out and the project
    def goal(t):
        return card(p(t, 26, INK), pad=24, extra=";flex:1", top=BLUE)
    slide("project", "3 · The divergence", "The way out, and what our project does",
          row(col(h3("Kole and De Raedt (2001)", 30),
                  p("Do not evaluate the potential at the beads. Average it over all the free paths between neighbouring beads. The average is finite even at the nucleus:", 26),
                  indent(eq("veff0", 0.9)),
                  p("The chain then has a proper probability, and Monte Carlo works again.", 26),
                  gap=14, extra=";flex:1"),
              col(card(fig("smeared-potential.png", 520, 348, "The averaged potential compared with -1/r for three slice lengths: it follows -1/r away from the nucleus and stays finite at r = 0"), pad=16),
                  gap=10, extra=";width:560px"),
              gap=44) + "\n" +
          row(goal("Show the divergence, on paper and in one plot"),
              goal("Test the fix on the harmonic oscillator, where everything is exact"),
              goal("Hydrogen: E₀ = −0.5 hartree within 1 %, and P(r) = 4r² e^(−2r)"),
              gap=20),
          """About 45 seconds. The fix we will use comes from Kole and De Raedt, 2001. Instead of evaluating the potential only at the beads, they average it over all the free random paths that connect neighbouring beads. That average is finite even when both beads sit on the nucleus, as the plot shows, and it gives a rigorous bound on the exact weight. Our project this semester has three steps: show the divergence clearly, test the method on the harmonic oscillator where everything can be computed exactly, and then compute the hydrogen ground-state energy to about one per cent, together with the radial distribution, and compare both with the textbook answer. Thank you.""",
          gap=28)
