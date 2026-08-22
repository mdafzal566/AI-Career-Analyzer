import pandas as pd
from src.models.career_model import CareerModel

DATA_FILE = "data/raw/career_data.csv"

features = [
    "python",
    "java",
    "sql",
    "statistics",
    "machine_learning",
    "communication"
]

data = pd.read_csv(DATA_FILE)

model = CareerModel()

model.train(data, features, "career")

print("\n=== AI CAREER ANALYZER ===")
print("Enter your skill ratings from 1 to 10.\n")

user_data = {}

for feature in features:
    while True:
        try:
            value = int(input(f"{feature.replace('_', ' ').title()}: "))

            if 1 <= value <= 10:
                user_data[feature] = value
                break

            print("Please enter a number from 1 to 10.")

        except ValueError:
            print("Please enter a valid number.")

user_df = pd.DataFrame([user_data])

prediction = model.predict(user_df, features)[0]

print("\n==============================")
print(f"Recommended Career: {prediction}")
print("==============================")
