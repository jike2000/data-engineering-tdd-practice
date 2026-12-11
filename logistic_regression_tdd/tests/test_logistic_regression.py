import numpy as np

from logistic_regression import MyOwnLogisticRegression


def test_logistic_regression_on_synthetic_data():
    rng = np.random.RandomState(42)
    class_zero = rng.randn(100, 2) + [1, 1]
    class_one = rng.randn(100, 2) + [3, 3]
    X = np.vstack((class_zero, class_one))
    y = np.repeat([0, 1], 100)

    model = MyOwnLogisticRegression(learning_rate=0.1, n_iters=2000)
    model.fit(X, y)

    assert np.mean(model.predict(X) == y) > 0.95
