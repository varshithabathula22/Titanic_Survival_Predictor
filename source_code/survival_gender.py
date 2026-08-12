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
survival_by_gender = pd.crosstab(df["Sex"], df["Survived"])
survival_by_gender.plot(kind="bar")
plt.title("Survival by Gender")
plt.xlabel("Gender")
plt.ylabel("Number of Passengers")
plt.show()