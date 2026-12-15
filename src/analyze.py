import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load the cleaned data
df = pd.read_csv(r"C:\Work Folder\Titanic_Survival_Analysis_Project\dataset\processed\titanic_clean.csv")

# 2. Overall survival rate
print("Overall survival rate:", round(df["Survived"].mean() * 100, 1), "%")

# 3. Chart 1: Survival by gender
sns.barplot(x="Sex", y="Survived", data=df)
plt.title("Survival Rate by Gender")
plt.savefig(r"reports/figures/survival_by_sex.png")
plt.close()

# 4. Chart 2: Survival by ticket class
sns.barplot(x="Pclass", y="Survived", data=df)
plt.title("Survival Rate by Ticket Class")
plt.savefig(r"reports/figures/survival_by_class.png")
plt.close()

# 5. Chart 3: Survival by class AND gender
sns.barplot(x="Pclass", y="Survived", hue="Sex", data=df)
plt.title("Survival by Class and Gender")
plt.savefig("reports/figures/survival_class_sex.png")
plt.close()

# 6. Chart 4: Survival by family size
sns.barplot(x="FamilySize", y="Survived", data=df)
plt.title("Survival Rate by Family Size")
plt.savefig("reports/figures/survival_by_family.png")
plt.close()

print("analysis completed!!")