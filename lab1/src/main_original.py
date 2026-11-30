import os
import joblib
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


class SpamDataPipeline:
    def __init__(self, test_size=0.2, random_state=42):
        self.test_size = test_size
        self.random_state = random_state
        self.tfidf = TfidfVectorizer(stop_words='english', max_features=3000)

    def load_and_preprocess(self):
        data = {
            'text': [
                "Free money now!!! Click here to win cash prize!",
                "Hey, are we still meeting for lunch today?",
                "URGENT! Your mobile number has won £2000 bonus. Call now!",
                "Don't forget to submit the ML project report by tomorrow.",
                "Win a free iPhone by participating in this survey!",
                "Can you review the attached document for our meeting?",
                "Congratulations! You're selected for a special loan offer.",
                "Let's catch up over coffee this weekend.",
                "Get cheap loans with 0% interest immediately! Click link.",
                "Hi Team, please find the meeting notes attached."
            ] * 20,
            'label': ['spam', 'ham', 'spam', 'ham', 'spam', 'ham', 'spam', 'ham', 'spam', 'ham'] * 20
        }
        df = pd.DataFrame(data)

        os.makedirs('data', exist_ok=True)
        df.to_csv('data/spam.csv', index=False)

        X_train_raw, X_test_raw, y_train, y_test = train_test_split(
            df['text'], df['label'], test_size=self.test_size, random_state=self.random_state, stratify=df['label']
        )

        X_train_tfidf = self.tfidf.fit_transform(X_train_raw)
        X_test_tfidf = self.tfidf.transform(X_test_raw)

        return X_train_tfidf, X_test_tfidf, y_train, y_test, list(df['label'].unique())


class SpamClassifierTrainer:
    def __init__(self):
        self.model = MultinomialNB()

    def train(self, X_train, y_train):
        self.model.fit(X_train, y_train)

    def evaluate_and_save(self, X_test, y_test, target_names, tfidf_vectorizer):
        y_pred = self.model.predict(X_test)

        print(f"\nAccuracy: {accuracy_score(y_test, y_pred) * 100:.2f}%\n")
        print(classification_report(y_test, y_pred, target_names=target_names))

        os.makedirs('outputs', exist_ok=True)
        plt.figure(figsize=(6, 5))
        cm = confusion_matrix(y_test, y_pred)
        sns.heatmap(cm, annot=True, fmt='d', cmap='Reds', xticklabels=target_names, yticklabels=target_names)
        plt.title("Spam Email Confusion Matrix")
        plt.ylabel("Actual Label")
        plt.xlabel("Predicted Label")
        plt.tight_layout()
        plt.savefig("outputs/spam_confusion_matrix.png")
        plt.close()

        os.makedirs('models', exist_ok=True)
        joblib.dump(self.model, "models/spam_model.pkl")
        joblib.dump(tfidf_vectorizer, "models/tfidf_vectorizer.pkl")


if __name__ == "__main__":
    pipeline = SpamDataPipeline()
    X_train, X_test, y_train, y_test, target_names = pipeline.load_and_preprocess()

    trainer = SpamClassifierTrainer()
    trainer.train(X_train, y_train)
    trainer.evaluate_and_save(X_test, y_test, target_names, pipeline.tfidf)