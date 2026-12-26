import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

df = pd.DataFrame({
    "age": [22, 35, 31, 45, 29, 52, 26, 40],
    "salary": [35000, 72000, 50000, 80000, 48000, 95000, 40000, 65000],
    "purchased": [0, 1, 0, 1, 0, 1, 0, 1],
})

X_train, X_test, y_train, y_test = train_test_split(
    df[["age", "salary"]], df["purchased"], test_size=0.25, random_state=42
)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)  # transform only — no leakage

print("Train scaled:\n", X_train_scaled)
print("Test scaled:\n", X_test_scaled)