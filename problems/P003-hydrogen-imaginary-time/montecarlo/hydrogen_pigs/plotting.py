"""
Figures for the Monte Carlo results (matplotlib).

Each function draws one figure from plain arrays, so it can be reused with new runs;
scripts/make_figures.py loads the stored results and calls them. Conventions:
  * colours by role, never by rank: series 1 blue, series 2 orange, series 3 aqua
    (the three slots of the reference palette that pass the colour-blindness checks
    for every pair); a marker shape always goes with the colour, because aqua has
    low contrast on white
  * exact values in black (dotted), deterministic predictions dashed or grey
  * one y-axis per panel; residual panels below the main panel when needed
"""
import numpy as np
import matplotlib
import matplotlib.pyplot as plt

BLUE, ORANGE, AQUA = "#2a78d6", "#eb6834", "#1baf7a"
INK, INK2, GREY, LIGHT = "#0b0b0b", "#52514e", "#8a8984", "#d9d8d3"
SERIES = [(BLUE, "o"), (ORANGE, "s"), (AQUA, "^")]

STYLE = {
    "font.size": 8, "font.family": "serif", "axes.linewidth": 0.6,
    "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
    "xtick.major.width": 0.6, "ytick.major.width": 0.6, "lines.linewidth": 1.0,
    "legend.frameon": False, "legend.fontsize": 6.5, "savefig.dpi": 200,
    "axes.spines.top": False, "axes.spines.right": False,
}


def use_style():
    matplotlib.rcParams.update(STYLE)


def save(fig, path_without_extension):
    for ext in ("png", "pdf"):
        fig.savefig(f"{path_without_extension}.{ext}", bbox_inches="tight")
    plt.close(fig)


# --------------------------------------------------------------- 1. energy vs dtau
def energy_vs_dtau(sweeps, curves, exact=-0.5):
    """sweeps: list of dicts with keys label, dtau, energy, error, predicted (same points),
    fit (callable or None), curve_key (key into curves for the T -> inf prediction).
    curves: dict with 'dtau', 'E_eig' and the curve_keys. Returns the figure."""
    fig, (ax, axz) = plt.subplots(2, 1, figsize=(3.4, 3.4), sharex=True,
                                  gridspec_kw=dict(height_ratios=[2.4, 1], hspace=0.08))
    cx = np.array(curves["dtau"])
    ax.axhline(exact, color=INK, lw=0.6, ls=":")
    ax.plot(cx, curves["E_eig"], color=GREY, lw=1.0, label=r"$-\ln\lambda_0/\Delta\tau$ (eigenvalue)")
    xx = np.linspace(0, 0.52, 80)
    for (col, mk), s in zip(SERIES, sweeps):
        ax.plot(cx, curves[s["curve_key"]], color=col, lw=0.8, ls="--")
        if s.get("fit") is not None:
            ax.plot(xx, s["fit"](xx), color=col, lw=0.5, alpha=0.8)
        ax.errorbar(s["dtau"], s["energy"], yerr=s["error"], fmt=mk, ms=3.5, color=col,
                    mfc="white", mew=0.9, capsize=1.5, elinewidth=0.7, label=s["label"])
        z = (np.asarray(s["energy"]) - np.asarray(s["predicted"]))/np.asarray(s["error"])
        axz.plot(s["dtau"], z, mk, ms=3.5, color=col, mfc="white", mew=0.9)
    ax.set_ylabel("energy (hartree)")
    ax.legend(loc="upper left")
    ax.text(0.515, exact + 0.0004, "exact", color=INK2, fontsize=6.5, ha="right", va="bottom")
    axz.axhspan(-2, 2, color=LIGHT, alpha=0.5, lw=0)
    axz.axhline(0, color=INK, lw=0.5)
    axz.set_ylim(-3.5, 3.5)
    axz.set_ylabel(r"$z$ vs prediction")
    axz.set_xlabel(r"$\Delta\tau$ (hartree$^{-1}$)")
    axz.set_xlim(0, 0.53)
    return fig


