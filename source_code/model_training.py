import pandas as pd
import os
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

dataset_path = os.path.join(
    os.path.dirname(__file__),
    "..",
    "dataset",
    "titanic_cleaned.csv"
)

df = pd.read_csv(dataset_path)

# Convert Sex column into numbers
df["Sex"] = df["Sex"].map({"male": 0, "female": 1})

# Select features
X = df[["Pclass", "Sex", "Age", "Fare"]]

# Target column
y = df["Survived"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

# Predictions
predictions = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, predictions)

print("Model Accuracy:", round(accuracy * 100, 2), "%")