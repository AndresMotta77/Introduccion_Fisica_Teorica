"""
Starting paths for the Markov chains.

Each chain starts as a compressed free random walk that begins and ends at a random
point at distance r0 from the nucleus. The start only has to be a valid
configuration (finite weight); the warm-up sweeps remove its memory. Uses numpy's
generator with the run's seed, chain after chain, so the start is reproducible.
"""
import numpy as np


def initial_paths(n_chains, n_slices, dtau, rng, r0=1.0):
    """Array of shape (n_chains, n_slices + 1, 3) of starting paths."""
    paths = np.zeros((n_chains, n_slices + 1, 3))
    for c in range(n_chains):
        start = rng.normal(size=3)
        start *= r0/np.linalg.norm(start)                    # a point at distance r0
        steps = 0.3*np.sqrt(dtau)*rng.normal(size=(n_slices, 3))
        paths[c, 0] = start
        paths[c, 1:] = start + np.cumsum(steps, axis=0)
        # tilt the walk so that it ends where it started, near the nucleus
        paths[c] -= np.linspace(0, 1, n_slices + 1)[:, None]*(paths[c, -1] - start)[None, :]
    return paths
