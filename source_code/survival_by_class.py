import pandas as pd
import matplotlib.pyplot as plt
import os

dataset_path = os.path.join(
    os.path.dirname(__file__),
    "..",
    "dataset",
    "titanic_cleaned.csv"
)

df = pd.read_csv(dataset_path)

survival_by_class = pd.crosstab(df["Pclass"], df["Survived"])

survival_by_class.plot(kind="bar")

plt.title("Survival by Passenger Class")
plt.xlabel("Passenger Class")
plt.ylabel("Number of Passengers")
plt.show()