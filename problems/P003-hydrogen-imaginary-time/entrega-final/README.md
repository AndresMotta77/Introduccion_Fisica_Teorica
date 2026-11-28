# P003 — Entrega Final (final deliverables)

Proyecto Final, Intro. a la Investigación Teórica (Guide 15, Project 04): the hydrogen ground
state from a projected imaginary-time path integral. Felipe Ospina Suarez, Andrés Felipe Motta
Carrillo, Jonathan Andrés Marín Orozco. Due 27 November 2026.

| file | what it is | pages | source |
|---|---|---|---|
| `Quantum Monte Carlo Path Integral for the Hydrogen Atom and its Coulomb Singularity.pdf` | the article | 6, plus references | `../article/article.tex` |
| `AI Workflow for Physics Research.pdf` | how AI was used: the audit loop, the paper folder, what it found, its limits | 1 | `../article/ai-use.tex` |
| `Monte Carlo Implementation.pdf` | guide to the Monte Carlo code (`../montecarlo/`) | 4 | `../montecarlo/docs/code-guide.tex` |

The PDFs here are copies of the compiled sources, made on 2026-11-27, renamed for submission;
the titles printed inside each document are unchanged. The code and results they describe are in
`../montecarlo/` (readable package and tests), `../code/` (the production scripts) and
`../results/`. The audits of code and results are in `../audit/`.

To refresh the copies after recompiling a source, run this from the repository root in PowerShell:

```powershell
$P = "problems/P003-hydrogen-imaginary-time"
$E = "$P/entrega-final"
Copy-Item "$P/article/article.pdf"            "$E/Quantum Monte Carlo Path Integral for the Hydrogen Atom and its Coulomb Singularity.pdf"
Copy-Item "$P/article/ai-use.pdf"             "$E/AI Workflow for Physics Research.pdf"
Copy-Item "$P/montecarlo/docs/code-guide.pdf" "$E/Monte Carlo Implementation.pdf"
```
