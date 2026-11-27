# P003 — Entrega Final (final deliverables)

Proyecto Final, Intro. a la Investigación Teórica (Guide 15, Project 04): the hydrogen ground
state from a projected imaginary-time path integral. Felipe Ospina Suarez, Andrés Felipe Motta
Carrillo, Jonathan Andrés Marín Orozco. Due 27 November 2026.

| file | what it is | pages | source |
|---|---|---|---|
| `article.pdf` | the article | 6, plus references | `../article/article.tex` |
| `ai-use.pdf` | how AI was used: the audit loop, the paper folder, what it found, its limits | 1 | `../article/ai-use.tex` |
| `code-guide.pdf` | guide to the Monte Carlo code (`../montecarlo/`) | 4 | `../montecarlo/docs/code-guide.tex` |

The PDFs here are copies of the compiled sources, made on 2026-11-27. The code and results they
describe are in `../montecarlo/` (readable package and tests), `../code/` (the production
scripts) and `../results/`. The audits of code and results are in `../audit/`.

To refresh the copies after recompiling a source, run this from the repository root in PowerShell:

```powershell
$P = "problems/P003-hydrogen-imaginary-time"
Copy-Item "$P/article/article.pdf"          "$P/entrega-final/article.pdf"
Copy-Item "$P/article/ai-use.pdf"           "$P/entrega-final/ai-use.pdf"
Copy-Item "$P/montecarlo/docs/code-guide.pdf" "$P/entrega-final/code-guide.pdf"
```
