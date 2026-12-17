
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    accuracy_score
)

# Load synthetic demonstration dataset
data_path = Path(__file__).resolve().parent / (
    "synthetic_medai_senegal.csv"
)

df = pd.read_csv(data_path)

# Initial data profiling
print("\nDATASET OVERVIEW\n")
print("Dimensions:", df.shape)
print("\nData types:")
print(df.dtypes)
print("\nMissing values:")
print(df.isna().sum())
print("\nClass distribution:")
print(df["risk_label"].value_counts())

# Audit the relationship between symptom score and target
rule_labels = (df["symptom_score"] >= 7).astype(int)

agreement = (rule_labels == df["risk_label"]).mean()

print("\nTARGET DEFINITION AUDIT")
print(f"Threshold-rule agreement: {agreement:.2%}")

# Define features and classification target
X = df.drop(columns=["risk_label"])
y = df["risk_label"]

# Reproducible stratified train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

# Compare a simple baseline with an ensemble model
models = {
    "Decision Stump": DecisionTreeClassifier(
        max_depth=1,
        random_state=42
    ),
    "Random Forest": RandomForestClassifier(
        n_estimators=200,
        random_state=42
    )
}

results = []

for name, model in models.items():
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)

    accuracy = accuracy_score(y_test, y_pred)

    print(f"\n{name.upper()}")
    print(classification_report(
        y_test,
        y_pred,
        labels=[0, 1],
        zero_division=0
    ))

    print("Confusion matrix:")
    print(confusion_matrix(y_test, y_pred, labels=[0, 1]))

    results.append({
        "model": name,
        "accuracy": accuracy
    })

# Export model comparison
results_df = pd.DataFrame(results)
results_df.to_csv("model_comparison.csv", index=False)

print("\nMODEL COMPARISON")
print(results_df.to_string(index=False))

# Random Forest feature importance
forest = models["Random Forest"]

importance = pd.Series(
    forest.feature_importances_,
    index=X.columns
).sort_values()

plt.figure(figsize=(9, 5))
importance.plot.barh(color="steelblue")

plt.title("Random Forest Feature Importance")
plt.xlabel("Mean Decrease in Impurity")
plt.tight_layout()
plt.savefig("feature_importance.png", dpi=150)
plt.close()

importance.rename("importance").to_csv(
    "feature_importance.csv"
)

print("\nResults exported successfully.")

print(
    "\nLIMITATION: Performance on synthetic labels "
    "does not establish clinical predictive validity."
)
