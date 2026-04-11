import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("lifestyle.csv")

# Bar chart
data['label'].value_counts().plot(kind='bar')

plt.xlabel("Lifestyle")
plt.ylabel("Number of People")
plt.title("Healthy vs Unhealthy Count")

plt.show()