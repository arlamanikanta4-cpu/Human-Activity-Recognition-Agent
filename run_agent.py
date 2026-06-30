import zipfile
import pandas as pd
from pathlib import Path

zip_path = Path('test.csv (1).zip')
if not zip_path.exists():
    raise FileNotFoundError(zip_path)

with zipfile.ZipFile(zip_path, 'r') as z:
    z.extract('test.csv', '.')

input_path = Path('test.csv')
print('Input file exists:', input_path.exists())

df = pd.read_csv(input_path)
print('Data shape:', df.shape)
print('Columns:', list(df.columns))
print('First rows:')
print(df.head(3).to_string(index=False))

from activity_agent import ActivityAgent
agent = ActivityAgent(log_path='logs/Activity_Log.csv')
agent.analyze_batch(df)
print('Agent run complete.')
