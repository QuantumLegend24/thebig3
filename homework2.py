import pandas as pd

data=pd.read_csv("/Users/Tanishq/Desktop/Datascience/lesson3/iris.csv")
print(data.head())

donut=data[["sepal_length","sepal_width","petal_length","petal_width","species"]]
print(donut.head())

bubbletea=data[data["sepal_length"]>5.0]
print(bubbletea[["sepal_length","sepal_width"]].head())
print(bubbletea.shape)
