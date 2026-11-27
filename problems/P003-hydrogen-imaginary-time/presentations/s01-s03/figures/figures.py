"""Figures for the S01-S03 deck. Every curve is computed here from closed forms that the
subproblems derived and their audits accepted; nothing is read off a plot.

fig_bridge.png   S02 eqs. (5)-(6): sampled free Brownian bridges with mean m(u) and +-sigma_u.
fig_osc.png      S02 eqs. (12), (50): delta = ln K - ln R for the oscillator at x = x' = 1,
                 with the small-tau law (30) and the large-tau growth kappa*D*tau^2/6 of (51).
fig_coulomb.png  S01 exact K_tau(0,0) (the bound-state + continuum formula of S01 check C4)
                 against the S02 lower bound (47); both divided by the free kernel.
fig_levels.png   S03 eqs. (23)-(24): E_n(tau) for n = 0, 1, 2, bridge-averaged and primitive.

Units: S02 figures use D = 1/2, kappa = 1 (oscillator) and q = 1 (Coulomb, atomic units).
S03 uses hbar = M = omega = 1. numpy, scipy, mpmath, matplotlib. The bridge samples use a
fixed seed.
"""
import numpy as np
import mpmath as mp
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

INK, MUTED, GRID, CARD, BLUE, ORANGE = "#14213D", "#5B6678", "#E2DED3", "#FFFDF8", "#1C5CAB", "#EB6834"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 15, "text.color": INK,
                     "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": MUTED,
                     "axes.edgecolor": GRID, "mathtext.fontset": "cm"})

def frame(figsize=(7.6, 5.0)):
    fig, ax = plt.subplots(figsize=figsize, dpi=200)
    fig.patch.set_facecolor(CARD); ax.set_facecolor(CARD)
    ax.grid(True, color=GRID, lw=1); ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    return fig, ax

def save(fig, name):
    fig.tight_layout()
    fig.savefig(name, facecolor=CARD)
    plt.close(fig)
    print("saved", name)

# ---------------------------------------------------------------- bridge
D, tau, x, xp = 0.5, 1.0, -0.6, 0.9
rng = np.random.default_rng(20261113)
n = 400
u = np.linspace(0, tau, n + 1)
fig, ax = frame()
for _ in range(7):
    dW = rng.normal(0, np.sqrt(2 * D * tau / n), n)
    W = np.concatenate([[0], np.cumsum(dW)])
    path = x + (xp - x) * u / tau + W - (u / tau) * W[-1]      # bridge from a free walk
    ax.plot(u, path, color=MUTED, lw=1.1, alpha=0.55)
