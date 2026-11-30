import re
from pathlib import Path
import joblib
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "Data" / "emails.csv"
OUTPUT_DIR = ROOT / "outputs"
MODEL_DIR = ROOT / "models"


def clean_email_text(text: str) -> str:
    """Basic cleaning required by the assignment before TF-IDF."""
    text = str(text)
    text = re.sub(r"<[^>]+>", " ", text)                 # HTML tags
    text = re.sub(r"https?://\S+|www\.\S+", " URL ", text)  # URLs
    text = re.sub(r"[^A-Za-z0-9\s]", " ", text)        # punctuation/symbols
    text = re.sub(r"\s+", " ", text).strip().lower()
    return text


class SpamDataPipeline:
    def __init__(self, test_size=0.2, random_state=42):
        self.test_size = test_size
        self.random_state = random_state

    def load_dataset(self):
        if not DATA_PATH.exists():
            raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")

        # latin-1 is kept because many common spam.csv files use this encoding.
        df = pd.read_csv(DATA_PATH, encoding="latin-1")

        # Dataset format: text = email content, spam = target label (0/1).
        if {"text", "spam"}.issubset(df.columns):
            df = df[["text", "spam"]].rename(columns={"spam": "label"}).copy()
        else:
            raise ValueError(
                "Dataset must contain columns ['text', 'spam']."
            )

        df = df.dropna(subset=["text", "label"]).copy()
        # Convert numeric target to the human-readable class names used by the model.
        df["label"] = pd.to_numeric(df["label"], errors="coerce")
        df = df[df["label"].isin([0, 1])].copy()
        df["label"] = df["label"].map({0: "ham", 1: "spam"})
        df["text"] = df["text"].map(clean_email_text)
        df = df[df["text"].str.len() > 0].copy()

        before = len(df)
        df = df.drop_duplicates(subset=["text"], keep="first").reset_index(drop=True)
        removed = before - len(df)

        print(f"Loaded usable rows before duplicate removal: {before}")
        print(f"Duplicate email texts removed: {removed}")
        print(f"Unique usable rows: {len(df)}")
        print("Class distribution:")
        print(df["label"].value_counts())

        if df["label"].nunique() != 2:
            raise ValueError("Both 'ham' and 'spam' classes are required.")
        if df["label"].value_counts().min() < 2:
            raise ValueError("Each class needs at least two unique samples for a stratified split.")

        return df

    def split(self, df):
        return train_test_split(
            df["text"],
            df["label"],
            test_size=self.test_size,
            random_state=self.random_state,
            stratify=df["label"],
        )


class SpamClassifierTrainer:
    LABEL_ORDER = ["ham", "spam"]

    def __init__(self):
        self.pipeline = Pipeline([
            ("tfidf", TfidfVectorizer(stop_words="english", max_features=3000)),
            ("clf", MultinomialNB()),
        ])
        self.search = None
        self.best_model = None

    def train(self, X_train, y_train):
        # Keep CV feasible even for a very small educational dataset.
        min_class_count = int(y_train.value_counts().min())
        cv = min(3, min_class_count)
        if cv < 2:
            raise ValueError("Not enough training samples per class for cross-validation.")

        param_grid = {
            "tfidf__ngram_range": [(1, 1), (1, 2)],
            "clf__alpha": [0.1, 0.5, 1.0, 2.0],
        }

        self.search = GridSearchCV(
            self.pipeline,
            param_grid=param_grid,
            cv=cv,
            scoring="f1_macro",
            n_jobs=1,
        )
        self.search.fit(X_train, y_train)
        self.best_model = self.search.best_estimator_

        print(f"\nBest parameters: {self.search.best_params_}")
        print(f"Best CV macro-F1: {self.search.best_score_:.4f}")

    def evaluate(self, X_test, y_test):
        y_pred = self.best_model.predict(X_test)
        acc = accuracy_score(y_test, y_pred)

        print(f"\nTest accuracy: {acc * 100:.2f}%\n")
        print(classification_report(
            y_test,
            y_pred,
            labels=self.LABEL_ORDER,
            target_names=["ham", "spam"],
            digits=4,
            zero_division=0,
        ))

        cm = confusion_matrix(y_test, y_pred, labels=self.LABEL_ORDER)
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        plt.figure(figsize=(6, 5))
        sns.heatmap(
            cm,
            annot=True,
            fmt="d",
            cmap="Reds",
            xticklabels=self.LABEL_ORDER,
            yticklabels=self.LABEL_ORDER,
        )
        plt.title("Spam Email Confusion Matrix")
        plt.ylabel("Actual Label")
        plt.xlabel("Predicted Label")
        plt.tight_layout()
        plt.savefig(OUTPUT_DIR / "spam_confusion_matrix_fixed.png", dpi=150)
        plt.close()

        return acc

    def save_model(self):
        MODEL_DIR.mkdir(parents=True, exist_ok=True)
        # Saving one complete Pipeline prevents forgetting TF-IDF at inference time.
        joblib.dump(self.best_model, MODEL_DIR / "spam_pipeline.pkl")

    def predict_email(self, email_text: str):
        cleaned = clean_email_text(email_text)
        label = self.best_model.predict([cleaned])[0]
        probabilities = self.best_model.predict_proba([cleaned])[0]
        prob_map = dict(zip(self.best_model.classes_, probabilities))
        return label, prob_map


if __name__ == "__main__":
    data_pipeline = SpamDataPipeline(test_size=0.2, random_state=42)
    df = data_pipeline.load_dataset()
    X_train, X_test, y_train, y_test = data_pipeline.split(df)

    trainer = SpamClassifierTrainer()
    trainer.train(X_train, y_train)
    trainer.evaluate(X_test, y_test)
    trainer.save_model()

    demo_email = "Congratulations! Claim your free cash prize now by clicking this link!"
    label, probabilities = trainer.predict_email(demo_email)
    print(f"\nDemo email: {demo_email}")
    print(f"Prediction: {label}")
    print(f"Probabilities: {probabilities}")
