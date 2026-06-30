import argparse
from pathlib import Path
import pandas as pd
from activity_agent import ActivityAgent
from utils import read_sensor_csv


def main():
    parser = argparse.ArgumentParser(description="Run the activity monitoring agent on sensor data.")
    parser.add_argument(
        "--input",
        type=str,
        default="data/new_sensor_data.csv",
        help="Path to the sensor data CSV file.",
    )
    parser.add_argument(
        "--log",
        type=str,
        default="logs/Activity_Log.csv",
        help="Path to the activity log file.",
    )
    args = parser.parse_args()

    path = Path(args.input)
    if not path.exists():
        raise FileNotFoundError(f"Sensor data file not found: {args.input}")

    data = read_sensor_csv(args.input)
    agent = ActivityAgent(log_path=args.log)

    if len(data) > 1:
        agent.analyze_batch(data)
    else:
        agent.analyze(data.iloc[0].to_dict())


if __name__ == "__main__":
    main()