# --------------------------------------------------------------- 2. radial histogram
def radial_histogram(edges, mc_fraction, mc_error, predicted, exact, dtau_label):
    """Bin fractions (without the overflow bin) of the middle bead vs prediction and exact."""
    width = edges[1] - edges[0]
    centres = 0.5*(edges[:-1] + edges[1:])
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(3.4, 3.2), sharex=True,
                                 gridspec_kw=dict(height_ratios=[2.2, 1], hspace=0.08))
    rr = np.linspace(0, edges[-1], 400)
    a1.plot(rr, 4*rr**2*np.exp(-2*rr), color=INK, lw=0.8, label=r"exact $4r^2e^{-2r}$")
    a1.step(edges, np.append(predicted, predicted[-1])/width, where="post", color=GREY, lw=0.8,
            label=rf"predicted, $\Delta\tau={dtau_label}$")
    a1.errorbar(centres, mc_fraction/width, yerr=mc_error/width, fmt="o", ms=2.6, color=BLUE,
                mfc="white", mew=0.8, elinewidth=0.6, capsize=0, label="Monte Carlo, middle bead")
    a1.set_ylabel(r"$P(r)$ (bohr$^{-1}$)")
    a1.legend()
    ok = mc_error > 0
    safe = np.where(ok, mc_error, 1.0)
    a2.axhspan(-2, 2, color=LIGHT, alpha=0.5, lw=0)
    a2.axhline(0, color=INK, lw=0.5)
    a2.plot(centres[ok], ((mc_fraction - predicted)/safe)[ok], "o", ms=2.6, color=BLUE,
            mfc="white", mew=0.8, label="vs predicted")
    a2.plot(centres[ok], ((mc_fraction - exact)/safe)[ok], "s", ms=2.4, color=ORANGE,
            mfc="white", mew=0.8, label="vs exact")
    a2.set_ylabel(r"residual / $\sigma$")
    a2.set_xlabel(r"$r$ (bohr)")
    a2.set_xlim(0, 8)
    a2.set_ylim(-4.5, 6.5)
    a2.legend(ncol=2, loc="upper right", handletextpad=0.2, columnspacing=1.0)
    return fig


# --------------------------------------------------------------- 3. sampled paths
def sampled_paths(paths, dtau, highlight=0):
    """paths: (n_chains, M+1, 3) final configurations. Left: one path projected on the
    x-y plane, coloured by imaginary time. Right: |x_k| against imaginary time for all
    chains (grey) with the highlighted chain in blue; the end beads carry Psi_T, the
    middle bead is where the pure estimators are measured."""
    n_chains, n_beads, _ = paths.shape
    tau = dtau*np.arange(n_beads)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.0, 3.0), gridspec_kw=dict(width_ratios=[1, 1.35], wspace=0.45))
    p = paths[highlight]
    cmap = matplotlib.colors.LinearSegmentedColormap.from_list("tau", ["#9ec5f4", "#104281"])
    a1.plot(p[:, 0], p[:, 1], color=LIGHT, lw=0.6, zorder=1)
    sc = a1.scatter(p[:, 0], p[:, 1], c=tau, cmap=cmap, s=7, zorder=2, linewidths=0)
    a1.plot([0], [0], "+", color=INK, ms=9, mew=1.2, zorder=3)
    a1.set_title("one sampled path, x-y projection (+ nucleus)", fontsize=7, color=INK2)
    lim = 1.1*np.max(np.abs(p[:, :2])) + 0.2
    a1.set_xlim(-lim, lim); a1.set_ylim(-lim, lim); a1.set_aspect("equal")
    a1.set_xlabel("x (bohr)"); a1.set_ylabel("y (bohr)")
    cb = fig.colorbar(sc, ax=a1, fraction=0.046, pad=0.03)
    cb.set_label(r"$k\Delta\tau$", fontsize=7)
    cb.outline.set_linewidth(0.4)
    r = np.linalg.norm(paths, axis=2)
    for c in range(n_chains):
        if c != highlight:
            a2.plot(tau, r[c], color=LIGHT, lw=0.6)
    a2.plot(tau, r[highlight], color=BLUE, lw=0.9)
    mid = n_beads//2
    top = 1.18*r.max()
    a2.set_ylim(0, top)
    a2.axvline(tau[mid], color=INK2, lw=0.5, ls="--")
    a2.text(tau[mid], 0.985*top, " middle bead\n (pure estimators)", fontsize=6.5, color=INK2, va="top")
    a2.text(tau[0], 0.985*top, r" end bead: $\Psi_T$", fontsize=6.5, color=INK2, va="top")
    a2.set_title("blue: the path on the left; grey: the other chains", fontsize=7, color=INK2)
    a2.set_xlabel(r"imaginary time $k\Delta\tau$ (hartree$^{-1}$)")
    a2.set_ylabel(r"$|\mathbf{x}_k|$ (bohr)")
    a2.set_xlim(0, tau[-1])
    return fig


