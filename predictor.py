from pathlib import Path
import joblib
import pandas as pd

class ActivityPredictor:

    def __init__(self, model_dir=None):
        base_path = Path(__file__).resolve().parent
        model_dir = Path(model_dir) if model_dir else base_path

        self.model = joblib.load(model_dir / "activity_model.pkl")
        self.scaler = joblib.load(model_dir / "scaler.pkl")
        self.encoder = joblib.load(model_dir / "label_encoder.pkl")

    def predict(self, sensor_data):
        df = pd.DataFrame([sensor_data])

        if df.isnull().any(axis=None):
            raise ValueError("Sensor data contains missing values.")

        scaled = self.scaler.transform(df)
        prediction = self.model.predict(scaled)
        activity = self.encoder.inverse_transform(prediction)[0]

        proba = self.model.predict_proba(scaled)[0]
        confidence = float(proba.max() * 100)

        return activity, confidence