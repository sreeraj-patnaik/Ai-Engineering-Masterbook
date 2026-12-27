"""Fit vocabulary and IDF on training messages only."""
import unicodedata
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline


def normalize(text):
    return unicodedata.normalize("NFC", text).casefold()


train = ["pay fee online", "fee receipt", "ఫీజు payment", "tuition fee",
         "borrow books", "library closes", "library hours", "return book"]
labels = ["fees"] * 4 + ["library"] * 4
queries = ["ఫీజు receipt", "library timings", "fees", "bus"]
for mode, options in [
    ("word", dict(tokenizer=str.split, token_pattern=None)),
    ("char", dict(analyzer="char_wb", ngram_range=(3, 5))),
]:
    vectorizer = TfidfVectorizer(preprocessor=normalize, **options)
    model = make_pipeline(vectorizer, MultinomialNB(alpha=1.0))
    model.fit(train, labels)
    for query in queries:
        row = vectorizer.transform([query])
        answer = model.predict([query])[0] if row.nnz else "no signal"
        print(mode, query, "features", row.nnz, "route", answer)
