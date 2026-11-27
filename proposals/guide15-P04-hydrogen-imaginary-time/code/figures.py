"""
figures.py -- builds the four proposal figures from the saved outputs of checks 3 and 4
and from closed-form or quadrature curves recomputed here. Writes PDF (for LaTeX) and
PNG (for slides) into ../figures/.

Palette: categorical slots 1-3 of the reference palette (blue, orange, aqua), which are
validated all-pairs for colour-vision deficiency; text and axes in neutral ink.
"""
import numpy as np
import mpmath as mp
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import integrate, special

C1, C2, C3 = "#2a78d6", "#eb6834", "#1baf7a"
INK, INK2, GRID = "#0b0b0b", "#52514e", "#e4e3df"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": INK2, "axes.labelcolor": INK,
    "xtick.color": INK2, "ytick.color": INK2, "axes.grid": True, "grid.color": GRID,
    "grid.linewidth": 0.8, "grid.linestyle": "-", "axes.spines.top": False, "axes.spines.right": False,
    "legend.frameon": False, "lines.linewidth": 2.0, "lines.solid_capstyle": "round",
    "figure.dpi": 100, "savefig.bbox": "tight",
})
OUT = "../figures/"


def save(fig, name):
    fig.savefig(OUT + name + ".pdf")
    fig.savefig(OUT + name + ".png", dpi=220)
    plt.close(fig)


# ------------------------------------------------------------------ fig 1
mp.mp.dps = 30


def log10_I(a, delta):
    f = lambda rr: rr**2 * mp.e**(a / rr)
    pts = [mp.mpf(delta)]
    while pts[-1] < 1:
        pts.append(min(pts[-1] * 2, mp.mpf(1)))
    return float(mp.log10(mp.quad(f, pts)))


fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.0, 3.9))
deltas = np.logspace(-1, -3.3, 60)
for a, col in [(0.2, C1), (0.1, C2), (0.05, C3)]:
    y = [log10_I(a, d) for d in deltas]
    ax1.plot(deltas, y, color=col, label=fr"$\Delta\tau = {a}$")
ax1.set_xscale("log")
ax1.invert_xaxis()
ax1.set_ylim(-1, 40)
ax1.set_xlabel(r"inner cutoff $\delta$ (bohr)")
ax1.set_ylabel(r"$\log_{10}\int_\delta^1 r^2 e^{\Delta\tau/r}\,dr$")
ax1.set_title("(a) primitive bead weight near the nucleus", loc="left", fontsize=10, color=INK)
ax1.legend(loc="upper left")
ax1.annotate("apparent plateau", xy=(0.05, 0.0), xytext=(0.06, 8), color=INK2, fontsize=9,
             arrowprops=dict(arrowstyle="-", color=INK2, lw=0.8))

r = np.linspace(1e-3, 3.0, 600)
ax2.plot(r, -1 / r, color=INK2, lw=1.2, label=r"bare $-1/r$")


def Veff(rr, tau):
    if rr == 0:
        return -np.sqrt(2 * np.pi / tau)
    val = integrate.quad(lambda u: -special.erf(rr / np.sqrt(2 * u * (tau - u) / tau)) / rr, 0, tau, limit=200)[0]
    return val / tau


for tau, col in [(0.05, C1), (0.2, C2), (0.5, C3)]:
    rr = np.concatenate([[0.0], r])
    ax2.plot(rr, [Veff(x, tau) for x in rr], color=col, label=fr"smeared, $\tau = {tau}$")
    ax2.plot([0], [-np.sqrt(2 * np.pi / tau)], "o", ms=6, color=col, mec="white", mew=1.5)
ax2.set_ylim(-13, 0.3)
ax2.set_xlim(-0.05, 3)
ax2.set_xlabel(r"$r$ (bohr)")
ax2.set_ylabel(r"$V_{\rm eff}(r;\tau)$ (hartree)")
ax2.set_title(r"(b) bridge-averaged potential, finite at $r=0$", loc="left", fontsize=10, color=INK)
ax2.legend(loc="lower right")
fig.tight_layout()
save(fig, "fig1-primitive-vs-smeared")

# ------------------------------------------------------------------ fig 2
d = np.load("check3_branching_tail.npz")
L = d["thresholds"]
a_g = 8 / (9 * np.pi)
Zg = 4 * np.pi * integrate.quad(lambda x: x**2 * np.exp(-a_g * x**2 - x), 0, np.inf)[0]
rho = {"naive": lambda x: np.exp(-x) / (8 * np.pi), "gauss": lambda x: np.exp(-a_g * x**2 - x) / Zg}


def rho_end(f, dt, c):
    return integrate.quad(lambda x: 4 * np.pi * x**2 * f(x) * (2 * np.pi * dt)**-1.5
                          * np.exp(-(c * x)**2 / (2 * dt)), 0, np.inf)[0]


fig, ax = plt.subplots(figsize=(6.4, 4.2))
Lf = np.linspace(1, 14, 200)
for key, kind, dt, c, col, lab in [("naive_0.2", "naive", 0.2, 1.0, C1, r"no guide, $\Delta\tau=0.2$"),
                                   ("naive_0.1", "naive", 0.1, 1.0, C2, r"no guide, $\Delta\tau=0.1$"),
                                   ("gauss_0.2", "gauss", 0.2, 1 - 2 * a_g * 0.2, C3,
                                    r"Gaussian guide (no cusp), $\Delta\tau=0.2$")]:
    arr = d[key]
    n, cnt = arr[0], arr[1:-1]
    m = cnt > 0
    pe = cnt[m] / n
    err = np.sqrt(cnt[m]) / n
    ax.errorbar(L[m], pe, yerr=err, fmt="o", ms=5, color=col, mec="white", mew=1.0, elinewidth=1, label=lab)
    pref = (4 * np.pi / 3) * (rho[kind](0.0) + rho_end(rho[kind], dt, c))
    ax.plot(Lf, pref * (dt / (2 * Lf))**3, color=col, lw=1.2, alpha=0.9)
