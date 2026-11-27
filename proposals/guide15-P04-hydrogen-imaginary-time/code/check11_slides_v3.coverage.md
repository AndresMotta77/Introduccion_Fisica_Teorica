# Coverage — check11_slides_v3.py

Would have caught: a slip in the four equations of the third Slides deck that checks 9 and 10 do not cover: the intermediate form of the equation for v before multiplying by rho; the cancellation of the 1/r terms in the local energy near the nucleus (the coefficient of 1/r is -c2 - 1, so it vanishes exactly for the cusp value c2 = -1, and the limit is then finite, 1 - 3 c3); the claim that the bound states alone make the partition function of an isolated atom diverge; and the factorisation used in the open-path energy formula.

Would not have caught: anything about the layout of the slides, or the text around these equations; the continuum contribution to Z (only the bound-state lower bound is tested).

History: the first run reported E2 (finite when c2 = -1) as a failure because sympy returns `None` for `is_finite` on the limit 1 - 3 c3, which contains the free symbol c3. The test was rewritten to check that the limit contains no r and no infinity, and re-run; the recorded output is from the re-run.
