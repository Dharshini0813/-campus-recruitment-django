"""
Trains the placement-prediction RandomForest model and pickles it to
recruitment/ml/model.pkl.

Run from the project root:

    python train_model.py

If `dataset.csv` is not present in the project root, a synthetic dataset
is generated so the model still trains out of the box.
"""

import os
import pickle
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier


BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "dataset.csv"
MODEL_DIR = BASE_DIR / "recruitment" / "ml"
MODEL_PATH = MODEL_DIR / "model.pkl"


def generate_synthetic_dataset(n=500, seed=42):
    """Create a plausible dataset of (aptitude, technical, communication, label)."""
    rng = np.random.default_rng(seed)
    aptitude = rng.integers(0, 11, size=n)
    technical = rng.integers(0, 11, size=n)
    communication = rng.integers(0, 11, size=n)

    # Heuristic: a candidate is "placement-ready" when the weighted score is high.
    weighted = 0.4 * aptitude + 0.35 * technical + 0.25 * communication
    noise = rng.normal(0, 0.6, size=n)
    label = ((weighted + noise) >= 6).astype(int)

    return pd.DataFrame({
        'aptitude': aptitude,
        'technical': technical,
        'communication': communication,
        'label': label,
    })


def main():
    if DATASET_PATH.exists():
        print(f"📂 Loading dataset from {DATASET_PATH}")
        df = pd.read_csv(DATASET_PATH)
    else:
        print("⚙ No dataset.csv found — generating a synthetic dataset.")
        df = generate_synthetic_dataset()
        df.to_csv(DATASET_PATH, index=False)
        print(f"💾 Saved synthetic dataset → {DATASET_PATH}")

    X = df[['aptitude', 'technical', 'communication']]
    y = df['label']

    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X, y)

    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    with open(MODEL_PATH, 'wb') as f:
        pickle.dump(model, f)

    print(f"✅ Model trained successfully and saved → {MODEL_PATH}")
    print(f"   Training accuracy: {model.score(X, y):.3f}")


if __name__ == '__main__':
    main()
