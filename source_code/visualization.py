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

# Survival count graph
df["Survived"].value_counts().plot(kind="bar")

plt.title("Survival Distribution")
plt.xlabel("Survived (0 = No, 1 = Yes)")
plt.ylabel("Number of Passengers")

plt.show()