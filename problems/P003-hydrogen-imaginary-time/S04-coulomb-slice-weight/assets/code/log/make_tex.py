# make_tex.py -- build final/final.tex from final/final.md with the house template
# (log skill, reference/final-tex-template.tex). Body = final.md converted by pandoc with
# tags.lua. The template's placeholder body sections are replaced by final.md's own
# sections 0 and 2-9 (content is not rewritten). Preamble additions needed by pandoc's
# writer and by this document's characters are marked. Run from tex/: python3 -I make_tex.py
import subprocess, pathlib
S = pathlib.Path('/home/claude/log/S04')
fm = (S/'final/final.md').read_text(encoding='utf-8')

def pandoc(md, shift, prefix=""):
    # prefix: pandoc --id-prefix, so that headings repeated in the appendices (e.g. the
    # convergence check, copied into the independence record) do not duplicate labels
    r = subprocess.run(["pandoc", "-f", "markdown", "-t", "latex", "--listings",
                        f"--shift-heading-level-by={shift}", "--lua-filter", "tags.lua",
                        f"--id-prefix={prefix}"],
                       input=md, capture_output=True, text=True, check=True)
    out = r.stdout
    if prefix:   # this pandoc's LaTeX writer does not apply --id-prefix to labels; do it here
        out = out.replace("\\label{", "\\label{" + prefix).replace("\\hypertarget{", "\\hypertarget{" + prefix)
    return out

# header block of final.md: title, subtitle, banner (blockquote), derivation note
cut = fm.index("\n---\n")
head, body = fm[:cut], fm[cut + 5:]
banner_md = "\n".join(l[2:] for l in head.splitlines() if l.startswith("> "))
note_md = head[head.index("This document is"):].strip()
banner = pandoc(banner_md, 0, 'banner-') if banner_md.strip() else ""
note = pandoc(note_md, 0, 'note-')
# Converter-level fix, logged in meta.yaml (log_notes): in the Risk register row R6, final.md
# writes "$\vert I_V\vert $" with a space before the closing dollar, which pandoc does not read
# as math (the LaTeX then fails with "Missing $ inserted"). The space is dropped for the
# conversion only; final.md is not edited.
R6 = "$\\vert I_V\\vert $ and reversed sign"
assert body.count(R6) == 1
body = body.replace(R6, "$\\vert I_V\\vert$ and reversed sign")
body_tex = pandoc(body, -1)

prov = (S/'sources/provenance.md').read_text(encoding='utf-8')
prov = prov[prov.index("\n") + 1:]                       # drop the "# Provenance ledger" line
indep = (S/'sources/independence.md').read_text(encoding='utf-8')
indep = indep[indep.index("\n") + 1:]
audit_md = """| Round | Artifact audited | Auditor | Verdict | Findings and disposition |
|---|---|---|---|---|
| 1 | `answers/answer-1.md` | Gemini 4 Neon (user-reported; run header: version unknown); effort unknown; code executed; web | ACCEPT-WITH-FIXES | F1.1–F1.5 (MINOR): accepted and fixed in answer-2. F1.6 (NIT): partial; the contested part (the package restriction) was accepted by audit 2. Pass 6b reproduced Table 1 at $\\tau = 1/2$ with an independent solver to $5\\times10^{-13}$ hartree. |
| 2 | `answers/answer-2.md` | Gemini 4 Neon (user-reported; run header: version unknown); effort unknown; code executed; web | ACCEPT | F1.1–F1.6 closed. F2.1 (NIT, three presentation items): accepted and fixed in answer-3. SR2.1 (solver-raised NIT, frozen `check_a.py`): deferred, noted by the auditor. |
| 3 | `answers/answer-3.md` | none | not audited | Cleanup pass for F2.1 after ACCEPT. SR3.1 (solver-raised NIT, the word "clearly" in frozen §6): deferred. |

The verbatim audit reports are `audits/audit-report-1.md` and `audits/audit-report-2.md`. The corrector prompts are `prompts/corrector-prompt-1.md` and `prompts/corrector-prompt-2.md`, the solver's responses are `audits/response-to-audit-1.md` and `audits/response-to-audit-2.md`, and every finding is listed in `audits/findings.yaml`.
"""
prov_tex = pandoc(prov, 0, 'prov-')
indep_tex = pandoc(indep, 0, 'indep-')
audit_tex = pandoc(audit_md, 0, 'audit-')

abstract = r"""For the slice weight $w=\rho_0e^{-I_V}$, in which the potential is averaged over the free Brownian bridge from $\mathbf x$ to $\mathbf x'$, the bridge marginal at time $u$ is shown to be Gaussian with mean $[(\tau-u)\mathbf x+u\mathbf x']/\tau$ and covariance $2Du(\tau-u)/\tau$ times the identity. For $V=-q^2/r$, $I_V$ is reduced to a one-dimensional integral with a bounded integrand. It is finite everywhere, equals $-q^2\sqrt{\pi\tau/D}$ at the origin, obeys the sharp uniform bound $|I_V|\le q^2\sqrt{\pi\tau/D}$, has a cusp of slope $q^2/2D$ as both arguments approach the nucleus, and tends to the classical straight-line action at large distances, with $|I_V|=O(\ln M/M)$ in general. For hydrogen, the integral operator with kernel $w$ is reduced to radial operators for $l\le2$ and discretised by a Nystr\"om method. The levels $E_{nl}(\tau)=-\tau^{-1}\ln\lambda_{nl}$ for $n\le3$ at nine values $\tau\in[1/32,1/2]$, and down to $\tau=1/256$ for 1s, 2s and 2p, lie above the exact ones, with the accidental degeneracy lifted ($E_{ns}>E_{np}>E_{nd}$). In the computed range the effective order of the error is 1.0--1.3 for s states, 1.74--1.90 for p and 1.95--1.99 for d; Aitken extrapolation of the local exponents gives asymptotic orders $3/2$ for s states and $2$ for $l\ge1$, the latter with the coefficient $(D\tau^2/12)\langle|\nabla V|^2\rangle$. Evidence: the solver's checks compare the derived forms with the problem's own definitions (sampled paths and quadrature for (a); direct three-dimensional quadrature near and far from the nucleus for (b)); a control runs the same code with a harmonic potential of known spectrum and agrees to $6\times10^{-14}$; grid and box variants bound the numerical uncertainty of every level by $3\times10^{-12}$ hartree. Two audit rounds by Gemini 4 Neon, with code execution, returned ACCEPT-WITH-FIXES and then ACCEPT, and audit 1 reproduced the $\tau=1/2$ spectrum with an independent solver to $5\times10^{-13}$ hartree. The asymptotic orders rest on extrapolation, not on a proof, and the final cleanup pass (answer-3) was not audited."""

