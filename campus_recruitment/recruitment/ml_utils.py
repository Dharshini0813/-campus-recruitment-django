"""
ML & feedback helpers — direct port of the original utils.py from the
Streamlit project, adapted to load the model from Django settings.

If the trained model file is missing, a lightweight rule-based fallback is
used so the app still runs out of the box.
"""

import os
import pickle
import numpy as np
import pandas as pd
from django.conf import settings

FEATURE_COLS = ['aptitude', 'technical', 'communication']


def _features(apt, tech, comm):
    """Wrap features in a DataFrame so sklearn matches its training column names."""
    return pd.DataFrame([[apt, tech, comm]], columns=FEATURE_COLS)


# -------------------------------------------------------------------
# Model loading (lazy, with a safe fallback)
# -------------------------------------------------------------------
_model = None


def _load_model():
    """Try to load the pickled RandomForest model. Returns None if absent."""
    global _model
    if _model is not None:
        return _model

    model_path = getattr(settings, 'ML_MODEL_PATH', None)
    if model_path and os.path.exists(model_path):
        try:
            with open(model_path, 'rb') as f:
                _model = pickle.load(f)
        except Exception:
            _model = None
    return _model


def _rule_based_predict(apt, tech, comm):
    """Fallback rule: average >= 6 → ready."""
    avg = (apt + tech + comm) / 3
    return 1 if avg >= 6 else 0


def _rule_based_proba(apt, tech, comm):
    """Fallback confidence based on distance from threshold."""
    avg = (apt + tech + comm) / 3
    # Confidence scales with how far avg is from the midpoint (5)
    diff = abs(avg - 5) / 5  # 0..1
    confidence = 0.55 + 0.40 * diff
    return min(max(confidence, 0.5), 0.99)


# -------------------------------------------------------------------
# 🎯 Predict placement status
# -------------------------------------------------------------------
def predict_status(apt, tech, comm):
    """Return 'Placement Ready 🎉' or 'Not Ready ❌'."""
    model = _load_model()
    if model is not None:
        data = _features(apt, tech, comm)
        result = model.predict(data)[0]
    else:
        result = _rule_based_predict(apt, tech, comm)

    return "Placement Ready 🎉" if int(result) == 1 else "Not Ready ❌"


# -------------------------------------------------------------------
# 📊 Prediction confidence
# -------------------------------------------------------------------
def predict_confidence(apt, tech, comm):
    """Return confidence percentage (0–100)."""
    model = _load_model()
    if model is not None:
        data = _features(apt, tech, comm)
        prob = model.predict_proba(data)[0]
        confidence = max(prob) * 100
    else:
        confidence = _rule_based_proba(apt, tech, comm) * 100
    return round(float(confidence), 2)


# -------------------------------------------------------------------
# 💡 Recommendation system
# -------------------------------------------------------------------
def recommendation(apt, tech, comm):
    """Suggest improvement area based on weakest skill."""
    if apt <= tech and apt <= comm:
        return "📘 Improve Aptitude Skills (Practice more quantitative & reasoning questions)"
    elif tech <= apt and tech <= comm:
        return "💻 Focus on Technical Skills (Coding, DBMS, Core subjects)"
    else:
        return "🗣 Improve Communication Skills (Speaking, HR questions, confidence)"


# -------------------------------------------------------------------
# 📈 Score analysis
# -------------------------------------------------------------------
def analyze_scores(apt, tech, comm):
    """Return performance category."""
    avg = (apt + tech + comm) / 3
    if avg >= 8:
        return "Excellent Performance ⭐"
    elif avg >= 6:
        return "Good Performance 👍"
    elif avg >= 4:
        return "Average Performance ⚠"
    else:
        return "Poor Performance ❌"


# -------------------------------------------------------------------
# 📊 Detailed feedback
# -------------------------------------------------------------------
def detailed_feedback(apt, tech, comm):
    """Per-section strong/weak labels."""
    return {
        "Aptitude": "Strong" if apt >= 7 else "Needs Improvement",
        "Technical": "Strong" if tech >= 7 else "Needs Improvement",
        "Communication": "Strong" if comm >= 7 else "Needs Improvement",
    }
