import numpy as np
import pytest

from linear_regression import MyOwnLinearRegression


def test_linear_regression_on_random_data():
    rng = np.random.RandomState(42)
    X = rng.rand(100, 1) * 10
    y = 3.0 * X[:, 0] + 2.0 + rng.randn(100) * 0.5

    model = MyOwnLinearRegression(learning_rate=0.01, n_iters=2000)
    model.fit(X, y)

    assert model.weights[0] == pytest.approx(3.0, abs=0.3)
    assert model.bias == pytest.approx(2.0, abs=0.3)
