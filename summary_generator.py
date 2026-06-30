from datetime import datetime

class SummaryGenerator:

    ACTIVITY_RECOMMENDATIONS = {
        "Walking": "Keep a steady pace and take a short stretch break every 20 minutes.",
        "Running": "Stay hydrated and listen to your body for signs of fatigue.",
        "Sitting": "Try standing or walking periodically to reduce sedentary strain.",
        "Lying Down": "If this is unintended, check posture and consider a short walk.",
        "Standing": "Shift weight occasionally and change posture to stay comfortable.",
    }

    def generate(self, activity, confidence):
        if confidence < 60:
            status = "The detected activity is uncertain. Review the sensor input or collect additional readings."
            recommendation = "Verify the device placement and capture another sample."
        else:
            status = f"The system is confident that the user is currently performing '{activity}'."
            recommendation = self.ACTIVITY_RECOMMENDATIONS.get(
                activity,
                "Maintain healthy physical activity and stay hydrated."
            )

        summary = (
            "==============================\n"
            "Activity Monitoring Summary\n"
            "==============================\n"
            f"Time : {datetime.now()}\n"
            f"Detected Activity : {activity}\n"
            f"Confidence : {confidence:.2f} %\n"
            "\n"
            "Status :\n"
            f"{status}\n"
            "\n"
            "Recommendation :\n"
            f"{recommendation}\n"
            "==============================\n"
        )

        return summary