# --------------------------------------------------------------- 4. slice potential
def slice_potential(r, potentials, labels, dtaus):
    """The potential seen by one slice, I(x, x; dtau)/dtau for both beads at distance r,
    against -1/r. potentials: list of arrays (one per dtau)."""
    fig, ax = plt.subplots(figsize=(3.4, 2.6))
    ax.plot(r, -1/r, color=INK, lw=0.9, label=r"$V=-1/r$ (primitive weight)")
    for (col, mk), U, lab, dt in zip(SERIES, potentials, labels, dtaus):
        ax.plot(r, U, color=col, lw=1.1, label=lab)
        ax.plot([0], [-np.sqrt(2*np.pi/dt)], mk, color=col, ms=4, mfc="white", mew=0.9, clip_on=False)
    ax.set_xlim(0, 2.5)
    ax.set_ylim(-15.5, 0)
    ax.set_xlabel(r"$r$ (bohr)")
    ax.set_ylabel(r"$I(\mathbf{x},\mathbf{x};\Delta\tau)/\Delta\tau$ (hartree)")
    ax.legend(loc="lower right")
    ax.text(0.04, -0.6, r"markers: bound $-\sqrt{2\pi/\Delta\tau}$ at $r=0$", fontsize=6.5, color=INK2)
    return fig


# --------------------------------------------------------------- 5. z-scores
def z_scores(groups, flagged=None):
    """groups: dict observable-label -> array of z values. flagged: (label, z, note)."""
    fig, ax = plt.subplots(figsize=(3.4, 2.4))
    labels = list(groups)
    ax.axvspan(-2, 2, color=LIGHT, alpha=0.5, lw=0)
    for x in (-3, 3):
        ax.axvline(x, color=INK2, lw=0.5, ls="--")
    ax.axvline(0, color=INK, lw=0.5)
    rng = np.random.default_rng(0)
    for i, lab in enumerate(labels):
        z = np.asarray(groups[lab])
        ax.plot(z, i + 0.12*rng.uniform(-1, 1, len(z)), "o", ms=3.2, color=BLUE, mfc="white", mew=0.8)
    if flagged:
        lab, z, note = flagged
        i = labels.index(lab)
        # the note sits in the empty band below the flagged row, clear of the points
        ax.annotate(note.replace("\n", " "), (z, i), xytext=(z + 0.25, i - 0.5), textcoords="data",
                    fontsize=6.0, color=INK2, va="center",
                    arrowprops=dict(arrowstyle="-", color=INK2, lw=0.5))
    ax.set_yticks(range(len(labels)))
    ax.set_yticklabels(labels)
    ax.set_xlim(-4.2, 4.2)
    ax.set_ylim(-0.6, len(labels) - 0.4)
    ax.set_xlabel(r"$z$ = (Monte Carlo $-$ exact finite-$\Delta\tau$ prediction) / $\sigma$")
    n = sum(len(v) for v in groups.values())
    ax.set_title(f"{n} comparisons; shaded: $|z|<2$, dashed: $|z|=3$", fontsize=7, color=INK2)
    return fig


# --------------------------------------------------------------- 6. primitive divergence
def primitive_divergence(eta, energy, kdr_energy, dtau_label):
    fig, ax = plt.subplots(figsize=(3.4, 2.5))
    eta = np.asarray(eta); energy = np.asarray(energy)
    ax.loglog(eta, -energy, "o-", color=ORANGE, ms=3.5, mfc="white", mew=0.9, lw=0.9,
              label=r"primitive weight, cutoff $\eta$")
    xx = np.geomspace(eta.min(), eta.max(), 50)
    ax.loglog(xx, 1/xx, color=INK2, lw=0.6, ls="--", label=r"$1/\eta$")
    ax.axhline(-kdr_energy, color=BLUE, lw=1.0, label="Kole–De Raedt weight (no cutoff)")
    ax.axhline(0.5, color=INK, lw=0.6, ls=":")
    ax.invert_xaxis()
    ax.text(0.98, 0.07, "exact: 0.5", transform=ax.transAxes, fontsize=6.5, color=INK2, ha="right")
    ax.text(0.97, 0.62, r"$\eta\,E_{\rm eig}\to-1$", transform=ax.transAxes, fontsize=6.5,
            color=INK2, ha="right", va="top")
    ax.set_xlabel(r"cutoff radius $\eta$ (bohr)")
    ax.set_ylabel(rf"$-E_{{\rm eig}}$ (hartree), $\Delta\tau={dtau_label}$")
    ax.legend(loc="upper left")
    return fig


