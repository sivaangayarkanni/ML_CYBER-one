import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

# Sample dataset
data = {
    "url_length": [10, 50, 60, 12, 70, 15],
    "has_https": [1, 0, 0, 1, 0, 1],
    "has_login_word": [0, 1, 1, 0, 1, 0],
    "is_phishing": [0, 1, 1, 0, 1, 0]
}

df = pd.DataFrame(data)

X = df.drop("is_phishing", axis=1)
y = df["is_phishing"]

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Model
model = DecisionTreeClassifier()
model.fit(X_train, y_train)

# Test prediction
test_site = pd.DataFrame([[65, 0, 1]], columns=X.columns)
prediction = model.predict(test_site)

print("Phishing" if prediction[0] == 1 else "Legitimate")