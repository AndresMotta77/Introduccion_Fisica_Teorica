"""Write the S01-S03 deck's files: project/deck.json, project/deck.css, project/slides/*.html.

Run:  python build.py <root>     (writes under <root>/project/)
Image addresses are the /_blob/<id> urls the deck's asset upload returned on 2026-11-13;
assets.json maps each image id to its url. Equation sizes come from ../equations/sizes.json
(display size = half the 480-dpi pixel size), scaled down only where a column is narrower.
"""
import html
import json
import pathlib
import sys
from datetime import datetime, timezone

HERE = pathlib.Path(__file__).resolve().parent
ROOT = pathlib.Path(sys.argv[1])
ASSETS = json.loads((HERE / "assets.json").read_text(encoding="utf-8"))
SIZES = json.loads((HERE.parent / "equations" / "sizes.json").read_text(encoding="utf-8"))
EQ = {}
exec((HERE.parent / "equations" / "equations.py").read_text(encoding="utf-8"), EQ)
EQ = EQ["EQ"]
FOOT = "Hydrogen from imaginary time · S01–S03 · {n}"

FIG_ALT = {
    "fig_growth": "log10 of the one-bead integral against a over eta for delta tau = 0.1: direct quadrature is flat up to a over eta of about 15, then follows the growth law up to 33.5 at a over eta = 100, far above the logarithmic lower bound",
    "fig_bridge": "Seven sampled free Brownian bridges from x to x prime over imaginary time 0 to tau, with their mean on the straight line and the band m(u) plus or minus sigma_u, which closes at both ends",
    "fig_osc": "Log-log plot of ln K minus ln R for the oscillator at x = x' = 1 against tau from 0.01 to 10: the exact curve follows kappa^2 D tau^3 / 12 up to tau near 1 and then the growth kappa D tau^2 / 6",
    "fig_coulomb": "K_tau(0,0) divided by the free kernel against tau from 0 to 3, log scale: the exact value from S01 lies above the S02 lower bound everywhere, close for short slices; the primitive approximation is infinite",
    "fig_levels": "Levels E_n(tau) for n = 0, 1, 2 against tau from 0 to 2.3: the bridge-averaged levels rise above the exact values n + 1/2 and the primitive levels fall below them by a similar amount at small tau",
}

def eq(key, maxw=None):
    w, h = SIZES[key]["display_w"], SIZES[key]["display_h"]
    if maxw and w > maxw:
        h = round(h * maxw / w); w = maxw
    return (f'<img src="{ASSETS[key]}" alt="{html.escape(EQ[key])}" '
            f'style="width:{w}px;height:{h}px;object-fit:contain">')

def fig(key, w, h):
    return (f'<img src="{ASSETS[key]}" alt="{html.escape(FIG_ALT[key])}" '
            f'style="width:{w}px;height:{h}px;object-fit:contain">')

def head(eyebrow, title):
    return f'<div class="head"><p class="eyebrow">{eyebrow}</p><h2 class="title">{title}</h2></div>'

def card(title, *paras, cls="card", width=None):
    style = f' style="width:{width}px"' if width else ""
    body = "".join(f'<p{" class=\"muted\"" if p.startswith("~") else ""}>{p.lstrip("~")}</p>' for p in paras)
    return f'<div class="{cls}"{style}><h3>{title}</h3>{body}</div>'

def section(sid, inner, notes, n, cls="slide"):
    return (f'<section id="{sid}" class="{cls}" data-transition="fade">\n{inner}\n'
            f'<p class="foot">{FOOT.format(n=n)}</p>\n<aside>{html.escape(notes)}</aside>\n</section>\n')

def table(cols, widths, rows, cls="t"):
    head_ = "<tr class=\"th\">" + "".join(f'<th style="width:{w}%">{c}</th>' for c, w in zip(cols, widths)) + "</tr>"
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table class="{cls}">{head_}{body}</table>'

S = []   # (id, html)

