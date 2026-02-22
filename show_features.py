import pandas as pd
from scipy.io import arff

data = arff.loadarff("Training Dataset.arff")
df = pd.DataFrame(data[0])
df = df.map(lambda x: x.decode("utf-8") if isinstance(x, bytes) else x)

print("Total features:", len(df.columns) - 1)
print("\nAll features:")
for i, col in enumerate(df.columns):
    if col != "Result":
        print(f"{i+1}. {col}")
