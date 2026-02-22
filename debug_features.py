import pandas as pd
from scipy.io import arff
from sklearn.ensemble import RandomForestClassifier
import re

data = arff.loadarff("Training Dataset.arff")
df = pd.DataFrame(data[0])
df = df.map(lambda x: x.decode("utf-8") if isinstance(x, bytes) else x)
df["Result"] = df["Result"].apply(lambda x: 1 if x == -1 else 0)

X = df.drop("Result", axis=1)
y = df["Result"]

model = RandomForestClassifier()
model.fit(X, y)

print(f"Model trained on {len(X.columns)} features")
print("\nActual phishing sample from dataset:")
phishing_sample = df[df["Result"] == 1].iloc[0]
print(phishing_sample[X.columns].to_dict())

print("\n\nYour feature extraction only creates 8 features, rest are 0")
print("That's why everything shows as legitimate")
print("\nYou need to properly extract all these features:")
for i, col in enumerate(X.columns, 1):
    print(f"{i}. {col}")
