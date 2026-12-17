import pandas as pd

df = pd.read_csv("basket.csv")
df["total_points"] = df["ppg"] * df["Games"]
df["cout_par_point"] = df["salary"] / df["total_points"]
print(df.nlargest(5, "cout_par_point")[["Player", "salary", "total_points", "cout_par_point"]])