import pandas as pd

df = pd.read_csv("dataset.csv")

print("First Five Records")
print(df.head())

print("\nLast Five Records")
print(df.tail())
