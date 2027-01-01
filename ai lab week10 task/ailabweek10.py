## python ailabweek10.py to run this code
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import LabelEncoder
dataset = pd.read_csv("all_video_games(cleaned).csv")
print(dataset.shape)
print(dataset.columns)
dataset.info()
print(dataset.describe())
print(dataset.isnull().sum())
print(dataset.duplicated().sum())
graph = dataset["Genres"].value_counts().head(2)
graph.plot(kind="bar")
plt.show(block=True)
dataset = dataset.drop_duplicates().copy()
dataset = dataset.dropna(subset=["Genres"])
def fillNaMean(cols):
    for i in cols:
        dataset[i] = dataset[i].fillna(dataset[i].mean())
cols = ["Title","Release Date","Developer",
            "Publisher","Product Rating","Platforms Info"]
fillNaMean(cols)
def fillNaMode(cols):
    for i in cols:
        dataset[i] = dataset[i].fillna(dataset[i].mode()[0])
cols = ["Title", "Release Date", "Developer",
        "Publisher", "Product Rating", "Platforms Info"]
fillNaMode(cols)
dataset.info()
def convertStr(cols):
  for i in cols:
    encoder = LabelEncoder()
    dataset[i] = encoder.fit_transform(dataset[i].astype(str))
cols = [ "Title","Release Date","Developer",
        "Publisher","Genres","Product Rating","Platforms Info"]
convertStr(cols)
print(dataset.head())
print(dataset.isnull().sum())
dataset.info()
dataset.to_csv("video_games_processed.csv", index=False)
print(dataset.shape)