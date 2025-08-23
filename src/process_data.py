import sqlite3
import pandas as pd


conn = sqlite3.connect("data/raw.db")
df = pd.read_sql("SELECT * FROM weather_data", conn)
conn.close()

df["dtr_c"] = round(df["afternoon"] - df["night"],2)
df["is_hot_day"] = df["afternoon"] >= 30
df["is_very_hot_day"] = df["afternoon"] >= 35
df["is_tropical_night"] = df["night"] >= 20

df.to_csv("data/processed.csv", index=False)