preamble = r"""\documentclass[11pt,a4paper]{article}

\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{lmodern}
\usepackage[margin=1in,marginparwidth=1.1in]{geometry}
\usepackage{amsmath,amssymb,amsthm,mathtools}
\usepackage{physics}
\usepackage{siunitx}
\usepackage{graphicx}
\usepackage{booktabs}
\usepackage{longtable}
\usepackage{marginnote}
\usepackage{listings}
\usepackage[hidelinks]{hyperref}
\usepackage[numbers,sort&compress]{natbib}

% Provenance tags. These are the audit trail; do not strip them when converting
% from final.md. They are set small in the margin so the prose reads cleanly.
\newcommand{\tagmark}[1]{\marginnote{\scriptsize\ttfamily #1}}
\newcommand{\Dtag}{\tagmark{[D]}}   % derived here
\newcommand{\Stag}[1]{\tagmark{[S] #1}}  % standard result + locator
\newcommand{\Vtag}[1]{\tagmark{[V] #1}}  % verified against retrieved source
\newcommand{\Rtag}{\tagmark{[R]}}   % recalled, unverified
\newcommand{\Atag}{\tagmark{[A]}}   % assumption
\newcommand{\Ntag}{\tagmark{[N]}}   % numerical / symbolic check
\newcommand{\Qtag}{\tagmark{[?]}}   % low confidence

\lstset{basicstyle=\ttfamily\footnotesize,breaklines=true,frame=single,
        showstringspaces=false}

% ---- additions (not in the house template) ----
% pandoc's LaTeX writer
\usepackage{array}
\providecommand{\tightlist}{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}
\newcommand{\passthrough}[1]{#1}
% final.md numbers its own sections (0., 2.--9., kept from answer-3); suppress LaTeX numbering
\setcounter{secnumdepth}{0}
% a tag used inside running text as a reference to an assumption, or inside a heading or a
% table cell, is set inline instead of in the margin (see assets/code/log/tags.lua)
\newcommand{\tagin}[1]{{\scriptsize\ttfamily[#1]}}
% characters of final.md that utf8/T1 do not provide
\DeclareUnicodeCharacter{03C0}{\ensuremath{\pi}}
\DeclareUnicodeCharacter{2080}{\ensuremath{{}_0}}
\DeclareUnicodeCharacter{2212}{\ensuremath{-}}
\DeclareUnicodeCharacter{221A}{\ensuremath{\surd}}
\DeclareUnicodeCharacter{222B}{\ensuremath{\int}}
\lstset{literate={§}{{\S}}1}
% ---- end of additions ----
"""

doc = preamble + r"""
\title{P003.S04 --- The Coulomb slice weight: finiteness and the hydrogen levels}
\author{Solver: Claude Opus 5.5 (\texttt{claude-opus-5-5}). Auditor, rounds 1 and 2: Gemini 4 Neon.}
\date{Closed 2026-11-26}

\begin{document}
\maketitle

% Gate banner. Present only when a release gate failed; delete otherwise.
""" + (r"""\noindent\fbox{\parbox{\dimexpr\linewidth-2\fboxsep-2\fboxrule}{%
""" + banner.strip() + r"""}}
""" if banner else "") + r"""
\begin{abstract}
""" + abstract + r"""
\end{abstract}

""" + note.strip() + r"""

\tableofcontents

""" + body_tex + r"""

\appendix

\section{Appendix A. Provenance}\label{app:provenance}
One row per tagged claim. This table is generated from
\texttt{sources/provenance.md}.

""" + prov_tex + r"""

\section{Appendix B. Independence record}\label{app:independence}
""" + indep_tex + r"""

\section{Appendix C. Audit history}\label{app:audit}
""" + audit_tex + r"""

\section{Appendix D. Code}\label{app:code}
All verification scripts are reproduced verbatim, with their outputs, in Section 4. The scripts as executed, each with its output and coverage file, are in \texttt{assets/code/} (folders \texttt{round-1}, \texttt{round-2}, \texttt{round-3} and \texttt{log}).

\nocite{*}
\bibliographystyle{unsrtnat}
\bibliography{../sources/sources}

\end{document}
"""
(S/'final/final.tex').write_text(doc, encoding='utf-8')
print("final.tex:", len(doc), "chars;", doc.count("tag{}") + doc.count("\\tagmark{"), "margin tags;",
      doc.count("\\tagin{"), "inline tags")
