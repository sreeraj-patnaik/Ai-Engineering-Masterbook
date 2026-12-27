"""Exact ranking and rank fusion. Vectors here are hand-authored features."""
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

texts = ["fee deadline", "library closing time", "project deadline"]
tf = TfidfVectorizer()
matrix = tf.fit_transform(texts)
sparse = (matrix @ tf.transform(["tuition deadline"]).T).toarray().ravel()
# [money, schedule] as two illustrative human labels.
features = np.array([[1., 1.], [0., .7], [.05, 1.]])
query = np.array([1., .8])
dense = features @ query / (np.linalg.norm(features, axis=1) * np.linalg.norm(query))
fused = np.zeros(len(texts))
for scores in (sparse, dense):
    for rank, i in enumerate(np.argsort(-scores, kind="stable"), 1):
        fused[i] += 1 / (60 + rank)
    print(scores.round(3))
print("fusion", [texts[i] for i in np.argsort(-fused)])
