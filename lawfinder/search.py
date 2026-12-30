"""Symbolic regression by exhaustive bottom-up search.

Builds every formula from small to large, throws away formulas that give the
same numbers as a simpler one, and fits  y = a*f(x) + b  to each survivor.
"""
from dataclasses import dataclass

import numpy as np

UNARY = {
    "sqrt": (np.sqrt, "sqrt({})"),
    "square": (np.square, "({})^2"),
    "inv": (lambda x: 1.0 / x, "1/({})"),
    "log": (np.log, "log({})"),
    "exp": (np.exp, "exp({})"),
    "sin": (np.sin, "sin({})"),
}
# name: (function, template, is_commutative)
BINARY = {
    "add": (np.add, "({} + {})", True),
    "sub": (np.subtract, "({} - {})", False),
    "mul": (np.multiply, "({} * {})", True),
    "div": (np.divide, "({} / {})", False),
}


@dataclass
class Law:
    formula: str
    a: float
    b: float
    error: float  # RMSE divided by std(y); 0 is perfect
    size: int     # number of symbols in the formula

    def __str__(self):
        text = f"{self.a:.6g} * {self.formula}"
        if self.b:
            text += f" {'+' if self.b > 0 else '-'} {abs(self.b):.6g}"
        return text


def _fit(f, y):
    """Least-squares a, b for y = a*f + b. Returns (a, b, relative error)."""
    scale = np.std(y)
    # First try without an offset: most physical laws do not need one.
    ff = float(f @ f)
    if ff > 0:
        a = float(f @ y) / ff
        err = float(np.sqrt(np.mean((a * f - y) ** 2)) / scale)
    else:
        a, err = 0.0, np.inf
    fc = f - f.mean()
    var = float(fc @ fc)
    if var > 0:
        a2 = float(fc @ (y - y.mean())) / var
        b2 = float(y.mean() - a2 * f.mean())
        err2 = float(np.sqrt(np.mean((a2 * f + b2 - y) ** 2)) / scale)
        # Keep the offset only if it helps a lot.
        if err2 < err * 0.5:
            return a2, b2, err2
    return a, 0.0, err


def find_laws(X, y, names, max_size=6, tol=1e-6, limit=2_000_000):
    """Return the Pareto front: each entry is more accurate than all simpler ones.

    X: array (samples, variables). y: array (samples,). names: variable names.
    The search stops at the first size whose error is <= tol.
    """
    X = np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=float)
    if X.ndim != 2 or X.shape != (len(y), len(names)):
        raise ValueError("X must have shape (len(y), len(names))")
    if len(y) < 4 or np.std(y) == 0:
        raise ValueError("need at least 4 samples and a non-constant target")

    levels = {}
    seen = set()
    front = []
    best = Law("", 0, 0, np.inf, 0)

    def consider(values, make_formula, size, level):
        nonlocal best
        if not np.all(np.isfinite(values)) or np.max(np.abs(values)) > 1e12:
            return
        key = np.array2string(values[:8], precision=9, separator=",")
        if key in seen:
            return
        seen.add(key)
        formula = make_formula()
        level.append((formula, values))
        a, b, err = _fit(values, y)
        if err < best.error * 0.99:
            best = Law(formula, a, b, err, size)
            if front and front[-1].size == size:
                front[-1] = best
            else:
                front.append(best)

    with np.errstate(all="ignore"):
        for size in range(1, max_size + 1):
            level = levels[size] = []
            if size == 1:
                for i, name in enumerate(names):
                    consider(X[:, i], lambda: name, size, level)
            else:
                for fn, tpl in UNARY.values():
                    for text, v in levels[size - 1]:
                        consider(fn(v), lambda: tpl.format(text), size, level)
                for left in range(1, size - 1):
                    right = size - 1 - left
                    for fn, tpl, commutative in BINARY.values():
                        if commutative and left > right:
                            continue
                        for lt, lv in levels[left]:
                            for rt, rv in levels[right]:
                                consider(fn(lv, rv), lambda: tpl.format(lt, rt), size, level)
                            if len(seen) > limit:
                                return front
            if best.error <= tol:
                break
    return front
