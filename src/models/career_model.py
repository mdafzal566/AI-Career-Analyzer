import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier


class CareerModel:
    def __init__(self):
        self.model = RandomForestClassifier(
            n_estimators=100,
            random_state=42
        )
        self.scaler = StandardScaler()
        self.is_trained = False

    def train(self, data, features, target):
        X = data[features]
        y = data[target]

        X_scaled = self.scaler.fit_transform(X)
        self.model.fit(X_scaled, y)
        self.is_trained = True

    def predict(self, data, features):
        if not self.is_trained:
            raise ValueError("Model has not been trained yet.")

        X = data[features]
        X_scaled = self.scaler.transform(X)

        return self.model.predict(X_scaled)
def recommend_top(self, data, features, top_n=3):
        if not self.is_trained:
            raise ValueError("Model has not been trained yet.")

        X = data[features]
        X_scaled = self.scaler.transform(X)

        probabilities = self.model.predict_proba(X_scaled)[0]
        classes = self.model.classes_

        results = sorted(
            zip(classes, probabilities),
            key=lambda x: x[1],
            reverse=True
        )

        return results[:top_n]
