import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("lifestyle.csv")

# Sort by BMI for clean line graph
data = data.sort_values(by="bmi")

# Line Chart
plt.plot(data["bmi"], data["label"])

plt.xlabel("BMI")
plt.ylabel("Lifestyle (0=Unhealthy, 1=Healthy)")
plt.title("BMI vs Lifestyle Line Chart")

plt.show()