# 1 ----------------------------------------------------------------- cover
S.append(("cover", f'''<section id="cover" class="dark" data-transition="fade">
<div class="coverbox">
<p class="eyebrow">Introduction to Theoretical Physics · Guide 15, Project 04</p>
<h1 class="title">Hydrogen from imaginary time</h1>
<p class="sub">S01–S03: the Kole–De Raedt lower bound, derived and compared with the paper</p>
</div>
<p class="who">[Team names] · Universidad Nacional de Colombia · November 2026</p>
<aside>{html.escape("Good morning. This is the second part of our project on the hydrogen ground state from imaginary time. Last time we showed why the standard path integral breaks down at the nucleus. Today we present three subproblems: that breakdown, the lower bound Kole and De Raedt use to repair it, and a test of their approximation on the harmonic oscillator. For each one we compare what we found with what the paper says.")}</aside>
</section>
'''))

# 2 ----------------------------------------------------------------- roadmap
cards = [
    ("S01 · closed 19 Oct", "The standard slicing fails", "Paper: eqs. (1)–(6), pp. 1–2", "The primitive path integral of hydrogen is infinite.", "Verdict: ACCEPT"),
    ("S02 · closed 13 Nov", "A bound that stays finite", "Paper: eqs. (7)–(16)", "Jensen lower bound, the approximant built from it, its error, the Coulomb case.", "Verdict: ACCEPT"),
    ("S03 · closed 13 Nov", "Test on the oscillator", "Paper: eqs. (17)–(20), Table I", "Closed forms, Table I recomputed, energy levels.", "Verdict: ACCEPT-WITH-FIXES"),
    ("S04 · prompt ready", "Hydrogen", "Paper: eqs. (23)–(27)", "The Coulomb weight in closed form; hydrogen levels from the slice operator.", "Not yet run"),
]
row = "".join(
    f'<div class="card step4"><p class="tag">{a}</p><h3>{b}</h3><p class="muted">{c}</p><p>{d}</p><p class="muted">{e}</p></div>'
    for a, b, c, d, e in cards)
S.append(("roadmap", section("roadmap", head("Where we are", "The paper’s argument, in four subproblems")
    + f'<div class="row4">{row}</div>'
    + '<p class="lead">Each subproblem: an AI solver, an independent AI auditor, and our own checks. For S02 and S03 the solver was not allowed to read the paper; afterwards we compare with it.</p>',
    "The Kole–De Raedt paper makes its argument in four steps, and we split our work the same way. S01 covers the first pages: the primitive slicing fails for hydrogen. S02 covers equations seven to sixteen: a lower bound on the propagator and the approximation built from it. S03 is the paper’s test on the harmonic oscillator, equations seventeen to twenty and Table I. S04, hydrogen itself, is prepared but not yet run. Each subproblem was solved by an AI model, checked by a second model, and then checked by us. For S02 and S03 the solver was not allowed to read the paper, so that we could compare its result with the paper afterwards.", 2)))

# 3 ----------------------------------------------------------------- S01
left = (f'<div class="col" style="width:900px">'
        f'<div class="step"><p class="lead">Primitive slicing in atomic units, N beads, closed path:</p>{eq("s1_Z", 900)}</div>'
        f'<div class="step"><p class="lead">Near the nucleus a single bead already diverges:</p>{eq("s1_lb")}</div>'
        + card("Against the paper",
               "Kole and De Raedt (pp. 1–2): sampling with this weight drives the beads into the nucleus.",
               "S01: the integral is already infinite, for every N and every Δτ. The exact kernel stays finite: K₁(0,0) = 0.91957.")
        + '</div>')
right = (f'<div class="col" style="width:716px">{fig("fig_growth", 700, 461)}'
         '<p class="cap">One-bead integral for Δτ = 0.1: flat until the cutoff passes Δτ/15, then 33 orders of magnitude by Δτ/100.</p></div>')
S.append(("s01", section("s01", head("S01 · the problem", "The standard slicing is infinite for hydrogen") + f'<div class="row">{left}{right}</div>',
    "A short reminder of S01. In atomic units the primitive slicing gives each bead the weight e to the delta tau over r. Near the nucleus a single bead already gives an infinite integral: the lower bound grows like the logarithm of the cutoff, and the true growth, in the figure, is exponential in one over the cutoff. The paper only says that Monte Carlo sampling with this weight drives the beads into the nucleus. S01 shows more: the integral is infinite for every number of beads and every slice length. The exact kernel is finite, 0.91957 at the origin for tau equal to one. So the fault lies in the slicing, and that is what Kole and De Raedt set out to repair.", 3)))

