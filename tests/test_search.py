import numpy as np
import pytest

from lawfinder import find_laws


def test_finds_kinetic_energy():
    rng = np.random.default_rng(1)
    X = rng.uniform(1, 10, (30, 2))
    y = 0.5 * X[:, 0] * X[:, 1] ** 2
    law = find_laws(X, y, ["m", "v"])[-1]
    assert law.error < 1e-9
    assert law.a == pytest.approx(0.5)


def test_keeps_offset_when_needed():
    x = np.linspace(1, 10, 20)
    law = find_laws(x[:, None], 3 * x + 7, ["x"])[-1]
    assert (law.a, law.b) == pytest.approx((3, 7))


def test_rejects_constant_target():
    with pytest.raises(ValueError):
        find_laws(np.ones((5, 1)), np.ones(5), ["x"])
