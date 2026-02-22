import pandas as pd
from scipy.io import arff

data = arff.loadarff("Training Dataset.arff")
df = pd.DataFrame(data[0])
df = df.map(lambda x: x.decode("utf-8") if isinstance(x, bytes) else x)

print("Original Result values:")
print(df["Result"].unique())
print("\nValue counts:")
print(df["Result"].value_counts())
