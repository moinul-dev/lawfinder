# Contributing

1. `pip install -e . pytest`
2. Make your change and add a test.
3. Run `pytest`, then open a pull request.

Good first ideas:
- Add a law to `examples/rediscover.py` (Ohm, Coulomb, ideal gas).
- Add unit checking, so impossible formulas are skipped.
- Fit constants inside formulas.

If you change the search, change it in both `lawfinder/search.py` and `docs/index.html`.
