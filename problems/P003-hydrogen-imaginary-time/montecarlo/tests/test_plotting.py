"""
Smoke tests of hydrogen_pigs/plotting.py on synthetic data: every figure function
runs and writes a PNG and a PDF. (What a figure shows is checked by eye; the numbers
behind it are checked by the other tests.)
"""
import os

import matplotlib
matplotlib.use("Agg")
import numpy as np

from hydrogen_pigs import plotting as P


def _saved(fig, tmp_path, name):
    P.save(fig, os.path.join(tmp_path, name))
    return all(os.path.getsize(os.path.join(tmp_path, f"{name}.{e}")) > 0 for e in ("png", "pdf"))


def test_all_figure_functions(tmp_path):
    P.use_style()
    rng = np.random.default_rng(0)
    x = np.array([0.5, 0.25, 0.125])
    curves = {"dtau": [0.5, 0.25, 0.125], "E_eig": [-0.479, -0.490, -0.495], "c": [-0.496, -0.498, -0.499]}
    sweeps = [dict(label="a", dtau=x, energy=[-0.495, -0.497, -0.499], error=[1e-3]*3,
                   predicted=[-0.496, -0.498, -0.499], fit=None, curve_key="c")]
    assert _saved(P.energy_vs_dtau(sweeps, curves), tmp_path, "f1")
    edges = np.arange(0, 10.01, 0.25)
    p = np.diff(1 - np.exp(-2*edges)*(1 + 2*edges + 2*edges**2))
    assert _saved(P.radial_histogram(edges, p, np.full_like(p, 1e-3), p, p, "1/8"), tmp_path, "f2")
    paths = rng.normal(size=(4, 17, 3))
    assert _saved(P.sampled_paths(paths, 0.5), tmp_path, "f3")
    r = np.linspace(0.01, 2.5, 50)
    assert _saved(P.slice_potential(r, [-1/np.sqrt(r**2 + 0.1)], ["a"], [0.5]), tmp_path, "f4")
    assert _saved(P.z_scores({"a": rng.normal(size=10), "b": rng.normal(size=10)}, ("a", 3.2, "note")),
                  tmp_path, "f5")
    assert _saved(P.primitive_divergence([0.3, 0.1, 0.01], [-0.47, -0.53, -48.3], -0.49, "1/4"),
                  tmp_path, "f6")
    assert _saved(P.mixed_vs_pure(x[1:], [1.68, 1.67], [1e-3]*2, [1.53, 1.51], [3e-3]*2, [1.68, 1.67],
                                  [1.53, 1.51], [0.25, 0.125], [1.53, 1.51], 0.8), tmp_path, "f7")
    bm = rng.normal(-0.5, 0.05, size=(4, 64, 5))
    curve = [(L, 0.01) for L in (1, 2, 4)]
    assert _saved(P.diagnostics(bm, 0, 50, [("a", curve, 0.01)]), tmp_path, "f8")
