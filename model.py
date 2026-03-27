import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline
import joblib

class FakeNewsModel:
    def __init__(self):
        self.pipeline = Pipeline([
            ('tfidf', TfidfVectorizer(stop_words='english')),
            ('clf', LogisticRegression())
        ])

    def train(self, data_path):
        df = pd.read_csv(data_path)

        X = df['text']
        y = df['label']

        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )

        self.pipeline.fit(X_train, y_train)
        print("Model trained successfully!")

        joblib.dump(self.pipeline, "fake_news_model.pkl")

    def load(self):
        self.pipeline = joblib.load("fake_news_model.pkl")

    def predict(self, text):
        return self.pipeline.predict([text])[0]

    def predict_proba(self, text):
        return self.pipeline.predict_proba([text])[0]
