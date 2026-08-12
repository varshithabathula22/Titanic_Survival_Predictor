import pandas as pd
import os

dataset_path = os.path.join(
    os.path.dirname(__file__),
    "..",
    "dataset",
    "titanic.csv"
)

df = pd.read_csv(dataset_path)

# Remove Cabin column
df.drop("Cabin", axis=1, inplace=True)

# Fill missing Age values
df["Age"] = df["Age"].fillna(df["Age"].mean())

# Fill missing Embarked values
df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])

print("Missing Values After Cleaning:")
print(df.isnull().sum())
# Save cleaned dataset
cleaned_path = os.path.join(
    os.path.dirname(__file__),
    "..",
    "dataset",
    "titanic_cleaned.csv"
)

df.to_csv(cleaned_path, index=False)

print("\nSaved:", cleaned_path)

print("\nCleaned dataset saved successfully!")