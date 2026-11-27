# assets/code/log — scripts run by /log on 2026-11-26

- `make_final.py` (output `make_final.out`) derives `final/final.md` from `answers/answer-3.md`. It moves out §1, §10 and §11, which become `sources/independence.md` (with a copy of §6), `audits/response-to-audit-1.md` and `audits/response-to-audit-2.md`, and redirects eight cross-references. It asserts that no code block changes.
- `extract_tags.py` (output `extract_tags.out`) lists every provenance tag in `final/final.md` outside code and math; `sources/provenance.md` was built from that list.
- `make_assets.py` assembled `assets/code/round-1`, `round-2` and `round-3`, with the coverage notes copied from the answer of each round.
- `make_tex.py` with `tags.lua` builds `final/final.tex` with the house template. `latexmk.out` and `final.log` are the build output and the compile log of the successful build.
- `latex_clean.py` (output `latex_clean.out`) is the report-only gate `latex_clean`. It changed nothing.

Build history. The first three compilations failed, each for a different reason in the conversion, not in the content. They were fixed as follows, and the fourth compilation succeeded (the limit is three retries):
1. "Missing $ inserted": in the Risk register row R6, `final.md` writes `$\vert I_V\vert $` with a space before the closing dollar, which pandoc does not read as math. `make_tex.py` drops that space for the conversion only, by one asserted replacement; `final.md` is not edited. In markdown viewers that follow pandoc's rule the expression also shows as plain text; that is a presentation defect of answer-3 for a later round, not fixed here.
2. "Undefined control sequence \s": the bibliography style lowercased `\S` in a DLMF title of `sources/sources.bib`; the macro was braced, `{\S}`.
3. "Missing $ inserted" in the bibliography: an underscore in a note of `sources/sources.bib` (`Y_lm`), now `$Y_{lm}$`. In the same attempt a duplicated label (`convergence-check`, from the heading copied into the independence appendix) was removed by prefixing the labels of the appendix parts in `make_tex.py`.
