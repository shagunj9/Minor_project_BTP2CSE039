import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("lifestyle.csv")

# Count Healthy and Unhealthy
counts = data["label"].value_counts()

# Pie Chart
plt.pie(counts,
        labels=["Healthy", "Unhealthy"],
        autopct="%1.1f%%")

plt.title("Healthy vs Unhealthy Lifestyle Distribution")

plt.show()