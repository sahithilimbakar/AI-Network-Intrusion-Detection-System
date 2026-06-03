import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import joblib

df = pd.read_csv("dataset/network.csv")

X = df[["Packet_Length", "Protocol"]]
y = df["Attack"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestClassifier()

model.fit(X_train, y_train)

accuracy = model.score(X_test, y_test)

print("Accuracy =", accuracy)

joblib.dump(model, "nids_model.pkl")

print("Model Saved Successfully")