# --------------------------------------------------------------- 7. mixed vs pure
def mixed_vs_pure(dtau, r_end, r_end_err, r_mid, r_mid_err, pred_end, pred_mid, curve_dtau,
                  curve_mid, alpha):
    fig, ax = plt.subplots(figsize=(3.4, 2.6))
    ax.axhline(1.5, color=INK, lw=0.6, ls=":")
    ax.text(0.005, 1.497, r"exact $\langle r\rangle = 3/2$", fontsize=6.5, color=INK2, va="top")
    lim = 3/(1 + alpha)
    ax.axhline(lim, color=ORANGE, lw=0.6, ls=":")
    ax.text(0.005, lim - 0.003, rf"mixed limit $3/(1+\alpha)={lim:.3f}$", fontsize=6.5, color=INK2, va="top")
    ax.plot(curve_dtau, curve_mid, color=BLUE, lw=0.8, ls="--")
    ax.errorbar(dtau, r_mid, yerr=r_mid_err, fmt="o", ms=3.5, color=BLUE, mfc="white", mew=0.9,
                capsize=1.5, elinewidth=0.7, label="middle bead (pure)")
    ax.errorbar(dtau, r_end, yerr=r_end_err, fmt="s", ms=3.5, color=ORANGE, mfc="white", mew=0.9,
                capsize=1.5, elinewidth=0.7, label="end beads (mixed)")
    ax.plot(dtau, pred_mid, "_", color=BLUE, ms=8, mew=1.0)
    ax.plot(dtau, pred_end, "_", color=ORANGE, ms=8, mew=1.0)
    ax.plot([], [], "_", color=INK2, ms=8, mew=1.0, label="exact prediction, same run")
    ax.plot([], [], "--", color=BLUE, lw=0.8, label=r"pure, $T\to\infty$")
    ax.set_xlim(0, 0.27)
    ax.set_ylim(1.48, 1.70)
    ax.set_xlabel(r"$\Delta\tau$ (hartree$^{-1}$)")
    ax.set_ylabel(r"$\langle r\rangle$ estimate (bohr)")
    ax.legend(loc="center right")
    return fig


# --------------------------------------------------------------- 8. diagnostics
def diagnostics(block_means, observable, block_size, curves_by_run, chains=(0, 1, 2)):
    """Left: block averages of one observable for a few chains, with the running mean of
    all chains. Right: blocking curves (error at block length L over the chain-mean
    error) for several runs; a plateau at 1 means the quoted errors are right."""
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.8, 2.6), gridspec_kw=dict(wspace=0.3))
    data = block_means[:, :, observable]
    sweeps = block_size*(np.arange(data.shape[1]) + 1)
    for (col, mk), c in zip(SERIES, chains):
        a1.plot(sweeps, data[c], color=col, lw=0.5, alpha=0.9, label=f"chain {c}")
    running = np.cumsum(data.mean(axis=0))/np.arange(1, data.shape[1] + 1)
    a1.plot(sweeps, running, color=INK, lw=1.2, label="running mean, all chains")
    a1.set_xlabel("measured sweeps")
    a1.set_ylabel(rf"block average of $E_{{\rm mix}}$ ({block_size} sweeps)")
    a1.set_ylim(-0.78, -0.30)
    a1.legend(loc="upper center", ncol=4, bbox_to_anchor=(0.5, 1.13), handlelength=1.2,
              columnspacing=0.8)
    a2.axhline(1, color=INK, lw=0.5)
    styles = [(BLUE, "o"), (ORANGE, "s"), (AQUA, "^")]
    for (col, mk), (label, curve, err) in zip(styles, curves_by_run):
        L = np.array([c[0] for c in curve])*block_size
        e = np.array([c[1] for c in curve])/err
        a2.semilogx(L, e, mk + "-", color=col, ms=3.5, mfc="white", mew=0.9, lw=0.8, label=label)
    a2.set_xlabel("block length (sweeps)")
    a2.set_ylabel("blocking error / chain-mean error")
    a2.set_ylim(0, 1.5)
    a2.legend(loc="lower right")
    return fig