# 4 ----------------------------------------------------------------- the fix
left = (f'<div class="col" style="width:1000px">'
        f'<div class="step"><p class="lead">Feynman–Kac: the exact kernel is the free kernel times an average over Brownian bridges ω from x to x′:</p>{eq("s2_fk")}</div>'
        f'<div class="step"><p class="lead">Jensen’s inequality holds for any probability measure, and the bridges form one because the free kernel is positive:</p>{eq("s2_jensen")}</div>'
        f'<div class="step"><p class="lead">Moving the average into the exponent gives the bound, paper eq. (14):</p><div class="hl">{eq("s2_star")}</div></div>'
        '</div>')
right = card("Against the paper",
             "Eq. (14) is the same inequality. The paper reaches it through the product formula only (eqs. 7–13); S02 derives it both ways.",
             "~Positivity is where it can fail: with the real-time kernel, or an antisymmetrised product of fermions, the weight is no longer a probability and the Jensen step breaks.",
             width=616)
S.append(("fix", section("fix", head("S02 · the repair", "Average the potential along the path") + f'<div class="row">{left}{right}</div>',
    "Here is their repair. The Feynman–Kac formula writes the exact kernel as the free kernel times an average over Brownian bridges, paths that start at x and end at x prime. Jensen’s inequality says that the average of e to the minus X is at least e to the minus the average of X, for any probability measure. The free kernel is positive, so the bridges do form a probability measure. Moving the average inside the exponential gives the boxed bound, which is equation fourteen of the paper. S02 derived it twice, once from the product formula as the paper does and once from Feynman–Kac, and found the same inequality. It also shows where it would fail: in real time, or for fermions, the weight is not positive and Jensen does not apply.", 4)))

# 5 ----------------------------------------------------------------- bridge and approximant
left = (f'<div class="col" style="width:1010px">'
        f'<div class="step"><p class="lead">Each slice averages V over a Gaussian centred on the line from x to x′:</p>{eq("s2_bridge", 1010)}</div>'
        f'<div class="step"><p class="lead">Applying the bound to every slice of a closed path gives the approximant, paper eq. (16):</p>{eq("s2_zhat", 1010)}</div>'
        f'<div class="inl"><p class="lead">It always lies below the exact partition function:</p>{eq("s2_ineq")}</div>'
        f'<div class="step"><p class="lead">With the trapezium rule in u it becomes the usual symmetric Trotter slice:</p>{eq("s2_trap")}</div>'
        '</div>')
right = (f'<div class="col" style="width:606px">{fig("fig_bridge", 606, 399)}'
         '<p class="cap">Sampled bridges (grey), their mean m(u) and the band m(u) ± σᵤ, which closes at both ends.</p></div>')
S.append(("bridge", section("bridge", head("S02 · the approximant", "A modified Trotter–Suzuki formula") + f'<div class="row">{left}{right}</div>',
    "What is the average of V over a bridge? At each intermediate time u the bridge position is Gaussian, centred on the straight line from x to x prime, with a variance that vanishes at both ends and is largest in the middle. The figure shows a few sampled bridges and that envelope. So the potential is smeared over a Gaussian. Applying the bound to every slice of a closed path gives the approximant Z hat m, equation sixteen of the paper, and it always lies below the exact partition function. If the integral over u is replaced by the trapezium rule, only the endpoints survive and we get back the ordinary symmetric Trotter slicing. In this sense the approximant is a modified Trotter–Suzuki formula.", 5)))

# 6 ----------------------------------------------------------------- how tight
left = (f'<div class="col" style="width:920px">'
        f'<div class="step"><p class="lead">Per slice, for a smooth potential (S02, eq. 26):</p>{eq("s2_defect")}</div>'
        f'<div class="step"><p class="lead">Summed over m slices (S02, eq. 35):</p>{eq("s2_global")}</div>'
        + card("Against the paper",
               "The paper gives no error estimate. The per-slice term is the correction term of the Takahashi–Imada fourth-order method; the solver noticed this only after deriving it.",
               "~For long slices the bound stays valid but loosens: for the oscillator the gap grows like κDτ²/6.")
        + '</div>')
right = (f'<div class="col" style="width:696px">{fig("fig_osc", 696, 458)}'
         '<p class="cap">Oscillator, exact Mehler kernel K against the bound R, at x = x′ = 1, with D = ½ and κ = 1.</p></div>')
