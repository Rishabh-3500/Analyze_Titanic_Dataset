import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# 1. Load the cleaned data
df = pd.read_csv(r"C:\Work Folder\Titanic_Survival_Analysis_Project\dataset\processed\titanic_clean.csv")

# 2. Turn text into numbers (the model only understands numbers)
df["Sex"] = df["Sex"].map({"male": 0, "female": 1})

# 3. Choose the columns to predict with
features = ["Pclass", "Sex", "Age", "Fare", "FamilySize", "HasCabin"]
X = df[features]
y = df["Survived"]

# 4. Split: 80% to train, 20% to test
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 5. Train the model
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

# 6. Check how accurate it is on unseen data
predictions = model.predict(X_test)
print("Accuracy:", round(accuracy_score(y_test, predictions) * 100, 1), "%")

# 7. Which columns mattered most?
importance = pd.Series(model.feature_importances_, index=features)
importance = importance.sort_values()
print(importance)

importance.plot(kind="barh")
plt.title("What Mattered Most for Survival")
plt.savefig("reports/figures/feature_importance.png", bbox_inches="tight")
plt.close()