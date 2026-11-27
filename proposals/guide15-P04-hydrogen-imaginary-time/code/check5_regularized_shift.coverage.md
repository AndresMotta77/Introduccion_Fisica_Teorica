# Coverage — check5_regularized_shift.py

Would have caught:
- A wrong leading behaviour of the energy shift caused by truncating the potential to -1/max(r, delta): the measured shift approaches (2/3) delta^2 (ratio 0.50, 0.70, 0.84, 0.92, 0.96 for delta = 0.4 ... 0.025, the deficit falling linearly in delta as an O(delta^3) correction should), and a linear-in-delta mutant is rejected.
- A grid error large enough to fake that trend: the order test gives difference ratios 4.00–4.01, so Richardson extrapolation with h^2 is valid despite the kink.

Would not have caught:
- Anything about the time-step behaviour of a primitive path integral run on V_delta; that is research question RQ1 and is not attempted here.
- Higher-order terms in delta beyond confirming that the correction to (2/3) delta^2 is roughly linear in delta.

History: the first run of this script printed a speculative note that the kink "limits the FD order". The order was then measured (ratios 4.00), the note was replaced by the order test, and the script was re-run; the recorded output is from the re-run. The numbers in the table did not change.
