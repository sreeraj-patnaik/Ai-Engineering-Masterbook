"""A complete two-layer XOR classifier. Rows are examples."""
import numpy as np

X = np.array([[0., 0.], [0., 1.], [1., 0.], [1., 1.]])
Y = np.array([[0.], [1.], [1.], [0.]])


def initialize():
    rng = np.random.default_rng(7)
    return [rng.normal(size=(2, 8)) * .5, np.zeros(8),
            rng.normal(size=(8, 1)) * .5, np.zeros(1)]


def step(params):
    W, b, V, c = params
    h = np.tanh(X @ W + b)
    z = h @ V + c
    p = 1 / (1 + np.exp(-z))
    loss = (np.logaddexp(0, z) - Y * z).mean()
    dz = (p - Y) / len(X)
    dh = (dz @ V.T) * (1 - h * h)
    return loss, p, [X.T @ dh, dh.sum(0), h.T @ dz, dz.sum(0)]


def gradcheck(params, eps=1e-5):
    errors = []
    for tensor, grad in zip(params, step(params)[2]):
        for index in np.ndindex(tensor.shape):
            saved = tensor[index]
            tensor[index] = saved + eps
            high = step(params)[0]
            tensor[index] = saved - eps
            low = step(params)[0]
            tensor[index] = saved
            errors.append(abs((high - low) / (2 * eps) - grad[index]))
    return max(errors)


if __name__ == "__main__":
    params = initialize()
    error = gradcheck(params)
    print("maximum gradient error", f"{error:.2e}")
    assert error < 1e-7
    for i in range(1501):
        loss, pred, grads = step(params)
        if i in (0, 100, 1500):
            print(i, round(loss, 5), pred.ravel().round(3))
        if i != 1500:
            for param, grad in zip(params, grads):
                param -= .2 * grad
    assert np.array_equal(pred > .5, Y)
