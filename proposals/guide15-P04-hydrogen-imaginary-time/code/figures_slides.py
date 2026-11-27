"""
figures_slides.py -- single-panel, larger-type versions of figures 1a, 1b, 2 and 3 for the
slide deck. Same data and computations as figures.py; only layout and type size differ.
"""
import numpy as np
import mpmath as mp
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import integrate, special

C1, C2, C3 = "#2a78d6", "#eb6834", "#1baf7a"
INK, INK2, GRID, BG = "#14213d", "#4a5568", "#e4e3df", "#ffffff"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 14, "axes.edgecolor": INK2, "axes.labelcolor": INK,
    "xtick.color": INK2, "ytick.color": INK2, "axes.grid": True, "grid.color": GRID,
    "grid.linewidth": 0.8, "axes.spines.top": False, "axes.spines.right": False,
    "legend.frameon": False, "lines.linewidth": 2.4, "savefig.bbox": "tight",
    "figure.facecolor": BG, "axes.facecolor": BG,
})
OUT = "../figures/slides/"
mp.mp.dps = 30


def log10_I(a, delta):
    f = lambda rr: rr**2 * mp.e**(a / rr)
    pts = [mp.mpf(delta)]
    while pts[-1] < 1:
        pts.append(min(pts[-1] * 2, mp.mpf(1)))
    return float(mp.log10(mp.quad(f, pts)))


# 1a
fig, ax = plt.subplots(figsize=(7.2, 5.0))
deltas = np.logspace(-1, -3.3, 60)
for a, col in [(0.2, C1), (0.1, C2), (0.05, C3)]:
    ax.plot(deltas, [log10_I(a, d) for d in deltas], color=col, label=fr"$\Delta\tau = {a}$")
ax.set_xscale("log"); ax.invert_xaxis(); ax.set_ylim(-1, 40)
ax.set_xlabel(r"inner cutoff $\delta$ (bohr)")
ax.set_ylabel(r"$\log_{10}\int_\delta^1 r^2 e^{\Delta\tau/r}\,dr$")
ax.legend(loc="upper left")
ax.annotate("looks converged", xy=(0.05, 0.0), xytext=(0.07, 9), color=INK2, fontsize=13,
            arrowprops=dict(arrowstyle="-", color=INK2, lw=1))
fig.tight_layout(); fig.savefig(OUT + "slide-fig1a.png", dpi=200); plt.close(fig)

# 1b
def Veff(rr, tau):
    if rr == 0:
        return -np.sqrt(2 * np.pi / tau)
    return integrate.quad(lambda u: -special.erf(rr / np.sqrt(2 * u * (tau - u) / tau)) / rr, 0, tau, limit=200)[0] / tau

fig, ax = plt.subplots(figsize=(7.2, 5.0))
r = np.linspace(1e-3, 3.0, 500)
ax.plot(r, -1 / r, color=INK2, lw=1.4, label=r"bare $-1/r$")
for tau, col in [(0.05, C1), (0.2, C2), (0.5, C3)]:
    rr = np.concatenate([[0.0], r])
    ax.plot(rr, [Veff(x, tau) for x in rr], color=col, label=fr"path-averaged, $\Delta\tau={tau}$")
    ax.plot([0], [-np.sqrt(2 * np.pi / tau)], "o", ms=8, color=col, mec="white", mew=2)
ax.set_ylim(-13, 0.3); ax.set_xlim(-0.05, 3)
ax.set_xlabel(r"$r$ (bohr)"); ax.set_ylabel(r"potential (hartree)")
ax.legend(loc="lower right", fontsize=13)
fig.tight_layout(); fig.savefig(OUT + "slide-fig1b.png", dpi=200); plt.close(fig)

# 2
d = np.load("check3_branching_tail.npz")
L = d["thresholds"]
a_g = 8 / (9 * np.pi)
Zg = 4 * np.pi * integrate.quad(lambda x: x**2 * np.exp(-a_g * x**2 - x), 0, np.inf)[0]
rho = {"naive": lambda x: np.exp(-x) / (8 * np.pi), "gauss": lambda x: np.exp(-a_g * x**2 - x) / Zg}
rho_end = lambda f, dt, c: integrate.quad(lambda x: 4 * np.pi * x**2 * f(x) * (2 * np.pi * dt)**-1.5
                                          * np.exp(-(c * x)**2 / (2 * dt)), 0, np.inf)[0]
fig, ax = plt.subplots(figsize=(7.6, 5.4))
Lf = np.linspace(1, 14, 200)
for key, kind, dt, c, col, lab in [("naive_0.2", "naive", 0.2, 1.0, C1, r"no guide, $\Delta\tau=0.2$"),
                                   ("naive_0.1", "naive", 0.1, 1.0, C2, r"no guide, $\Delta\tau=0.1$"),
                                   ("gauss_0.2", "gauss", 0.2, 1 - 2 * a_g * 0.2, C3, r"Gaussian guide, $\Delta\tau=0.2$")]:
    arr = d[key]; n, cnt = arr[0], arr[1:-1]; m = cnt > 0
    ax.errorbar(L[m], cnt[m] / n, yerr=np.sqrt(cnt[m]) / n, fmt="o", ms=7, color=col, mec="white", mew=1.2,
                elinewidth=1.2, label=lab)
    pref = (4 * np.pi / 3) * (rho[kind](0.0) + rho_end(rho[kind], dt, c))
    ax.plot(Lf, pref * (dt / (2 * Lf))**3, color=col, lw=1.4)
ax.axvline(0.12, color=INK2, lw=1.2)
ax.text(0.135, 1.2e-3, "cusp-correct guide:\nevery ln W < 0.12", fontsize=13, color=INK2, va="top")
ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlim(0.1, 15)
ax.set_xlabel(r"$\ln W$"); ax.set_ylabel(r"$P(w > W)$ in one step")
ax.legend(loc="lower left", fontsize=12.5)
fig.tight_layout(); fig.savefig(OUT + "slide-fig2.png", dpi=200); plt.close(fig)
print("slide figures written")
