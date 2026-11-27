"""
figures_bridge.py -- Figure 5: what the Kole-De Raedt slice weight averages over.
One slice of length dtau between beads at x and x' (one Cartesian component).
Free Brownian bridges between the beads are sampled (fixed seed); the shaded band is
the bridge mean +- 2 standard deviations, sigma_u^2 = u (dtau - u)/dtau.
The primitive weight uses V only at the two beads; the Jensen weight uses the average
of V over all bridges (Section 5 of the proposal).
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

C1, C2 = "#2a78d6", "#eb6834"
INK, INK2, GRID = "#14213d", "#4a5568", "#e4e3df"
rng = np.random.default_rng(7)
dt, x0, x1 = 0.2, 0.18, 0.75
n = 400
u = np.linspace(0, dt, n + 1)
mean = x0 + (u / dt) * (x1 - x0)
sig = np.sqrt(u * (dt - u) / dt)

def bridges(k):
    dW = rng.normal(0, np.sqrt(dt / n), size=(k, n))
    W = np.concatenate([np.zeros((k, 1)), np.cumsum(dW, axis=1)], axis=1)
    B = W - (u / dt)[None, :] * W[:, -1:]
    return mean[None, :] + B

for name, size, fs in [("fig5-bridge-average", (7.4, 4.0), 10), ("slides/slide-fig5", (7.6, 4.6), 13)]:
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": fs, "axes.edgecolor": INK2,
                         "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                         "axes.spines.top": False, "axes.spines.right": False, "savefig.bbox": "tight"})
    fig, ax = plt.subplots(figsize=size)
    ax.fill_between(u, mean - 2 * sig, mean + 2 * sig, color=C1, alpha=0.12, lw=0)
    for b in bridges(14):
        ax.plot(u, b, color=C1, lw=0.8, alpha=0.55)
    ax.plot(u, mean, color=INK2, lw=1.2, ls=(0, (4, 3)))
    ax.axhline(0, color=INK2, lw=1.4)
    ax.text(dt * 1.03, 0.03, "nucleus", va="bottom", ha="left", color=INK2, fontsize=fs - 1)
    for (xx, yy) in [(0, x0), (dt, x1)]:
        ax.plot([xx], [yy], "o", ms=10, color=INK, mec="white", mew=1.5, zorder=5)
    ax.text(-0.006, x0, r"$\mathbf{r}_k$", ha="right", va="center", color=INK, fontsize=fs + 1)
    ax.text(dt + 0.006, x1, r"$\mathbf{r}_{k+1}$", ha="left", va="center", color=INK, fontsize=fs + 1)
    ax.annotate("primitive weight:\nV evaluated only at the two beads", xy=(0.002, x0 + 0.02), xytext=(0.03, 1.2),
                color=INK2, fontsize=fs - 1, arrowprops=dict(arrowstyle="-", color=INK2, lw=0.8))
    ax.annotate("Jensen weight (Kole and De Raedt):\nV averaged over all free paths\nbetween the beads (shaded band)",
                xy=(0.13, mean[260] - 1.6 * sig[260]), xytext=(0.115, -0.42),
                color=INK2, fontsize=fs - 1, arrowprops=dict(arrowstyle="-", color=INK2, lw=0.8))
    ax.set_xlim(-0.03, dt * 1.18)
    ax.set_ylim(-0.55, 1.45)
    ax.set_xticks([0, dt / 2, dt])
    ax.set_xticklabels([r"$\tau_k$", "", r"$\tau_k+\Delta\tau$"])
    ax.set_xlabel("imaginary time within one slice")
    ax.set_ylabel("position (bohr)")
    fig.tight_layout()
    fig.savefig("../figures/" + name + ".png", dpi=220)
    if not name.startswith("slides"):
        fig.savefig("../figures/" + name + ".pdf")
    plt.close(fig)
print("figure 5 written")
