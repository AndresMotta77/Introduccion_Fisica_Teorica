"""Make the package importable when the tests are run from the montecarlo/ folder."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))

# results of the original runs, used by the regression and reference tests
RESULTS = os.path.normpath(os.path.join(HERE, "..", "..", "results"))
