import pandas as pd

# 1. Load the data
df = pd.read_csv(r"C:\Work Folder\Titanic_Survival_Analysis_Project\dataset\raw\Titanic-Dataset.csv")

#no of missing values
print("Missing values before cleaning:")
print(df.isnull().sum())

# 2. Fix missing values
df["Age"] = df["Age"].fillna(df["Age"].median())
df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])

# Cabin has too many missing values, so just note if a passenger had one
df["HasCabin"] = df["Cabin"].isnull().astype(int)
df = df.drop(columns=["Cabin"])

# 3. Add a new column: family size
df["FamilySize"] = df["SibSp"] + df["Parch"] + 1

# 4. Save the cleaned data
df.to_csv(r"dataset/processed/titanic_clean.csv", index=False)

print("no missing values left")
print(df.isnull().sum())