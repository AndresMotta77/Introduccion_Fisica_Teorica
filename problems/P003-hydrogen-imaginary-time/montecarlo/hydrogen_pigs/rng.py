"""
Random numbers: one independent xoshiro256+ generator per Markov chain.

Why not numpy's generator? The chains run in parallel threads inside numba, and
numba's np.random state is per thread, so results would depend on how the chains
are scheduled. Giving every chain its own small generator, seeded from the chain's
seed with splitmix64, makes every run reproducible bit for bit.

  * splitmix64       expands one 64-bit seed into the 4-word generator state
  * xoshiro256+      Blackman and Vigna's generator; only its top 53 bits are used,
                     which avoids the weak low bits of the '+' variant
  * Box-Muller       standard normals, one value per call (the sine branch is not used)

All three are tested in tests/test_rng.py.
"""
import math
import numpy as np
from numba import njit

_MASK64 = np.uint64(0xFFFFFFFFFFFFFFFF)


@njit(cache=True)
def _splitmix64(x):
    """One splitmix64 step: returns (new counter, output word)."""
    x = (x + np.uint64(0x9E3779B97F4A7C15)) & _MASK64
    z = x
    z = ((z ^ (z >> np.uint64(30))) * np.uint64(0xBF58476D1CE4E5B9)) & _MASK64
    z = ((z ^ (z >> np.uint64(27))) * np.uint64(0x94D049BB133111EB)) & _MASK64
    return x, z ^ (z >> np.uint64(31))


@njit(cache=True)
def seed_state(seed):
    """The 4-word xoshiro256+ state for an integer seed."""
    state = np.empty(4, np.uint64)
    x = np.uint64(seed)
    for i in range(4):
        x, z = _splitmix64(x)
        state[i] = z
    return state


@njit(cache=True)
def _rotl(x, k):
    return (x << np.uint64(k)) | (x >> np.uint64(64 - k))


@njit(cache=True)
def uniform(state):
    """A uniform double in [0, 1). Advances the state in place."""
    result = state[0] + state[3]
    t = state[1] << np.uint64(17)
    state[2] ^= state[0]
    state[3] ^= state[1]
    state[1] ^= state[2]
    state[0] ^= state[3]
    state[2] ^= t
    state[3] = _rotl(state[3], 45)
    return float(result >> np.uint64(11)) * (1.0/9007199254740992.0)    # top 53 bits / 2^53


@njit(cache=True)
def normal(state):
    """A standard normal deviate (Box-Muller, cosine branch)."""
    u1 = 1.0 - uniform(state)          # in (0, 1], so log(u1) is finite
    u2 = uniform(state)
    return math.sqrt(-2.0*math.log(u1))*math.cos(2.0*math.pi*u2)
