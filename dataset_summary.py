import pandas as pd

data = pd.read_csv("lifestyle.csv")

print("Dataset Information:")
print(data.info())

print("\nStatistical Summary:")
print(data.describe())