S.append(("tight", section("tight", head("S02 · accuracy", "How tight is the bound?") + f'<div class="row">{left}{right}</div>',
    "How close is the bound? For a smooth potential S02 finds that, per slice, the logarithm of the exact kernel exceeds the bound by D tau cubed over twelve times the squared gradient of V at the midpoint. Summed over m slices this gives a relative error in Z of order one over m squared, always from below. The paper gives no error estimate at all. The solver noticed, only after deriving it, that the per-slice term is the correction term of the Takahashi–Imada fourth-order method. The figure checks this on the oscillator against the exact Mehler kernel: the tau cubed law holds over five decades, and for long slices the bound is still valid but very loose.", 6)))

# 7 ----------------------------------------------------------------- Coulomb
left = (f'<div class="col" style="width:900px">'
        f'<div class="step"><p class="lead">The average of 1/r over a Gaussian of mean μ and variance σ² per axis:</p>{eq("s2_erf")}</div>'
        f'<div class="step"><p class="lead">Integrated over a slice, with σᵤ from the bridge:</p>{eq("s2_Ib")}</div>'
        f'<div class="step"><p class="lead">So at the nucleus the bound is finite:</p>{eq("s2_K00")}</div>'
        '<p class="cap">Near the nucleus the defect is of order τ per slice, so the 1/m² estimate of the previous slide does not hold there (S02, eq. 48).</p>'
        '</div>')
right = (f'<div class="col" style="width:716px">{fig("fig_coulomb", 700, 461)}'
         '<p class="cap">S01’s exact kernel at the origin against S02’s bound, both over the free kernel. At τ = 1: 0.920 against 0.779.</p></div>')
S.append(("coulomb", section("coulomb", head("S02 · the Coulomb case", "For Coulomb the averaged action is bounded") + f'<div class="row">{left}{right}</div>',
    "Now the Coulomb potential. The average of one over r over a Gaussian has a closed form with the error function, and it is never larger than the square root of two over pi divided by sigma. Integrating over the slice gives a bound on the whole averaged action: q squared times the square root of pi tau over D, reached at the nucleus. So the slice weight is finite everywhere, where the primitive one was infinite. The figure compares this bound with S01’s exact kernel at the origin. The bound lies below, as it must, and is close for short slices; at tau equal to one it gives 0.779 against the exact 0.920. One caution: near the nucleus the error per slice is of order tau, so the one over m squared estimate does not hold there.", 7)))

# 8 ----------------------------------------------------------------- S02 vs paper
rows = [
    ("Eq. (14)", "Lower bound on the propagator", "Same inequality, derived two ways"),
    ("Eq. (12)", "Kernel printed as exp(+τK/m)", "Wrong sign; it is exp(−τK/m)   [E2]"),
    ("Eq. (13)", "Bead kernels at τ/m and τ/m, joined by ≥", "Times jτ/m and (m−j)τ/m; an equality   [E3]"),
    ("After (14)", "“l.h.s.” reduces to symmetrised Trotter", "It is the right-hand side   [E4]"),
    ("p. 3", "Coulomb singularity smeared out, finite", "Proved: averaged action ≤ q²√(πτ/D)"),
    ("Not given", "Error of the approximant (16)", "O(1/m²) from below for smooth V; not at the nucleus"),
]
S.append(("paper02", section("paper02", head("S02 against the paper", "The bound is right; three misprints in its derivation")
    + table(["Where", "Kole and De Raedt", "S02"], [14, 40, 46], rows)
    + '<p class="cap">E2–E4 are labels in our discrepancy ledger, read against arXiv:physics/0102015v1. We have not yet read the published version (Phys. Rev. E 64, 016704); some of these may be corrected there.</p>',
    "This is how S02 compares with the paper. The main result, equation fourteen, agrees. Three things in the derivation do not. In equation twelve the free kernel is printed with the wrong sign in the exponent. In equation thirteen the two kernels around a bead carry the wrong times, and an equality is written as an inequality. After equation fourteen the text says the left-hand side reduces to Trotter, where it is the right-hand side. All three are misprints, and the intended argument is clear. The paper also asserts without proof that the bound is finite for Coulomb, and gives no error estimate; S02 supplies both. These labels come from our discrepancy ledger. We read the arXiv version; the published one may already correct some of them.", 8, cls="slide alt")))

