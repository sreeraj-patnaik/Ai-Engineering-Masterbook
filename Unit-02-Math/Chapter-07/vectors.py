"""Each row is a document. The last row deliberately has no signal."""
import numpy as np

docs = np.array([[3, 4], [10, 0], [0, 0]], dtype=float)
q = np.array([3., 4.])
norms = np.linalg.norm(docs, axis=1)
dots = docs @ q
denom = norms * np.linalg.norm(q)
cos = np.divide(dots, denom, out=np.zeros_like(dots), where=denom > 0)
print("dot", dots, "cosine", cos)
scores = np.array([1000., 1001., 1002.])
weights = np.exp(scores - scores.max())
prob = weights / weights.sum()
print("probabilities", prob.round(4), "loss", round(-np.log(prob[2]), 4))
assert np.allclose(cos, [1, .6, 0]) and np.isclose(prob.sum(), 1)
