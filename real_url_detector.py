import re
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

# ---------------- TRAINING DATA ----------------
data = {
    "url_length": [10, 55, 65, 12, 75, 18, 90, 22, 45, 88, 15, 95, 20, 100, 25, 110],
    "has_https": [1, 0, 0, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 0],
    "has_login_word": [0, 1, 1, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 1, 0, 1],
    "has_special_char": [0, 1, 1, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 1, 0, 1],
    "uses_ip_address": [0, 1, 1, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 1, 0, 1],
    "is_phishing": [0, 1, 1, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 1, 0, 1]
}

df = pd.DataFrame(data)

X = df.drop("is_phishing", axis=1)
y = df["is_phishing"]

model = RandomForestClassifier()
model.fit(X, y)

# ---------------- FEATURE EXTRACTION ----------------

def extract_features(url):
    url_length = len(url)
    
    has_https = 1 if url.startswith("https") else 0
    
    has_login_word = 1 if re.search("login|verify|secure", url) else 0
    
    has_special_char = 1 if re.search(r"[@\-_]", url) else 0
    
    uses_ip_address = 1 if re.search(r"\d+\.\d+\.\d+\.\d+", url) else 0
    
    return pd.DataFrame([[url_length, has_https, has_login_word, has_special_char, uses_ip_address]], columns=X.columns)

# ---------------- USER INPUT ----------------

url = input("Enter URL: ")

features = extract_features(url)

prediction = model.predict(features)

print("⚠️ Phishing Site" if prediction[0] == 1 else "✅ Legitimate Site")