m = x + (xp - x) * u / tau
sig = np.sqrt(2 * D * u * (tau - u) / tau)
ax.fill_between(u, m - sig, m + sig, color=BLUE, alpha=0.13, lw=0)
ax.plot(u, m, color=BLUE, lw=2.4)
ax.plot(u, m + sig, color=BLUE, lw=1.2, ls=(0, (4, 3)))
ax.plot(u, m - sig, color=BLUE, lw=1.2, ls=(0, (4, 3)))
ax.plot([0, tau], [x, xp], "o", ms=10, color=ORANGE, mec=CARD, mew=2, zorder=4)
ax.text(-0.01, x - 0.2, "x", color=INK, fontsize=18, ha="left")
ax.text(tau - 0.01, xp + 0.13, "x′", color=INK, fontsize=18, ha="right")
ax.text(0.62, x + (xp - x) * 0.62 - 0.2, "mean  m(u)", color=BLUE, fontsize=14, bbox=dict(fc=CARD, ec="none", pad=1.5))
ax.text(0.5, m[n // 2] + sig[n // 2] + 0.08, r"$m(u)\pm\sigma_u$", color=BLUE, fontsize=16, ha="center", bbox=dict(fc=CARD, ec="none", pad=1.5))
ax.set_xlabel("imaginary time u   (0 to τ)")
ax.set_ylabel("position")
ax.set_xlim(-0.03, tau + 0.03)
save(fig, "fig_bridge.png")

# ---------------------------------------------------------------- oscillator defect
kappa = 1.0
w0 = np.sqrt(2 * D * kappa)
def lnK(t, a, b):            # Mehler, S02 eq. (50)
    return 0.5 * np.log(w0 / (4 * np.pi * D * np.sinh(w0 * t))) - \
        w0 * ((a * a + b * b) * np.cosh(w0 * t) - 2 * a * b) / (4 * D * np.sinh(w0 * t))
def lnR(t, a, b):            # rho0 exp(-Phi), S02 eqs. (2), (12)
    return -0.5 * np.log(4 * np.pi * D * t) - (a - b) ** 2 / (4 * D * t) - \
        kappa * t * (a * a + a * b + b * b) / 6 - kappa * D * t * t / 6
mp.mp.dps = 30
def delta(t, a=1.0, b=1.0):  # evaluated at 30 digits: at small tau the two logs nearly cancel
    t, a, b = mp.mpf(t), mp.mpf(a), mp.mpf(b)
    lk = mp.log(w0 / (4 * mp.pi * D * mp.sinh(w0 * t))) / 2 - \
        w0 * ((a * a + b * b) * mp.cosh(w0 * t) - 2 * a * b) / (4 * D * mp.sinh(w0 * t))
    lr = -mp.log(4 * mp.pi * D * t) / 2 - (a - b) ** 2 / (4 * D * t) - \
        kappa * t * (a * a + a * b + b * b) / 6 - kappa * D * t * t / 6
    return float(lk - lr)
ts = np.logspace(-2, 1, 200)
dl = np.array([delta(t) for t in ts])
fig, ax = frame()
ax.loglog(ts, dl, color=BLUE, lw=2.4, label="exact  ln K − ln R")
small = kappa ** 2 * D * ts ** 3 / 12 + kappa ** 2 * D ** 2 * ts ** 4 / 90   # eq. (30), Delta = 0
ax.loglog(ts[ts < 1.5], small[ts < 1.5], color=INK, lw=1.6, ls=(0, (4, 3)), label="small τ:  κ²Dτ³/12 (eq. 30)")
big = kappa * D * ts ** 2 / 6
ax.loglog(ts[ts > 2], big[ts > 2], color=ORANGE, lw=1.6, ls=(0, (1.5, 2.5)), label="large τ:  κDτ²/6 (eq. 51)")
ax.set_xlabel("slice length τ")
ax.set_ylabel("ln K − ln R   at  x = x′ = 1")
ax.legend(loc="upper left", frameon=False, fontsize=13)
ax.set_ylim(1e-7, 30)
save(fig, "fig_osc.png")
for t in (0.01, 0.1, 1.0, 10.0):
    print(f"  osc: tau={t:<5} delta={delta(t):.6e}  small-tau law={kappa**2*D*t**3/12 + kappa**2*D**2*t**4/90:.6e}")

# ---------------------------------------------------------------- Coulomb at the origin
def K00(t):                  # S01 check C4 route (i): bound states + continuum, atomic units
    t = mp.mpf(t)
    bound = mp.nsum(lambda n: mp.exp(t / (2 * n * n)) / (mp.pi * n ** 3), [1, mp.inf])
    cont = mp.quad(lambda k: k * mp.exp(-t * k * k / 2) / (1 - mp.exp(-2 * mp.pi / k)), [0, 1, mp.inf]) / mp.pi
    return bound + cont
print(f"  K_1(0,0) = {mp.nstr(K00(1), 10)}  (S01 check C4: 0.9195694112)")
tc = np.logspace(-2, np.log10(3), 40)
ratio = np.array([float(K00(t) * (2 * mp.pi * t) ** 1.5) for t in tc])
bound = np.exp(np.sqrt(2 * np.pi * tc))                      # S02 eq. (47), D = 1/2, q = 1
fig, ax = frame()
ax.semilogy(tc, ratio, color=INK, lw=2.4, label="exact (S01)")
ax.semilogy(tc, bound, color=BLUE, lw=2.4, ls=(0, (5, 2.5)), label="lower bound (S02)")
ax.axhline(1, color=MUTED, lw=1.2)
ax.text(2.95, 1.12, "free particle", color=MUTED, ha="right", fontsize=13)
ax.text(0.05, 0.93, "primitive approximation: +∞ for every τ", transform=ax.transAxes,
        color=ORANGE, fontsize=14, va="top")
ax.set_xlabel("slice length τ   (atomic units)")
ax.set_ylabel(r"$K_\tau(0,0)\,/\,\rho_0(0,0;\tau)$")
ax.legend(loc="upper left", frameon=False, fontsize=13, bbox_to_anchor=(0.0, 0.9))
ax.set_xlim(0, 3.05)
save(fig, "fig_coulomb.png")
for t in (0.05, 0.25, 1.0, 3.0):
    k = float(K00(t)); r0 = float((2 * mp.pi * t) ** -1.5)
    print(f"  coulomb: tau={t:<5} exact K/rho0={k / r0:.5f}  bound e^sqrt(2 pi tau)={np.exp(np.sqrt(2*np.pi*t)):.5f}  "
          f"exact K={k:.6f}  bound K={r0*np.exp(np.sqrt(2*np.pi*t)):.6f}")

# ---------------------------------------------------------------- levels (S03)
tl = np.linspace(1e-3, 2.3, 400)
kap = np.sqrt(1 + tl ** 2 / 12)
def E_bridge(nn, t, k):      # S03 eq. (23): lambda_n = e^{-t^2/12} (k - t/2)^n / (k + t/2)^(n+1)
    return t / 12 + ((nn + 1) * np.log(k + t / 2) - nn * np.log(k - t / 2)) / t
def E_prim(nn, t):           # S03 eq. (24): E^P_n = (n + 1/2) * 2 arcsinh(t/2) / t
    return (nn + 0.5) * 2 * np.arcsinh(t / 2) / t
fig, ax = frame()
for nn in (0, 1, 2):
    ax.axhline(nn + 0.5, color=MUTED, lw=1.2)
    ax.plot(tl, E_bridge(nn, tl, kap), color=BLUE, lw=2.4, label="bridge-averaged (S02 weight)" if nn == 0 else None)
    ax.plot(tl, E_prim(nn, tl), color=ORANGE, lw=2.4, ls=(0, (5, 2.5)), label="primitive" if nn == 0 else None)
    ax.text(0.04, nn + 0.5 + 0.06, f"n = {nn}:  exact {nn + 0.5}", color=MUTED, fontsize=12)
ax.set_xlabel("slice length τ")
ax.set_ylabel(r"$E_n(\tau)=-\ln\lambda_n/\tau$")
ax.set_xlim(0, 2.3)
ax.set_ylim(0.2, 3.35)
ax.legend(loc="upper left", frameon=False, fontsize=13, bbox_to_anchor=(0.0, 1.0))
save(fig, "fig_levels.png")
for t in (0.1, 0.5, 1.0, 2.0):
    k = np.sqrt(1 + t * t / 12)
    print(f"  levels: tau={t}: " + ", ".join(f"n={nn}: bridge {E_bridge(nn, t, k):.6f} prim {E_prim(nn, t):.6f}" for nn in (0, 1, 2)))
