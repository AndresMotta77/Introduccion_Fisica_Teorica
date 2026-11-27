"""
make_spectrum_figure.py -- fig9_s04_spectrum: the error of the hydrogen levels of the
Kole-De Raedt slice operator, E_nl(dtau) - E_n, for n <= 3, l <= 2.

    python scripts/make_spectrum_figure.py

The numbers are not computed here. They are read from subproblem S04's audited tables,
../../S04-coulomb-slice-weight/assets/code/round-3/make_tables.out (Table 2: nine values of
dtau from 1/32 to 1/2, all six states; Table 4: the extension to dtau = 2^{-8}, 1s, 2s, 2p),
where each value carries a numerical uncertainty below 3e-11 hartree. The script also prints
the ratios of the s-state errors, which the article compares with |psi_ns(0)|^2 ~ 1/n^3.
"""
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from hydrogen_pigs import plotting as P                                          # noqa: E402

SRC = os.path.normpath(os.path.join(HERE, "..", "..", "S04-coulomb-slice-weight", "assets",
                                    "code", "round-3", "make_tables.out"))
OUT = os.path.normpath(os.path.join(HERE, "..", "figures"))
EXACT = {1: -0.5, 2: -0.125, 3: -1/18}


def table_rows(text, title):
    """Rows of the markdown table that follows the line starting with `title`."""
    block = text.split(title, 1)[1]
    rows = []
    for line in block.splitlines()[1:]:
        if not line.startswith("|"):
            if rows:
                break
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if re.match(r"^-?\d", cells[0]):
            rows.append(cells)
    return rows


def main():
    text = open(SRC).read()
    t2 = table_rows(text, "Table 2.")
    states = ["1s", "2s", "3s", "2p", "3p", "3d"]
    tau = np.array([float(r[0]) for r in t2])
    err = {s: np.array([float(r[1 + i]) for r in t2]) for i, s in enumerate(states)}
    t4 = table_rows(text, "Table 4.")
    tau_x = np.array([float(r[0]) for r in t4])
    ext = {"1s": np.array([float(r[2]) for r in t4]), "2s": np.array([float(r[4]) for r in t4]),
           "2p": np.array([float(r[6]) for r in t4])}

    print("s-state error ratios (compare 1/n^3 relative to 2s: 8, 1, 0.2963)")
    print("   tau        1s/2s     3s/2s")
    for k in range(len(tau)):
        print(f"  {tau[k]:.6f}   {err['1s'][k]/err['2s'][k]:.3f}    {err['3s'][k]/err['2s'][k]:.4f}")
    for k in range(len(tau_x)):
        print(f"  {tau_x[k]:.6f}   {ext['1s'][k]/ext['2s'][k]:.3f}      (extension)")
    print("splitting E_2s - E_2p over E_2p - E_2 at tau = 1/32:",
          f"{(err['2s'][-1] - err['2p'][-1])/err['2p'][-1]:.0f}")
    for s in states:
        sl = np.log(err[s][-2]/err[s][-1])/np.log(tau[-2]/tau[-1])
        print(f"  local order of {s} between the two smallest tau of Table 2: {sl:.2f}")
    for s in ext:
        sl = np.log(ext[s][-2]/ext[s][-1])/np.log(tau_x[-2]/tau_x[-1])
        print(f"  local order of {s} between the two smallest tau of Table 4: {sl:.2f}")

    P.use_style()
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(3.4, 2.6))
    colour = {"s": P.BLUE, "p": P.ORANGE, "d": P.AQUA}
    marker = {1: "o", 2: "s", 3: "^"}
    for s in states:
        n, l = int(s[0]), s[1]
        x = np.concatenate([tau_x[::-1], tau]) if s in ext else tau
        y = np.concatenate([ext[s][::-1], err[s]]) if s in ext else err[s]
        order = np.argsort(x)
        ax.loglog(x[order], y[order], marker[n] + "-", color=colour[l], ms=3.0, mfc="white",
                  mew=0.8, lw=0.8, label=s)
        ax.text(x[order][-1]*1.12, y[order][-1], s, color=P.INK2, fontsize=6.5, va="center")
    # guide slopes
    xg = np.array([0.005, 0.04])
    ax.loglog(xg, 2.2e-2*(xg/0.05)**1.5, color=P.INK2, lw=0.6, ls="--")
    ax.text(0.014, 2.2e-2*(0.014/0.05)**1.5*2.2, r"$\propto\Delta\tau^{3/2}$", color=P.INK2,
            fontsize=6.5, ha="center")
    ax.loglog(xg, 4e-8*(xg/0.05)**2, color=P.INK2, lw=0.6, ls="--")
    ax.text(0.014, 4e-8*(0.014/0.05)**2*0.4, r"$\propto\Delta\tau^{2}$", color=P.INK2,
            fontsize=6.5, ha="center", va="top")
    ax.set_xlabel(r"$\Delta\tau$ (hartree$^{-1}$)")
    ax.set_ylabel(r"$E_{nl}(\Delta\tau)-E_n$ (hartree)")
    ax.set_xlim(3e-3, 0.9)
    os.makedirs(OUT, exist_ok=True)
    P.save(fig, os.path.join(OUT, "fig9_s04_spectrum"))
    print("written", os.path.join(OUT, "fig9_s04_spectrum.{png,pdf}"))


if __name__ == "__main__":
    main()
