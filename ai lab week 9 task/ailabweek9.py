#py -3.12 ailabweek9.py to run this code in terminal
import pandas as pd
dataset = pd.read_csv("C:\\Users\\HP\\OneDrive\\Desktop\\ai lab week 9 task\\all_video_games(cleaned).csv")
print(dataset.head())
print(dataset.tail())
print(dataset.shape)
print(dataset.columns)
list=["title","developer","publisher"]
targetoutput=dataset["Genres"]
print(list)
print(targetoutput.head())
