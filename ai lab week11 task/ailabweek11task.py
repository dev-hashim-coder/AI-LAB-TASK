#py -3.12 ailabweek11task.py to run this code in terminal
import pandas as pd
import numpy as np 
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report
from sklearn.metrics import f1_score
from sklearn.metrics import confusion_matrix
dataset = pd.read_csv(r"C:\Users\HP\OneDrive\Desktop\ai lab week11 task\all_video_games(cleaned).csv")
print(dataset.head())
print(dataset.dtypes)
dataset = dataset.dropna(subset=["Genres"])
X = dataset[["User Score", "User Ratings Count"]]
y = dataset["Genres"]
print(X.shape, y.shape)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, shuffle=True)
print( X_train.shape, y_train.shape)
print(X_test.shape, y_test.shape)
modeltraining = RandomForestClassifier(random_state=42)
modeltraining.fit(X_train,y_train)
modelprediction = modeltraining.predict(X_test)
print(y_test.head(2).values)
print(modelprediction[:2])
y_pred = modelprediction
print(round(accuracy_score(y_test, y_pred)*100,2))
print(classification_report(y_test, y_pred))
print(confusion_matrix(y_test, y_pred))
print(f1_score(y_test, y_pred, average="weighted"))
print(confusion_matrix(y_test,modelprediction))
joblib.dump(modeltraining, 'modeltraining.pkl')
loaded_model = joblib.load('modeltraining.pkl')