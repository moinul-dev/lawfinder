"""Give LawFinder only numbers and see which laws it finds."""
import time

import numpy as np

from lawfinder import find_laws

rng = np.random.default_rng(0)


def u(low, high, n=40):
    return rng.uniform(low, high, n)


def run(title, names, columns, y, **kw):
    start = time.time()
    law = find_laws(np.column_stack(columns), y, names, **kw)[-1]
    print(f"{title:<28} {str(law):<40} error={law.error:.1e}  {time.time() - start:.1f}s")


# Real planetary data: semi-major axis (AU) and period (years)
a = np.array([0.387, 0.723, 1.000, 1.524, 5.203, 9.537, 19.19, 30.07])
T = np.array([0.241, 0.615, 1.000, 1.881, 11.86, 29.45, 84.02, 164.8])
run("Kepler's 3rd law (real data)", ["a"], [a], T, tol=2e-3)

L = u(0.1, 5)
run("Pendulum period", ["L"], [L], 2 * np.pi * np.sqrt(L / 9.81))

m, v = u(1, 10), u(1, 10)
run("Kinetic energy", ["m", "v"], [m, v], 0.5 * m * v**2)

m1, m2, r = u(1, 10), u(1, 10), u(1, 5)
run("Newton's gravity", ["m1", "m2", "r"], [m1, m2, r], 6.674e-11 * m1 * m2 / r**2)
