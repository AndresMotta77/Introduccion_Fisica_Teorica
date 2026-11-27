### Part B — Corrector prompt

Round 2 audit verdict: `ACCEPT` (stopping rule satisfied under `CONVENTIONS.md` §6; only one presentation `NIT` remains). If you perform a final cleanup pass, produce a full rewritten answer (`answer-3.md`), not a patch.

#### Findings from Audit 2

* `id`: `F2.1`
* `severity`: `NIT`
* `location`: §3.2.5 (paragraph before `(B19)`), §4.1 item 1, §4.2
* `claim`: Three presentation nits were introduced or left behind during the round-2 rewrite.
* `evidence`: (1) In §4.2, the full fenced listing of ``code/check_a.py`` is pasted twice in a row (once before and once after the paragraph beginning "Output (round-2 re-run; identical to round 1's run 2)..."). (2) In §4.1 item 1 ("Dimensions"), the text still writes `$\mathcal N\lambda_0^3$` instead of the round-2 symbol `$\mathcal N\lambda_{\mathrm G}^3$`. (3) In §3.2.5 (just before `(B19)`), the prose contains literal backslash-escaped quotes: `page \"Digamma at 1/2\"`.
* `test`: Remove the duplicate `code/check_a.py` block in §4.2, replace `\lambda_0` with `\lambda_{\mathrm G}` in §4.1 item 1, and remove the stray backslashes before the quotation marks in §3.2.5.
* `fix_supplied`: `no`

#### Frozen sections

* §1–§2
* §3.1–§3.4, eqs. `(A1)`–`(A7)`, `(B1)`–`(B20)`, `(C1)`–`(C14)`, Tables 1–7
* §4.2–§4.9 (except removing the duplicate `code/check_a.py` block in §4.2)
* §5–§9

Do not rewrite these. If you believe one is wrong, raise it as a rebuttal rather than editing it.

#### Disagreement clause

> If you believe a finding is mistaken, do not comply with it. Under that finding's id, write a rebuttal with an argument or a computation. A point you concede and a point you contest must be visibly different in your reply. Agreeing with a wrong finding costs more than disagreeing with a right one, because the next round will not catch it.

#### Required output

> Return the full answer again in the same section structure, plus a section `Response to audit 2` containing one row per finding id: accepted / rejected / partial, what changed, and where. Update the Risk register and the Sources section to reflect the changes. Re-run the verification code and paste the new output; do not carry the old output forward.

The protocol in prompt0 §6 and the output format in §7 still apply in full.