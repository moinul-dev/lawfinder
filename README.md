# 🔭 LawFinder

**Give it numbers. It gives you back the law of physics.**

Kepler needed years to find that a planet's period grows as distance^1.5.
LawFinder gets there from 8 rows of data in under a second.

![LawFinder finding Kepler's third law](docs/demo.gif)

**[▶ Try it in your browser](https://YOUR_USERNAME.github.io/lawfinder/)** (no install)

```text
Kepler's 3rd law (real data)  0.999458 * (a * sqrt(a))
Pendulum period               2.00607 * sqrt(L)            # = 2π/√9.81
Kinetic energy                0.5 * (m * (v)^2)
Newton's gravity              6.674e-11 * (m1 * (m2 / (r)^2))
```

Kepler uses real planetary values; the other three use generated, noise-free data.

## Try it

```bash
pip install -e .
python examples/rediscover.py
lawfinder examples/kepler.csv --tol 2e-3
```

Your own data: a CSV with a header row, with the value to explain in the last column.

```python
from lawfinder import find_laws
law = find_laws(X, y, ["m", "v"])[-1]
print(law)
```

## How it works

1. Build every formula, smallest first, from `+ - * /`, `sqrt`, `square`, `1/x`, `log`, `exp`, `sin`.
2. Skip any formula that gives the same numbers as a simpler one.
3. Fit `y = a*formula + b` by least squares.
4. Report the Pareto front: each line is longer and more accurate than the one above.

The whole search is one short file: [`lawfinder/search.py`](lawfinder/search.py).

## Limits

- Search time grows exponentially with formula size. Keep to a few variables.
- Constants inside a formula (such as `sin(3*x)`) are not fitted.
- Noisy data needs a larger `--tol`, and can favour a wrong formula.
- A good fit is not proof of a physical law. Check units and test on new data.

For serious research use [PySR](https://github.com/MilesCranmer/PySR) or AI Feynman.
LawFinder is meant to be small enough to read and learn from.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). New example laws are very welcome.

## License

MIT
