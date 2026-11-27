"""
ast_compare.py -- round 2: confirms that slice_kernel.py (the code under test) differs
from its round-1 version only in docstrings.  Parses both files, removes every
docstring (first statement of module/class/function if it is a string literal),
and compares the abstract syntax trees.  Comments are not part of the AST.
python 3.13.18.  Run (from this directory):  python3 ast_compare.py
"""
import ast

def strip(path):
    t = ast.parse(open(path).read())
    for n in ast.walk(t):
        if isinstance(n, (ast.FunctionDef, ast.ClassDef, ast.Module)) and n.body \
                and isinstance(n.body[0], ast.Expr) and isinstance(getattr(n.body[0], 'value', None), ast.Constant) \
                and isinstance(n.body[0].value.value, str):
            n.body = n.body[1:] or [ast.Pass()]
    return ast.dump(t)

same = strip('/home/claude/p003/code/slice_kernel.py') == strip('/home/claude/p003/r2/code/slice_kernel.py')
print("slice_kernel.py: executable code identical to round 1 (docstrings stripped):", same)
for f in ("run_spectrum.py", "run_spectrum_small.py", "check_a.py", "check_c_controls.py", "hydrogen_exact.py"):
    print(f"{f}: identical to round 1 including docstrings:",
          open(f'/home/claude/p003/code/{f}').read() == open(f'/home/claude/p003/r2/code/{f}').read())