ax.axvline(0.12, color=INK2, lw=1.0)
ax.text(0.135, 1.2e-3, "cusp-correct guide:\nevery weight has\nln W < 0.12", fontsize=8.5, color=INK2, va="top")
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlim(0.1, 15)
ax.set_xlabel(r"$\ln W$")
ax.set_ylabel(r"$P(w > W)$, one DMC step")
ax.set_title(r"Branching-factor tail: points sampled, lines $\propto(\Delta\tau/2\ln W)^3$", loc="left",
             fontsize=10, color=INK)
ax.legend(loc="lower left", fontsize=8.5, bbox_to_anchor=(0.02, 0.0))
fig.tight_layout()
save(fig, "fig2-branching-tail")

# ------------------------------------------------------------------ fig 3
d4 = np.load("check4_guided_dmc.npz")
cr, gr = d4["cusp_rows"], d4["gauss_rows"]
rmix, rvmc, evmc = d4["cusp_refs"]
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.0, 3.9))
x, y, s = cr[:, 0], cr[:, 1], cr[:, 2]
W = 1 / s**2
A = np.vander(x, 3, increasing=True)
cov = np.linalg.inv(A.T @ (A * W[:, None]))
coef = cov @ (A.T @ (W * y))
xf = np.linspace(0, 0.34, 100)
ax1.axhline(-0.5, color=INK2, lw=1.0)
ax1.plot(xf, coef[0] + coef[1] * xf + coef[2] * xf**2, color=C1, lw=1.2)
ax1.errorbar(x, y, yerr=s, fmt="o", ms=6, color=C1, mec="white", mew=1.2, label="cusp-correct guide")
g_ok = ~np.isnan(gr[:, 1])
ax1.errorbar(gr[g_ok, 0], gr[g_ok, 1], yerr=gr[g_ok, 2], fmt="s", ms=6, color=C2, mec="white", mew=1.2,
             label="Gaussian guide (runs that finished)")
for xx in gr[~g_ok, 0]:
    ax1.plot([xx], [-0.4925], marker="x", color=C2, ms=7, mew=1.6)
ax1.text(0.185, -0.4932, "Gaussian guide: population\nexplosion, run aborted (x)", fontsize=8, color=INK2, va="top")
ax1.set_ylim(-0.508, -0.491)
ax1.set_xlabel(r"time step $\Delta\tau$ (a.u.)")
ax1.set_ylabel(r"$E_{\rm mix}$ (hartree)")
ax1.set_title(r"(a) energy: exact $-1/2$ recovered as $\Delta\tau\to0$", loc="left", fontsize=10, color=INK)
ax1.legend(loc="lower right", fontsize=8.5)

ax2.errorbar(cr[:, 0], cr[:, 3], yerr=cr[:, 4], fmt="o", ms=6, color=C1, mec="white", mew=1.2,
             label=r"DMC mixed $\langle r\rangle$")
for val, lab, yoff in [(rvmc, r"VMC $\langle r\rangle_{\Psi_T}$", 0.008), (rmix, r"mixed, by quadrature", 0.008),
                       (2 * cr[-1, 3] - rvmc, r"extrapolated $2\langle r\rangle_{\rm mix}-\langle r\rangle_{\rm VMC}$", -0.022),
                       (1.5, r"exact $\langle r\rangle_{1s}=3/2$", 0.008)]:
    ax2.axhline(val, color=INK2 if lab.startswith("exact") else GRID if False else INK2,
                lw=1.4 if lab.startswith("exact") else 0.8)
    ax2.text(0.335, val + yoff, lab, fontsize=8, color=INK2, ha="right")
ax2.set_ylim(1.43, 1.86)
ax2.set_xlim(0, 0.34)
ax2.set_xlabel(r"time step $\Delta\tau$ (a.u.)")
ax2.set_ylabel(r"$\langle r\rangle$ (bohr)")
ax2.set_title(r"(b) radius: the mixed estimate is not the pure one", loc="left", fontsize=10, color=INK)
ax2.legend(loc="center left", fontsize=8.5, bbox_to_anchor=(0.0, 0.62))
fig.tight_layout()
save(fig, "fig3-dmc-pilot")

# ------------------------------------------------------------------ fig 4
fig, ax = plt.subplots(figsize=(6.0, 3.6))
rr = np.linspace(0, 6, 400)
ax.plot(rr, np.exp(-2 * rr) / np.pi, color=C1, label=r"$|\psi_{1s}|^2$, per unit volume")
ax.plot(rr, 4 * rr**2 * np.exp(-2 * rr), color=C2, label=r"$4\pi r^2|\psi_{1s}|^2$, per unit radius")
ax.axvline(1.0, color=INK2, lw=0.8)
ax.axvline(1.5, color=INK2, lw=0.8)
ax.text(1.04, 0.24, "mode\nr = 1", fontsize=8, color=INK2)
ax.text(1.54, 0.12, r"$\langle r\rangle = 3/2$", fontsize=8, color=INK2)
ax.set_xlabel(r"$r$ (bohr)")
ax.set_ylabel("density")
ax.set_title("Same state, two densities: the measure decides the picture", loc="left", fontsize=10, color=INK)
ax.legend(loc="upper right", fontsize=8.5)
fig.tight_layout()
save(fig, "fig4-radial-measure")
print("figures written")
