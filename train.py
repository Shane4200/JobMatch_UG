"""Train and persist the Job ScamGuard UG classifier."""

from pathlib import Path

import joblib

from src.config import MODELS_DIR, SCAM_CSV, SCAM_MODEL
from src.data_loader import load_scam_data
from src.scamguard import build_scam_model


def train_scam_model():
    df = load_scam_data(SCAM_CSV)
    texts = df["text"].tolist()
    labels = df["label"].astype(int).tolist()

    model = build_scam_model(texts, labels)

    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, SCAM_MODEL)
    print(f"Saved scam classifier to {SCAM_MODEL}")

    # Quick sanity report
    preds = model.predict(texts)
    correct = sum(int(p == l) for p, l in zip(preds, labels))
    print(f"Training accuracy: {correct}/{len(labels)} = {correct/len(labels):.2%}")
    return model


if __name__ == "__main__":
    train_scam_model()
