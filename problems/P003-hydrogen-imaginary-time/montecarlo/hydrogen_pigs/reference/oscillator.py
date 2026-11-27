"""
Closed forms for Gaussian problems: the free particle and the oscillator.

With a Gaussian trial function exp(-a r^2/2) and a Gaussian slice kernel, every
function along the path stays Gaussian, so the sampler's expectation values follow
from one recursion for the exponent. Applying the slice operator once maps
exp(-g x^2/2) to (const) exp(-g' x^2/2) in each Cartesian direction with:

  free particle, w = rho0:        g' = g/(1 + g dtau)
  oscillator,    w = rho0 e^{-I}, I = dtau(x^2 + x x' + x'^2)/6 + dtau^2/12 per direction
                 (S03's kernel; the 3D weight is the product of three):
                                  g' = c - B^2/(c + g),  c = 1/dtau + dtau/3,  B = 1/dtau - dtau/6,
                 with fixed point kappa = sqrt(1 + dtau^2/12).

Then, with g_k the exponent after k applications starting from g_0 = a:
  end bead      ~ Psi_T f_M         Gaussian with precision a + g_M per direction
  middle bead   ~ f_{M/2}^2         precision 2 g_{M/2}
For a 3D Gaussian with variance s^2 per direction: <r^2> = 3 s^2, <r> = sqrt(8 s^2/pi).
Oscillator E_L = 3a/2 + (1 - a^2) r^2/2, so E_mix = 3[a/2 + (1 - a^2)/(2 (a + g_M))].
"""
import numpy as np


def free_exponents(dtau, a, n_slices):
    g = a
    gs = [g]
    for _ in range(n_slices):
        g = g/(1.0 + g*dtau)
        gs.append(g)
    return np.array(gs)


def oscillator_exponents(dtau, a, n_slices):
    c = 1/dtau + dtau/3
    B = 1/dtau - dtau/6
    g = a
    gs = [g]
    for _ in range(n_slices):
        g = c - B**2/(c + g)
        gs.append(g)
    return np.array(gs)


def _gaussian_moments(precision):
    s2 = 1.0/precision
    return dict(r2=3*s2, r=np.sqrt(8*s2/np.pi))


def free_predictions(dtau, a, n_slices):
    """End-bead <r> and <r^2>, middle-bead <r^2>, for the free particle."""
    gs = free_exponents(dtau, a, n_slices)
    end = _gaussian_moments(a + gs[n_slices])
    mid = _gaussian_moments(2*gs[n_slices//2])
    return dict(r_end=end["r"], r2_end=end["r2"], r_mid=mid["r"], r2_mid=mid["r2"])


def oscillator_predictions(dtau, a, n_slices):
    """3D oscillator (k = 1), trial exp(-a r^2/2): E_mix, middle-bead <r^2>, E_eig."""
    gs = oscillator_exponents(dtau, a, n_slices)
    gM, gh = gs[n_slices], gs[n_slices//2]
    kappa = np.sqrt(1 + dtau**2/12)
    end = _gaussian_moments(a + gM)
    mid = _gaussian_moments(2*gh)
    return dict(E_mix=3*(a/2 + (1 - a**2)/(2*(a + gM))),
                E_mix_inf=3*(a/2 + (1 - a**2)/(2*(a + kappa))),
                r_end=end["r"], r_mid=mid["r"], r2_mid=mid["r2"],
                r2_mid_inf=3/(2*kappa),
                E_eig=3*(dtau/12 + np.log(kappa + dtau/2)/dtau))   # S03: -ln(lambda_0)/dtau
