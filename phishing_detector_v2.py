import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

data = {
    "url_length": [10, 55, 65, 12, 75, 18, 90, 22],
    "has_https": [1, 0, 0, 1, 0, 1, 0, 1],
    "has_login_word": [0, 1, 1, 0, 1, 0, 1, 0],
    "has_special_char": [0, 1, 1, 0, 1, 0, 1, 0],
    "uses_ip_address": [0, 1, 1, 0, 1, 0, 1, 0],
    "is_phishing": [0, 1, 1, 0, 1, 0, 1, 0]
}
df=pd.DataFrame(data)

x=df.drop("is_phishing",axis=1)
y=df["is_phishing"]
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=42)

model=RandomForestClassifier()
model.fit(x_train,y_train)

test_site=pd.DataFrame([[80,0,1,1,1]], columns=x.columns)
prediction=model.predict(test_site)

print("Phishing site" if prediction[0] == 1 else "Legitimate")