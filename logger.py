import pandas as pd
import os
from datetime import datetime

class ActivityLogger:

    def __init__(self, file_path="logs/Activity_Log.csv"):
        self.file_path = file_path
        self._ensure_log_file()

    def _ensure_log_file(self):
        directory = os.path.dirname(self.file_path) or "."
        os.makedirs(directory, exist_ok=True)

        if not os.path.exists(self.file_path):
            df = pd.DataFrame(columns=["Time", "Activity", "Confidence", "Details"])
            df.to_csv(self.file_path, index=False)

    def save(self, activity, confidence, details=None):
        df = pd.read_csv(self.file_path)
        new = pd.DataFrame({
            "Time": [datetime.now()],
            "Activity": [activity],
            "Confidence": [confidence],
            "Details": [details or ""]
        })

        df = pd.concat([df, new], ignore_index=True)
        df.to_csv(self.file_path, index=False)
        print(f"Logged activity '{activity}' with confidence {confidence:.1f}%.")