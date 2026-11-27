"""
figures_slides_v3.py -- the Beamer-deck figures redrawn for the 1920x1080 Slides deck (third version).
Same data and construction as figures_beamer.py; larger figure and fonts, saved as PNG at 200 dpi
(shown at half size, so 18 pt labels appear at about 25 px), transparent background.
Same palette as the other figures: categorical slots 1-3 (blue, orange, aqua), validated all-pairs.
  radial-probability.pdf   P_nl(r) = r^2 R_nl^2 for 1s, 2s, 2p (atomic units)
  kinetic-vs-potential.pdf the estimate E(r) = 1/(2 r^2) - 1/r, minimum at r = 1, E = -1/2
  primitive-plateau.pdf    log10 of int_delta^1 r^2 exp(dtau/r) dr against delta (as figure 3a of the proposal)
  smeared-potential.pdf    the bridge-averaged diagonal potential (as figure 3b)
  bridge-average.pdf       free Brownian bridges across one slice (as figure 5, larger labels)
"""
import numpy as np
import mpmath as mp
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import integrate, special

C1, C2, C3 = "#2a78d6", "#eb6834", "#1baf7a"
INK, INK2, GRID = "#14213d", "#4a5568", "#e4e3df"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "mathtext.fontset": "cm", "font.size": 18,
    "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6, "axes.spines.top": False,
    "axes.spines.right": False, "legend.frameon": False, "lines.linewidth": 3.0, "savefig.bbox": "tight", "savefig.transparent": True, "savefig.dpi": 200,
})
OUT = "../figures/slides-v3/"
import os
os.makedirs(OUT, exist_ok=True)
SIZE = (7.0, 4.8)

# radial probability densities
r = np.linspace(0, 16, 800)
R10 = 2 * np.exp(-r)
R20 = (1 - r / 2) * np.exp(-r / 2) / np.sqrt(2)
R21 = r * np.exp(-r / 2) / (2 * np.sqrt(6))
fig, ax = plt.subplots(figsize=SIZE)
for R, col, lab in [(R10, C1, "1s"), (R20, C2, "2s"), (R21, C3, "2p")]:
    ax.plot(r, r**2 * R**2, color=col, label=lab)
ax.set_xlabel(r"$r/a_0$")
ax.set_ylabel(r"$r^2|R_{n\ell}|^2$")
ax.set_xlim(0, 16)
ax.legend(loc="upper right")
ax.annotate(r"$\langle r\rangle_{1s}=\frac{3}{2}a_0$", xy=(1.5, 0.45), xytext=(3.2, 0.48), color=INK2, fontsize=16,
            arrowprops=dict(arrowstyle="-", color=INK2, lw=1.2))
fig.tight_layout(); fig.savefig(OUT + "radial-probability.png"); plt.close(fig)

# kinetic versus potential estimate
rr = np.linspace(0.12, 5, 600)
fig, ax = plt.subplots(figsize=SIZE)
ax.plot(rr, 1 / (2 * rr**2), color=C1, label=r"kinetic $\hbar^2/2\mu r^2$")
ax.plot(rr, -1 / rr, color=C2, label=r"potential $-e^2/r$")
ax.plot(rr, 1 / (2 * rr**2) - 1 / rr, color=INK, lw=3.6, label="sum")
ax.plot([1], [-0.5], "o", ms=10, color=INK, mec="white", mew=2, zorder=5)
ax.annotate(r"minimum at $r=a_0$, $E=-\frac{1}{2}$ hartree", xy=(1, -0.5), xytext=(1.6, -1.55), color=INK2,
            fontsize=16, arrowprops=dict(arrowstyle="-", color=INK2, lw=1.2))
ax.axhline(0, color=INK2, lw=0.6)
ax.set_ylim(-2.2, 2.2); ax.set_xlim(0, 5)
ax.set_xlabel(r"size of the region $r/a_0$")
ax.set_ylabel("energy (hartree)")
ax.legend(loc="upper right", fontsize=16)
fig.tight_layout(); fig.savefig(OUT + "kinetic-vs-potential.png"); plt.close(fig)

# primitive plateau
mp.mp.dps = 30
def log10_I(a, d):
    pts = [mp.mpf(d)]
    while pts[-1] < 1:
        pts.append(min(pts[-1] * 2, mp.mpf(1)))
    return float(mp.log10(mp.quad(lambda x: x**2 * mp.e**(a / x), pts)))
