import pandas as pd
import joblib
from pathlib import Path

from sklearn.model_selection import StratifiedKFold, cross_validate
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import train_test_split

# Project paths
BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "emails.csv"
MODEL_DIR = BASE_DIR / "models"
MODEL_PATH = MODEL_DIR / "phishing_model.joblib"

# Load dataset
df = pd.read_csv(DATA_PATH)

# Validate dataset
if not {"text", "label"}.issubset(df.columns):
    raise ValueError("Dataset must contain text and label columns.")

df = df.dropna(subset=["text", "label"])
df["text"] = df["text"].astype(str)
df["label"] = df["label"].str.strip().str.lower()

if not set(df["label"].unique()).issubset({"phishing", "legitimate"}):
    raise ValueError("Labels must be phishing or legitimate.")

print("\n===== DATASET INFORMATION =====")
print("Total emails:", len(df))
print("\nClass distribution:")
print(df["label"].value_counts())

# Build machine learning pipeline
pipeline = Pipeline([
    ("tfidf", TfidfVectorizer(
        lowercase=True,
        stop_words="english",
        ngram_range=(1, 2),
        max_features=5000
    )),
    ("classifier", MultinomialNB(alpha=0.5))
])

# Stratified 5-fold cross-validation
print("\n===== 5-FOLD CROSS-VALIDATION =====")

cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

scoring = ["accuracy", "precision_macro", "recall_macro", "f1_macro"]

cv_results = cross_validate(
    pipeline,
    df["text"],
    df["label"],
    cv=cv,
    scoring=scoring
)

for metric in scoring:
    scores = cv_results["test_" + metric]
    print(f"{metric}: {scores.mean():.3f} (+/- {scores.std():.3f})")

# Separate holdout evaluation
print("\n===== HOLDOUT TEST EVALUATION =====")

X_train, X_test, y_train, y_test = train_test_split(
    df["text"],
    df["label"],
    test_size=0.20,
    random_state=42,
    stratify=df["label"]
)

pipeline.fit(X_train, y_train)
predictions = pipeline.predict(X_test)

print("\nClassification Report:")
print(classification_report(y_test, predictions, zero_division=0))

print("Confusion Matrix:")
print(confusion_matrix(y_test, predictions, labels=["legitimate", "phishing"]))

# Train final model using the complete dataset
print("\n===== TRAINING FINAL MODEL =====")

pipeline.fit(df["text"], df["label"])

MODEL_DIR.mkdir(parents=True, exist_ok=True)
joblib.dump(pipeline, MODEL_PATH)

print("\nModel saved successfully!")
print("Model location:", MODEL_PATH)
print("\nTraining completed.")