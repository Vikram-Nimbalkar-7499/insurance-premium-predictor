from pathlib import Path
import pickle
import pandas as pd

MODEL_PATH = Path(__file__).resolve().parent.parent.parent / "models" / "best_model.pkl"

with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

MODEL_VERSION = "1.0.0"

def predict_output(user_input: dict) -> dict:
    input_df = pd.DataFrame([user_input])
    
    prediction = model.predict(input_df)[0]
    probabilities = model.predict_proba(input_df)[0]
    class_probs = {cls: round(float(prob), 4) for cls, prob in zip(model.classes_, probabilities)}

    return {
        "predicted_category": str(prediction),
        "confidence": round(float(max(probabilities)), 4),
        "class_probabilities": class_probs
    }
