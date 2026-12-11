import numpy as np

from logistic_regression import MyOwnLogisticRegression


def test_logistic_regression_on_course_data_with_overlapping_clusters():
    rng = np.random.RandomState(42)
    class_zero = rng.randn(100, 2) + [1, 1]
    class_one = rng.randn(100, 2) + [3, 3]
    X = np.vstack((class_zero, class_one))
    y = np.repeat([0, 1], 100)

    model = MyOwnLogisticRegression(learning_rate=0.1, n_iters=2000)
    model.fit(X, y)

    assert np.mean(model.predict(X) == y) > 0.90


def test_logistic_regression_on_separable_test_data():
    rng = np.random.RandomState(42)
    centers = np.array([[1, 1], [3, 3]])
    y_train = np.repeat([0, 1], 100)
    y_test = np.repeat([0, 1], 60)
    # Bounded noise keeps both classes on opposite sides of x1 + x2 = 4.
    X_train = centers[y_train] + rng.uniform(-0.75, 0.75, size=(200, 2))
    X_test = centers[y_test] + rng.uniform(-0.75, 0.75, size=(120, 2))

    model = MyOwnLogisticRegression(learning_rate=0.1, n_iters=2000)
    model.fit(X_train, y_train)

    assert np.mean(model.predict(X_test) == y_test) > 0.95


def test_logistic_predict_returns_correct_shape_and_labels():
    X = np.array([[1, 2], [2, 3], [3, 4]])
    y = np.array([0, 1, 0])
    model = MyOwnLogisticRegression()
    model.fit(X, y)

    predictions = model.predict(X)

    assert predictions.shape == y.shape
    assert np.issubdtype(predictions.dtype, np.integer)
    assert set(predictions) <= {0, 1}
