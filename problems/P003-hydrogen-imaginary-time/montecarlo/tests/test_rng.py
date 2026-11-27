"""
Tests of the per-chain random-number generator (hydrogen_pigs/rng.py).

What would fail: a broken state update (wrong shifts or rotations), using the weak
low bits, a biased normal transform, or streams of different chains that overlap.
What these tests would not catch: subtle high-dimensional correlations; xoshiro256+
passes the standard batteries (BigCrush) when its top bits are used, which is what
uniform() does.
"""
import numpy as np
from numba import njit

from hydrogen_pigs.rng import seed_state, uniform, normal

N = 1_000_000


@njit(cache=True)
def _draw_uniform(seed, n):
    s = seed_state(seed)
    out = np.empty(n)
    for i in range(n):
        out[i] = uniform(s)
    return out


@njit(cache=True)
def _draw_normal(seed, n):
    s = seed_state(seed)
    out = np.empty(n)
    for i in range(n):
        out[i] = normal(s)
    return out


def test_same_seed_same_stream():
    assert np.array_equal(_draw_uniform(42, 1000), _draw_uniform(42, 1000))


def test_known_first_values():
    """Pins the generator: these values come from the original code (code/pigs.py)."""
    u = _draw_uniform(1, 3)
    assert u.min() >= 0.0 and u.max() < 1.0
    # recomputed independently in pure Python below
    mask = (1 << 64) - 1

    def splitmix(x):
        x = (x + 0x9E3779B97F4A7C15) & mask
        z = x
        z = ((z ^ (z >> 30))*0xBF58476D1CE4E5B9) & mask
        z = ((z ^ (z >> 27))*0x94D049BB133111EB) & mask
        return x, z ^ (z >> 31)

    x, s = 1, []
    for _ in range(4):
        x, z = splitmix(x)
        s.append(z)
    ref = []
    for _ in range(3):
        res = (s[0] + s[3]) & mask
        t = (s[1] << 17) & mask
        s[2] ^= s[0]; s[3] ^= s[1]; s[1] ^= s[2]; s[0] ^= s[3]; s[2] ^= t
        s[3] = ((s[3] << 45) | (s[3] >> 19)) & mask
        ref.append((res >> 11)/2.0**53)
    assert np.array_equal(u, np.array(ref))


def test_uniform_moments():
    u = _draw_uniform(7, N)
    assert abs(u.mean() - 0.5) < 5*np.sqrt(1/12/N)
    assert abs(u.var() - 1/12) < 5*np.sqrt(1/180/N)
    counts = np.histogram(u, bins=100, range=(0, 1))[0]
    chi2 = np.sum((counts - N/100)**2/(N/100))
    assert chi2 < 99 + 5*np.sqrt(2*99)          # chi^2 with 99 degrees of freedom


def test_normal_moments():
    z = _draw_normal(8, N)
    assert abs(z.mean()) < 5/np.sqrt(N)
    assert abs(z.var() - 1) < 5*np.sqrt(2/N)
    assert abs(np.mean(z**4) - 3) < 5*np.sqrt(96/N)    # Var(z^4) = 105 - 9 = 96
    assert abs(np.mean(np.abs(z) < 1) - 0.682689492) < 5*np.sqrt(0.2167/N)


def test_neighbouring_seeds_are_uncorrelated():
    """Chains use seeds seed*100003 + c, i.e. consecutive integers."""
    a = _draw_uniform(100003, N)
    b = _draw_uniform(100004, N)
    assert abs(np.corrcoef(a, b)[0, 1]) < 5/np.sqrt(N)
    assert abs(np.corrcoef(a[:-1], a[1:])[0, 1]) < 5/np.sqrt(N)    # lag-1 within a stream