fig, ax = plt.subplots(figsize=SIZE)
ds = np.logspace(-1, -3.3, 50)
for a, col in [(0.2, C1), (0.1, C2), (0.05, C3)]:
    ax.plot(ds, [log10_I(a, d) for d in ds], color=col, label=fr"$\Delta\tau={a}$")
ax.set_xscale("log"); ax.invert_xaxis(); ax.set_ylim(-1, 40)
ax.set_xlabel(r"inner cutoff $\delta/a_0$")
ax.set_ylabel(r"$\log_{10}\int_\delta^1 r^2e^{\Delta\tau/r}dr$")
ax.legend(loc="upper left", fontsize=16)
fig.tight_layout(); fig.savefig(OUT + "primitive-plateau.png"); plt.close(fig)

# smeared potential
def Veff(x, tau):
    if x == 0:
        return -np.sqrt(2 * np.pi / tau)
    return integrate.quad(lambda u: -special.erf(x / np.sqrt(2 * u * (tau - u) / tau)) / x, 0, tau, limit=200)[0] / tau
fig, ax = plt.subplots(figsize=SIZE)
x = np.linspace(1e-3, 3, 300)
ax.plot(x, -1 / x, color=INK2, lw=1.0, label=r"$-1/r$")
for tau, col in [(0.05, C1), (0.2, C2), (0.5, C3)]:
    xx = np.concatenate([[0.0], x])
    ax.plot(xx, [Veff(v, tau) for v in xx], color=col, label=fr"averaged, $\Delta\tau={tau}$")
ax.set_ylim(-13, 0.3); ax.set_xlim(-0.05, 3)
ax.set_xlabel(r"$r/a_0$"); ax.set_ylabel("potential (hartree)")
ax.legend(loc="lower right", fontsize=15)
fig.tight_layout(); fig.savefig(OUT + "smeared-potential.png"); plt.close(fig)
# bridges across one slice (same construction and seed as figures_bridge.py)
rng = np.random.default_rng(7)
dt, x0, x1, n = 0.2, 0.18, 0.75, 400
u = np.linspace(0, dt, n + 1)
mean = x0 + (u / dt) * (x1 - x0)
sig = np.sqrt(u * (dt - u) / dt)
dW = rng.normal(0, np.sqrt(dt / n), size=(14, n))
W = np.concatenate([np.zeros((14, 1)), np.cumsum(dW, axis=1)], axis=1)
B = mean[None, :] + W - (u / dt)[None, :] * W[:, -1:]
fig, ax = plt.subplots(figsize=(7.0, 5.2))
ax.grid(False)
ax.fill_between(u, mean - 2 * sig, mean + 2 * sig, color=C1, alpha=0.12, lw=0)
for b in B:
    ax.plot(u, b, color=C1, lw=1.2, alpha=0.55)
ax.plot(u, mean, color=INK2, lw=1.0, ls=(0, (4, 3)))
ax.axhline(0, color=INK2, lw=1.2)
ax.text(dt * 1.02, 0.03, "nucleus", va="bottom", ha="left", color=INK2, fontsize=16)
for (xx, yy) in [(0, x0), (dt, x1)]:
    ax.plot([xx], [yy], "o", ms=14, color=INK, mec="white", mew=2, zorder=5)
ax.text(-0.008, x0, r"$\mathbf{r}$", ha="right", va="center", color=INK, fontsize=20)
ax.text(dt + 0.008, x1, r"$\mathbf{r}'$", ha="left", va="center", color=INK, fontsize=20)
ax.annotate("primitive: V at the\ntwo beads only", xy=(0.003, x0 + 0.03), xytext=(0.02, 1.15),
            color=INK2, fontsize=16, arrowprops=dict(arrowstyle="-", color=INK2, lw=1.2))
ax.annotate("Jensen: V averaged\nover the band", xy=(0.13, mean[260] - 1.6 * sig[260]), xytext=(0.105, -0.45),
            color=INK2, fontsize=16, arrowprops=dict(arrowstyle="-", color=INK2, lw=1.2))
ax.set_xlim(-0.035, dt * 1.22); ax.set_ylim(-0.6, 1.45)
ax.set_xticks([0, dt]); ax.set_xticklabels([r"$0$", r"$\Delta\tau$"])
ax.set_xlabel("imaginary time within one slice"); ax.set_ylabel("position (bohr)")
fig.tight_layout(); fig.savefig(OUT + "bridge-average.png"); plt.close(fig)
print("slides v3 figures written")
