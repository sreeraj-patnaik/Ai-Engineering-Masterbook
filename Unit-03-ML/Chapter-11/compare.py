"""Small deterministic examples. Model selection uses the validation split."""
from sklearn.datasets import make_moons, make_regression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, PolynomialFeatures
from sklearn.pipeline import make_pipeline
from sklearn.dummy import DummyClassifier, DummyRegressor
from sklearn.linear_model import LogisticRegression, LinearRegression, Ridge, Lasso, ElasticNet
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.svm import SVC
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score, mean_absolute_error
from sklearn.cluster import KMeans, DBSCAN, AgglomerativeClustering
from sklearn.decomposition import PCA
from sklearn.metrics import adjusted_rand_score


def classification():
    X, y = make_moons(n_samples=400, noise=.22, random_state=7)
    a, test, b, gold = train_test_split(X, y, test_size=.2, random_state=7, stratify=y)
    train, valid, labels, truth = train_test_split(
        a, b, test_size=.25, random_state=9, stratify=b)
    models = [DummyClassifier(strategy="most_frequent"), LogisticRegression(),
              KNeighborsClassifier(9), GaussianNB(), DecisionTreeClassifier(max_depth=4, random_state=7),
              RandomForestClassifier(n_estimators=60, random_state=7),
              GradientBoostingClassifier(random_state=7), SVC(C=3)]
    scores = []
    for model in models:
        pipe = make_pipeline(StandardScaler(), model)
        pred = pipe.fit(train, labels).predict(valid)
        score = f1_score(truth, pred, zero_division=0)
        print(type(model).__name__, "validation F1", round(score, 3))
        scores.append((score, pipe))
    best = max(scores, key=lambda item: item[0])[1]
    pred = best.fit(a, b).predict(test)
    print("selected", type(best[-1]).__name__)
    print("test accuracy", accuracy_score(gold, pred))
    print("test matrix", confusion_matrix(gold, pred).tolist())


def regression():
    X, y = make_regression(n_samples=160, n_features=3, noise=10, random_state=8)
    train, valid, labels, truth = train_test_split(X, y, random_state=4)
    for model in [DummyRegressor(), LinearRegression(), Ridge(), Lasso(), ElasticNet(),
                  make_pipeline(PolynomialFeatures(2, include_bias=False), Ridge())]:
        pipe = make_pipeline(StandardScaler(), model)
        pred = pipe.fit(train, labels).predict(valid)
        print(type(model).__name__, "validation MAE", round(mean_absolute_error(truth, pred), 2))


def clustering():
    X, y = make_moons(n_samples=200, noise=.05, random_state=7)
    for model in [KMeans(n_clusters=2, n_init=10, random_state=7),
                  AgglomerativeClustering(n_clusters=2), DBSCAN(eps=.19)]:
        groups = model.fit_predict(X)
        print(type(model).__name__, "ARI", round(adjusted_rand_score(y, groups), 3))
    print("PCA variance fractions", PCA().fit(X).explained_variance_ratio_.round(3))


if __name__ == "__main__":
    from threadpoolctl import threadpool_limits
    with threadpool_limits(limits=1):
        classification()
        regression()
        clustering()