# 9 ----------------------------------------------------------------- oscillator closed form
left = (f'<div class="col" style="width:1000px">'
        f'<div class="step"><p class="lead">The bridge average of x²/2 gives the slice weight (paper eq. 17), with ħ = M = ω = 1:</p>{eq("s3_w")}</div>'
        f'<div class="step"><p class="lead">A closed ring of m beads, diagonalised with Fourier modes:</p>{eq("s3_zhat")}</div>'
        f'<div class="step"><p class="lead">and the primitive slicing, for comparison:</p>{eq("s3_zm")}</div>'
        '</div>')
right = card("Against the paper",
             "Eq. (17) agrees if V = ½Mω²x². The paper writes V = Mω²x², but its (17) and its exact energy both carry the ½   [E5].",
             "In (18)–(19) each Fourier mode carries β²/6m²; the paper prints 6m and 3m. As printed, (19) grows with m: 4.84 at β = 1, m = 100, against the exact 1.08   [E6].",
             width=616)
S.append(("osc", section("osc", head("S03 · the oscillator", "The test case in closed form") + f'<div class="row">{left}{right}</div>',
    "S03 tests the approximation where everything is known exactly, the harmonic oscillator. The bridge average of x squared over two gives the slice weight, which matches the paper’s equation seventeen. Closing a ring of m beads and diagonalising with Fourier modes gives Z hat m in closed form, and the primitive slicing gives the familiar arcsinh formula. Two problems with the paper. It defines the potential as M omega squared x squared without the factor one half, although its own equation seventeen and its exact energy use the one half. And in equations eighteen and nineteen the Fourier factor should carry m squared. As printed, equation nineteen grows with m, to 4.84 at beta equal to one and m equal to one hundred, where the exact value is 1.08.", 9)))

# 10 ---------------------------------------------------------------- Table I
rows = [
    ("1", "10", "bridge", "1.08292", "1.08292", "agrees"),
    ("5", "50", "bridge", "0.50694", "0.50738", "differs"),
    ("5", "100", "primitive", "0.50678", "0.50663", "differs"),
    ("5", "100", "bridge", "0.50679", "0.50694", "differs"),
    ("10", "10", "primitive", "0.44273", "0.44727", "differs"),
    ("10", "100", "bridge", "0.50064", "0.50064", "agrees"),
]
left = (f'<div class="col" style="width:1040px">'
        + table(["β", "m", "slicing", "paper", "S03", ""], [9, 9, 22, 20, 20, 20], rows)
        + '<p class="cap">Exact energy ½ coth(β/2): 1.08198, 0.50678 and 0.50005 for β = 1, 5 and 10.</p></div>')
right = card("All 30 printed values",
             "22 agree to every printed digit, 4 differ in the last digit, and the 4 above do not reproduce   [E7].",
             "Our earlier check pc1, a separate route, gives the same numbers as S03.",
             "~The β = 5, m = 100 entries are close to the m = 500 values; (10, 10) looks like a dropped digit.",
             "For m ≥ 10 the bridge energy lies above the exact one and the primitive below, by about the same amount.",
             width=576)
S.append(("table1", section("table1", head("S03 against the paper", "Table I, recomputed") + f'<div class="row">{left}{right}</div>',
    "With the corrected formulas we recomputed Table I. Of the thirty approximate energies printed, twenty-two agree to every digit, four differ in the last digit, and four do not reproduce. These are the four in the middle of the table. Our own earlier check, which builds the matrices directly, gives the same numbers as S03, so the disagreement is with the printed table. Two of the bad entries, at beta five and m one hundred, are close to the m equal to five hundred values; the one at beta ten, m ten, looks like a dropped digit. The table also shows a pattern: the bridge energy is always above the exact value and the primitive one below, by about the same amount once m is ten or more.", 10, cls="slide alt")))

# 11 ---------------------------------------------------------------- levels
left = (f'<div class="col" style="width:976px">'
        f'<div class="step"><p class="lead">Eigenvalues of the slice operator, and the levels they give:</p>{eq("s3_lam")}{eq("s3_En")}{eq("s3_EnP")}</div>'
        + card("Beyond the paper",
               "The τ² errors are equal and opposite for every level. That explains the paper’s remark, left unexplained there, that the average of the two energies is remarkably close to the exact one.")
        + '</div>')
