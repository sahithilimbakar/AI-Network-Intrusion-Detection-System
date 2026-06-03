import joblib
import pandas as pd

model = joblib.load("nids_model.pkl")

sample = pd.DataFrame({
    "Packet_Length": [700],
    "Protocol": [1]
})

prediction = model.predict(sample)

if prediction[0] == 1:
    print("Attack Detected")
else:
    print("Normal Traffic")