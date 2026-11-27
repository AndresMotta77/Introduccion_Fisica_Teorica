"""
Statistics for the Monte Carlo output: errors, blocking, histogram tests, fits.

Errors. Chains are independent, so each chain mean is one independent sample and the
standard error of an average is std(chain means)/sqrt(n_chains). The blocking curve
(Flyvbjerg and Petersen 1989) of the pooled block series is a cross-check: its plateau
should agree with that error.

Histograms. Each chain's bin fractions are one sample, so per-bin errors also come
from the chain-to-chain spread. That error is unusable in bins where most chains have
zero counts, so such tail bins are merged into one (histogram_chi2, merge_below).

Extrapolation in dtau. Weighted least-squares fits E_0 + a dtau (p = 1),
E_0 + a dtau + b dtau^2 (p = 1, 2) and E_0 + a dtau^p (free p), with the acceptance
rule fixed in the protocol: chi^2 p-value > 0.05, and E_0 moves by less than its
error when the largest dtau is dropped.
"""
import numpy as np
from scipy.optimize import curve_fit
from scipy.stats import chi2 as chi2_distribution


def chain_estimate(block_means, observable):
    """(mean, standard error) from independent chains; block_means is (chains, blocks, obs)."""
    cm = block_means[:, :, observable].mean(axis=1)
    return cm.mean(), cm.std(ddof=1)/np.sqrt(len(cm))


def blocking_curve(block_means, observable):
    """[(L, standard error)] from blocking the stored blocks in groups of L = 1, 2, 4, ..."""
    data = block_means[:, :, observable]
    n_chains, n_blocks = data.shape
    curve = []
    L = 1
    while n_blocks//L >= 8:
        k = n_blocks//L
        grouped = data[:, :k*L].reshape(n_chains, k, L).mean(axis=2)
        curve.append((L, np.sqrt(grouped.var(ddof=1)/(n_chains*k))))
        L *= 2
    return curve


def histogram_chi2(histograms, expected_probabilities, merge_below=20.0):
    """Chi^2 of the chain-averaged bin fractions against expected bin probabilities.

    Bins whose expected count per chain is below `merge_below` are merged into one
    tail bin. Returns dict(chi2, dof, p, kept) where `kept` marks the bins kept as
    they are.

    The statistic uses diagonal errors and is referred to chi^2 with one degree of
    freedom per bin. The bin fractions of a chain sum to one and neighbouring bins are
    correlated, so this p-value is miscalibrated (Gemini results audit, F1.1); the
    article's p-values come from ../code/check_hist_cov.py, which uses the covariance."""
    fractions = histograms/histograms.sum(axis=1, keepdims=True)
    n_chains = histograms.shape[0]
    per_chain = histograms.sum()/n_chains
    expected = np.asarray(expected_probabilities)
    kept = expected*per_chain >= merge_below
    f = np.hstack([fractions[:, kept], fractions[:, ~kept].sum(axis=1, keepdims=True)])
    e = np.append(expected[kept], expected[~kept].sum())
    mean = f.mean(axis=0)
    err = f.std(axis=0, ddof=1)/np.sqrt(n_chains)
    chi2 = float(np.sum(((mean - e)/err)**2))
    dof = len(e)
    return dict(chi2=chi2, dof=dof, p=float(chi2_distribution.sf(chi2, dof)), kept=kept)


# ------------------------------------------------------------------ fits in dtau
def model_linear(x, E0, a):
    return E0 + a*x


def model_quadratic(x, E0, a, b):
    return E0 + a*x + b*x**2


def model_power(x, E0, a, p):
    return E0 + a*x**p


FIT_MODELS = {"p=1": (model_linear, [-0.5, 0.01]),
              "p=1,2": (model_quadratic, [-0.5, 0.01, 0.0]),
              "p free": (model_power, [-0.5, 0.01, 1.0])}


def weighted_fit(x, y, sigma, model, p0):
    """Weighted least squares. Returns (params, errors, chi2, dof, p_value)."""
    params, cov = curve_fit(model, x, y, p0=p0, sigma=sigma, absolute_sigma=True, maxfev=20000)
    chi2 = float(np.sum(((y - model(x, *params))/sigma)**2))
    dof = len(x) - len(params)
    p_value = float(chi2_distribution.sf(chi2, dof)) if dof > 0 else float("nan")
    return params, np.sqrt(np.diag(cov)), chi2, dof, p_value


def extrapolate(dtau, energy, sigma):
    """The three pre-registered fits with the protocol's acceptance rule.

    dtau must be sorted from largest to smallest. Returns {model name: dict(E0, dE0,
    chi2, dof, p, drop, accepted, params)}; `drop` is the change of E0 when the
    largest dtau is left out."""
    dtau, energy, sigma = map(np.asarray, (dtau, energy, sigma))
    out = {}
    for name, (model, p0) in FIT_MODELS.items():
        if len(dtau) - len(p0) < 1:
            continue
        params, errors, chi2, dof, p_value = weighted_fit(dtau, energy, sigma, model, p0)
        if len(dtau) - 1 - len(p0) >= 0:
            params_drop = weighted_fit(dtau[1:], energy[1:], sigma[1:], model, p0)[0]
            drop = params_drop[0] - params[0]
        else:
            drop = float("nan")
        accepted = bool(p_value > 0.05 and abs(drop) < errors[0])
        out[name] = dict(E0=params[0], dE0=errors[0], chi2=chi2, dof=dof, p=p_value,
                         drop=drop, accepted=accepted, params=params.tolist(),
                         errors=errors.tolist())
    return out


def central_value(fits):
    """The protocol's rule: the accepted fit with the fewest parameters (else p = 1)."""
    for name in ("p=1", "p=1,2", "p free"):
        if name in fits and fits[name]["accepted"]:
            return name
    return "p=1"
