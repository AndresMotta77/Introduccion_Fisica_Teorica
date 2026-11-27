"""
render_equations.py -- render every entry of equations.py to a transparent PNG.

Each equation is typeset by pdflatex (standalone class, amsmath, Latin Modern, 12 pt, colour #14213D)
and rasterised with pdftocairo at 432 dpi, i.e. 6 px per bp: twice the display scale of 3 px per bp
(a 12 pt em shown as about 36 px). sizes.json records the display width and height (half the PNG).
Usage: python3 render_equations.py [out_dir]
"""
import json, os, subprocess, sys, tempfile, shutil
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
from equations import EQ

OUT = sys.argv[1] if len(sys.argv) > 1 else "png"
os.makedirs(OUT, exist_ok=True)
TEMPLATE = r"""\documentclass[12pt,border=2pt]{standalone}
\usepackage{lmodern}
\usepackage{amsmath,amssymb}
\usepackage{xcolor}
\definecolor{ink}{HTML}{%s}
\begin{document}
\color{ink}$\displaystyle %s$
\end{document}
"""

def render(item, colour="14213D", suffix=""):
    key, tex = item
    work = tempfile.mkdtemp()
    try:
        with open(os.path.join(work, "eq.tex"), "w") as f:
            f.write(TEMPLATE % (colour, tex))
        r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "eq.tex"],
                           cwd=work, capture_output=True, text=True)
        if r.returncode != 0:
            return key, None, r.stdout[-1500:]
        target = os.path.join(OUT, f"eq-{key}{suffix}")
        subprocess.run(["pdftocairo", "-png", "-r", "432", "-transp", "-singlefile",
                        os.path.join(work, "eq.pdf"), target], check=True)
        w, h = Image.open(target + ".png").size
        return key, (w, h), None
    finally:
        shutil.rmtree(work)

with ThreadPoolExecutor(8) as ex:
    results = list(ex.map(render, EQ.items()))
sizes, failed = {}, []
for key, wh, err in results:
    if wh is None:
        failed.append(key)
        print(f"FAILED {key}\n{err}")
    else:
        sizes[key] = {"png": f"eq-{key}.png", "px": list(wh), "display": [round(wh[0] / 2), round(wh[1] / 2)]}
with open(os.path.join(OUT, "sizes.json"), "w") as f:
    json.dump(sizes, f, indent=1)
print(f"rendered {len(sizes)} of {len(EQ)} equations" + (f"; failed: {failed}" if failed else ""))
