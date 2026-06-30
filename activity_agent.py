import pandas as pd
from datetime import datetime
from predictor import ActivityPredictor
from summary_generator import SummaryGenerator
from logger import ActivityLogger

class ActivityAgent:

    def __init__(self, model_dir=None, log_path="logs/Activity_Log.csv"):
        self.predictor = ActivityPredictor(model_dir=model_dir)
        self.summarizer = SummaryGenerator()
        self.logger = ActivityLogger(file_path=log_path)
        self.activity_history = []

    def analyze(self, sensor_data):
        if isinstance(sensor_data, pd.Series):
            sensor_data = sensor_data.to_dict()

        if not isinstance(sensor_data, dict):
            raise TypeError("Sensor data must be a dict or pandas Series.")

        activity, confidence = self.predictor.predict(sensor_data)
        summary = self.summarizer.generate(activity, confidence)

        self.logger.save(activity, confidence, details="Online inference")
        self.activity_history.append({
            "time": datetime.now(),
            "activity": activity,
            "confidence": confidence,
        })

        print(summary)

        return {
            "activity": activity,
            "confidence": confidence,
            "summary": summary,
        }

    def analyze_batch(self, dataframe):
        if isinstance(dataframe, str):
            dataframe = pd.read_csv(dataframe)

        if not isinstance(dataframe, pd.DataFrame):
            raise TypeError("Batch input must be a pandas DataFrame or a path to a CSV file.")

        reports = []
        for _, row in dataframe.iterrows():
            reports.append(self.analyze(row.to_dict()))

        return reports