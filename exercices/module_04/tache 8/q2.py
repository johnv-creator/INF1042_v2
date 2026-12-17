import pandas as pd

df = pd.read_csv("basket.csv")
print(df["Position"].value_counts())