import pandas as pd
from scipy.io import arff
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import re

data = arff.loadarff("Training Dataset.arff")
df = pd.DataFrame(data[0])
df = df.map(lambda x: x.decode("utf-8") if isinstance(x, bytes) else x)
df["Result"] = df["Result"].apply(lambda x: 1 if x == -1 else 0)

X = df.drop("Result", axis=1)
y = df["Result"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier()
model.fit(X_train, y_train)

def extract_features(url):
    features_dict = {}
    features_dict['having_IP_Address'] = 1 if re.search(r'\d+\.\d+\.\d+\.\d+', url) else 0
    features_dict['URL_Length'] = 1 if len(url) > 54 else 0
    features_dict['Shortining_Service'] = 1 if re.search(r'bit\.ly|goo\.gl|tinyurl', url) else 0
    features_dict['having_At_Symbol'] = 1 if '@' in url else 0
    features_dict['double_slash_redirecting'] = 1 if url.count('//') > 1 else 0
    features_dict['Prefix_Suffix'] = 1 if '/' in url and '-' in url.split('/')[2] else 0
    features_dict['having_Sub_Domain'] = 1 if url.count('.') > 2 else 0
    features_dict['SSLfinal_State'] = 1 if url.startswith('https') else 0
    
    for col in X.columns:
        if col not in features_dict:
            features_dict[col] = 0
    
    return pd.DataFrame([features_dict], columns=X.columns)

# Test URLs
test_urls = [
    "https://google.com",
    "http://192.168.1.1/login",
    "http://secure-login-verify@phishing.com"
]

for url in test_urls:
    url_features = extract_features(url)
    prediction = model.predict(url_features)
    print(f"{url} -> {'⚠️ PHISHING' if prediction[0] == 1 else '✅ LEGITIMATE'}")
