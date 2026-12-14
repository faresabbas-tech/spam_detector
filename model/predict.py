from pathlib import Path

import joblib

from .preprocess import clean_text

MODEL_PATH = Path(__file__).parent / "spam_model.pkl"


def load_model():
    if not MODEL_PATH.exists():
        raise FileNotFoundError("model/spam_model.pkl not found. Run the notebook first.")
    return joblib.load(MODEL_PATH)


def inference(data, model=None):
    """Return the label and spam probability for one message."""
    model = model or load_model()
    classes = list(model.classes_)
    proba = model.predict_proba([clean_text(data)])[0]
    spam = float(proba[classes.index(1)])
    return {"label": "spam" if spam >= 0.5 else "ham", "spam_probability": spam}
