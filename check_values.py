import pandas as pd
from scipy.io import arff

data = arff.loadarff("Training Dataset.arff")
df = pd.DataFrame(data[0])
df = df.map(lambda x: x.decode("utf-8") if isinstance(x, bytes) else x)

print("Sample legitimate site (Result = -1):")
legit = df[df["Result"] == "-1"].iloc[0]
print(legit.head(10))

print("\n\nSample phishing site (Result = 1):")
phish = df[df["Result"] == "1"].iloc[0]
print(phish.head(10))

print("\n\nUnique values in first few columns:")
for col in df.columns[:5]:
    print(f"{col}: {df[col].unique()}")
