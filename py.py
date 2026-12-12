import pandas as pd

df = pd.read_csv("data.csv")

def calculate_average(x):
    result = x.mean()
    return result

name = "Anurag"
age = 19

print(calculate_average(df["price"]))

""" ljciuiwcw """