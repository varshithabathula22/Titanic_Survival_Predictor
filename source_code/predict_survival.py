import pandas as pd
import os
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

dataset_path = os.path.join(
    os.path.dirname(__file__),
    "..",
    "dataset",
    "titanic_cleaned.csv"
)

df = pd.read_csv(dataset_path)

df["Sex"] = df["Sex"].map({"male": 0, "female": 1})

X = df[["Pclass", "Sex", "Age", "Fare"]]
y = df["Survived"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

# Example passenger
passenger = [[1, 1, 25, 100]]

prediction = model.predict(passenger)

if prediction[0] == 1:
    print("Passenger is likely to SURVIVE")
else:
    print("Passenger is likely NOT to survive")