import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

# Load dataset
data = pd.read_csv("lifestyle.csv")

# Features and Label
X = data.drop("label", axis=1)
y = data["label"]

# Train Model
model = LogisticRegression()
model.fit(X, y)

# ---- User Input ----

sleep = float(input("Enter Sleep Hours: "))
exercise = float(input("Enter Exercise Days: "))
junk = float(input("Enter Junk Food Per Week: "))
water = float(input("Enter Water Intake: "))
screen = float(input("Enter Screen Time: "))
bmi = float(input("Enter BMI: "))

person = [[sleep, exercise, junk, water, screen, bmi]]

# Prediction
result = model.predict(person)

if result[0] == 1:
    print("Healthy Lifestyle")
    label = 1
else:
    print("Unhealthy Lifestyle")
    label = 0


# ---- Add to CSV ----

new_data = pd.DataFrame([[sleep, exercise, junk, water, screen, bmi, label]],
columns=[
"sleep_hours",
"exercise_days",
"junk_food_per_week",
"water_liters",
"screen_time_hours",
"bmi",
"label"
])

new_data.to_csv("lifestyle.csv", mode='a', header=False, index=False)

print("New data added to CSV successfully")