 # py -3.12 app.py to run this code
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.base import clone
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score
import joblib
from sklearn.metrics import confusion_matrix, classification_report
dataset = pd.read_csv(r"C:\Users\HP\OneDrive\Desktop\ai lab week13 task\train.csv")
print(dataset.head())
print(dataset.tail())
print(dataset.shape)
print(dataset.columns)
print(dataset.dtypes)
print(dataset.isnull().sum())
print(dataset["Survived"].value_counts())
print(dataset["Survived"].value_counts(normalize=True) * 100)
print(dataset.duplicated().sum())
print(dataset.groupby("Sex")["Survived"].mean())
print(dataset.groupby("Pclass")["Survived"].mean())
dataset.groupby("Sex")["Survived"].mean().plot(kind="bar")
plt.figure()
plt.title("Survival by Gender")
plt.xlabel("Gender")
plt.ylabel("Survival Rate")
plt.show()
print(dataset.groupby("Pclass")["Survived"].mean())
pclass = dataset.groupby("Pclass")["Survived"].mean()
plt.figure()
plt.bar([1, 2, 3], pclass.values)
plt.title("Survival by Passenger Class")
plt.xlabel("Passenger Class")
plt.ylabel("Survival Rate")
plt.xticks([1, 2, 3])
plt.show()
X = dataset[["Pclass", "Sex", "Age", "SibSp", "Parch", "Fare", "Embarked"]]
y = dataset["Survived"]
print(X.head())
print(y.head())
print("Input Shape:", X.shape)
print("Target Shape:", y.shape)
numeric_features = ["Pclass", "Age", "SibSp", "Parch", "Fare"]
categorical_features = ["Sex", "Embarked"]
numeric_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])
categorical_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])
preprocessor = ColumnTransformer(transformers=[
    ("num", numeric_transformer, numeric_features),
    ("cat", categorical_transformer, categorical_features)
])
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)
print("Training Data:", X_train.shape)
print("Testing Data:", X_test.shape)
models = {
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "Decision Tree": DecisionTreeClassifier(random_state=42),
    "Random Forest": RandomForestClassifier(random_state=42),
    "SVM": SVC()
}
results = []
for name, model in models.items():
    pipeline = Pipeline(steps=[
        ("preprocessor", clone(preprocessor)),
        ("classifier", model)
    ])
    pipeline.fit(X_train, y_train)
    predictions = pipeline.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)
    results.append({
        "Model": name,
        "Accuracy": accuracy
    })
    print(name, "Accuracy:", accuracy)
print(pd.DataFrame(results))
best_pipeline = Pipeline(steps=[
    ("preprocessor", clone(preprocessor)),
    ("classifier", RandomForestClassifier(random_state=42))
])
best_pipeline.fit(X_train, y_train)
best_predictions = best_pipeline.predict(X_test)
print(confusion_matrix(y_test, best_predictions))
print(classification_report(y_test, best_predictions))
joblib.dump(best_pipeline, "best_titanic_pipeline.pkl")