import pandas as pd

df = pd.read_csv("basket.csv")
print(df.groupby("Position")["salary"].agg(["mean", "max", "min"]))