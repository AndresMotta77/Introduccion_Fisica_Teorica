"""
make_regression_fixture.py -- record what the ORIGINAL sampler (../../../code/pigs.py,
the code that produced every number in the article and that is under audit) returns
for a handful of short runs, so that tests/test_regression.py can check that the
refactored package reproduces it bit for bit.

Run once, from this folder:  python make_regression_fixture.py
Writes regression_original.json. Not part of the test suite itself.
"""
import json, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ORIGINAL = os.path.normpath(os.path.join(HERE, "..", "..", "..", "code"))
sys.path.insert(0, ORIGINAL)
import pigs                      # noqa: E402  (original code)
from slice_weight import POT_COULOMB, POT_HARMONIC   # noqa: E402

CASES = {
    "coulomb_dt0.25_l2":   dict(dtau=0.25, T=2.0, alpha=0.8, lseg_time=0.5, seed=11),
    "coulomb_dt0.125_l8":  dict(dtau=0.125, T=2.0, alpha=1.2, lseg_time=1.0, seed=12),
    "harmonic_dt0.5":      dict(dtau=0.5, T=4.0, alpha=0.7, pot=POT_HARMONIC,
                                trial=pigs.TRIAL_GAUSS, lseg_time=1.0, seed=13),
    "primitive_eta0.1":    dict(dtau=0.25, T=2.0, alpha=0.8, pot=pigs.POT_PRIMITIVE, eta=0.1,
                                lseg_time=1.0, seed=14),
    "coulomb_exact_trial": dict(dtau=0.25, T=2.0, alpha=1.0, lseg_time=1.0, seed=15),
}
COMMON = dict(nchains=4, nwarm=20, nblocks=4, bsize=5)

out = {}
for name, kw in CASES.items():
    res = pigs.simulate(**kw, **COMMON)
    out[name] = dict(kwargs={**kw, **COMMON}, M=int(res["M"]), lseg=int(res["lseg"]),
                     outs=res["outs"].tolist(), hists=res["hists"].tolist(),
                     accs=res["accs"].tolist(), xs=res["xs"].tolist())
    print(f"{name:<22} M={res['M']} l={res['lseg']} E_mix(chain 0, block 0)={res['outs'][0,0,0]:.15f}")
json.dump(out, open(os.path.join(HERE, "regression_original.json"), "w"))
print("written regression_original.json")