right = (f'<div class="col" style="width:640px">{fig("fig_levels", 640, 421)}'
         '<p class="cap">For τ &gt; √6 the operator is not positive: odd eigenvalues turn negative. Two m = 1 rows of Table I lie there.</p></div>')
S.append(("levels", section("levels", head("S03 · energy levels", "The levels of one slice") + f'<div class="row">{left}{right}</div>',
    "S03 also went beyond the paper, which only looks at thermal energies. The slice operator of the bridge weight has a Mehler-type spectrum, so its levels are known exactly. To second order in tau the bridge levels are too high by two n plus one over forty-eight times tau squared, and the primitive levels too low by the same amount. That explains a remark the paper makes without explanation, that the average of the two energies is remarkably close to the exact one. So for a smooth potential the bridge weight is no more accurate than the primitive one; what it adds is the bound and, for Coulomb, finiteness. For tau larger than root six the operator stops being positive, which affects two m equal to one rows of Table I.", 11)))

# 12 ---------------------------------------------------------------- checks
grid = "".join(card(t, p) for t, p in [
    ("Solver (S02, S03)", "Claude Opus 5.5, in a chat outside our project, told not to read the paper. It declared what it knew before deriving, and recognised the construction in outline."),
    ("Auditor", "Gemini, without code execution. S02: ACCEPT, with one question on notation. S03: ACCEPT-WITH-FIXES, for one typesetting error."),
    ("Our own checks", "pc1, pc3 and pc4 reproduce the S03 table, the S03 level formula and the S02 Coulomb bound. S01’s exact kernel lies above S02’s bound at every τ we compared."),
    ("Not done yet", "The targeted tests we prepared for the auditor were not sent, so the perturbation test did not run. No comparison yet with the published version of the paper."),
])
S.append(("checks", section("checks", head("Method", "How far these results can be trusted") + f'<div class="grid2">{grid}</div>',
    "A word on how far these results can be trusted. For S02 and S03 the solver was Claude Opus 5.5, in a chat outside our project, told not to read the paper. It recognised the construction in outline and said so before deriving. The auditor was Gemini, without code execution. It accepted S02 with one question about notation, and S03 with one typesetting fix. Independently, our own checks reproduce the S03 table, the S03 level formula and the S02 Coulomb bound, and S01’s exact kernel lies above S02’s bound wherever we compared. What has not been done: the targeted tests we had prepared for the auditor were not sent, so the perturbation test did not run, and nobody has yet compared against the published version of the paper.", 12)))

# 13 ---------------------------------------------------------------- summary
items = [
    "S01: the primitive path integral of hydrogen is infinite for every N and Δτ; the exact kernel is finite.",
    "S02: the Kole–De Raedt bound (14) holds, and the approximant (16) lies below Z with error O(1/m²) for smooth V.",
    "S02: for Coulomb the averaged action is at most q²√(πτ/D), so the slice weight is finite at the nucleus.",
    "S03: the oscillator formulas hold once three misprints are fixed; four Table I values do not reproduce.",
]
ol = '<ol class="sum">' + "".join(f"<li>{i}</li>" for i in items) + "</ol>"
nxt = card("Next: S04 (prompt ready)",
           "The Coulomb weight in the paper’s form, eq. (25), and the hydrogen levels from the slice operator. Then: whether the hydrogen weight can be sampled as a probability, and the Monte Carlo code.")
S.append(("summary", section("summary", head("Summary", "What S01 to S03 established") + ol + nxt,
    "To sum up. The primitive path integral of hydrogen is infinite, while the exact kernel is finite. The Kole–De Raedt bound holds, and their approximant converges to the exact partition function from below, as one over m squared for smooth potentials. For Coulomb the averaged action is bounded, so the weight is finite at the nucleus. On the oscillator their formulas hold once three misprints are fixed, and four entries of Table I do not reproduce. Next is S04: the Coulomb weight in the paper’s form, equation twenty-five, and the hydrogen levels from the slice operator. After that, whether the hydrogen weight can be sampled at all, and the Monte Carlo code. Thank you.", 13)))

CSS = """section{background:#F7F5EF;color:#14213D;font-family:'IBM Plex Sans', Arial, sans-serif;padding:128px 128px 160px;display:flex;flex-direction:column;gap:28px}
section.alt{background:#EFEBE1}
section.dark{background:#14213D;color:#F7F5EF;justify-content:center;padding:128px}
.coverbox{display:flex;flex-direction:column;gap:28px;width:1500px}
.head{display:flex;flex-direction:column;gap:12px}
.eyebrow{font-size:24px;font-weight:600;letter-spacing:3px;text-transform:uppercase;color:#1C5CAB}
.dark .eyebrow{color:#9DB8E0}
h1.title{font-family:'Source Serif 4', Georgia, serif;font-size:96px;font-weight:600;line-height:1.08;color:#F7F5EF}
h2.title{font-family:'Source Serif 4', Georgia, serif;font-size:60px;font-weight:600;line-height:1.12;color:#14213D}
.sub{font-family:'Source Serif 4', Georgia, serif;font-size:44px;line-height:1.3;color:#D9E2F0}
.who{position:absolute;left:128px;bottom:128px;width:1664px;font-size:28px;color:#B8C3D6}
.row{display:flex;gap:48px;align-items:flex-start}
.row4{display:flex;gap:28px;align-items:stretch}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:28px}
.col{display:flex;flex-direction:column;gap:22px}
.step{display:flex;flex-direction:column;gap:10px}
.inl{display:flex;gap:24px;align-items:center}
.hl{display:flex;background:#E6EDF7;border-radius:12px;padding:16px 24px;align-self:flex-start}
p.lead{font-size:28px;line-height:1.45;color:#3D4A5C}
p.cap{font-size:24px;line-height:1.4;color:#5B6678}
.card{display:flex;flex-direction:column;gap:14px;background:#FFFDF8;border:1px solid #E2DED3;border-radius:14px;padding:28px}
.card h3{font-size:28px;font-weight:600;line-height:1.3;color:#14213D}
.card p{font-size:24px;line-height:1.45;color:#14213D}
.card .muted{color:#5B6678}
.card .tag{font-size:24px;font-weight:600;color:#1C5CAB}
.step4{flex:1}
table.t{font-size:28px;color:#14213D}
tr.th{background:#E6EDF7}
ol.sum{font-size:28px;line-height:1.45;color:#14213D;display:flex;flex-direction:column;gap:14px;padding-left:40px}
p.foot{position:absolute;left:128px;bottom:64px;width:1664px;font-size:24px;color:#5B6678}
"""

proj = ROOT / "project"
(proj / "slides").mkdir(parents=True, exist_ok=True)
for sid, h in S:
    (proj / "slides" / f"{sid}.html").write_text(h, encoding="utf-8")
(proj / "deck.css").write_text(CSS, encoding="utf-8")
deck = {
    "v": 5,
    "createdOnFiles": {"v": 1, "at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")},
    "lists": "css",
    "format": {"v": 1, "shared": ["project/deck.css"]},
    "title": "Hydrogen from imaginary time — S01 to S03 against Kole and De Raedt",
    "order": [sid for sid, _ in S],
    "cover": "cover",
    "sections": {
        "s1": {"description": "Where we are: the paper’s argument in four subproblems", "start": "cover"},
        "s2": {"description": "S01: the standard slicing is infinite for hydrogen", "start": "s01"},
        "s3": {"description": "S02: the Jensen bound, its approximant, its accuracy and the Coulomb case", "start": "fix"},
        "s4": {"description": "S02 against the paper", "start": "paper02"},
        "s5": {"description": "S03: the oscillator, Table I and the levels", "start": "osc"},
        "s6": {"description": "How the results were checked, and what comes next", "start": "checks"},
    },
    "faces": {
        "source-serif-4": {"family": "Source Serif 4", "href": "https://fonts.googleapis.com/css2?family=Source+Serif+4:ital,wght@0,400;0,600;1,400&display=swap"},
        "ibm-plex-sans": {"family": "IBM Plex Sans", "href": "https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600&display=swap"},
    },
    "designSystems": [],
}
(proj / "deck.json").write_text(json.dumps(deck, ensure_ascii=False, indent=2), encoding="utf-8")
words = sum(len(h.split("<aside>")[1].split("</aside>")[0].split()) for _, h in S)
print(f"wrote {len(S)} slides; speaker notes {words} words (~{words / 130:.1f} min at 130 wpm)")
