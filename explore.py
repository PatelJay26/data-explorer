import pandas as pd

URL= "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/titanic.csv"

df=pd.read_csv(URL)
df.to_csv("titanic.csv",index=False)
print(df.head())
print("\nShape:",df.shape)
print("\nInfo:")
df.info()
print("\nStatistics:-")
print(df.describe())
print("\nMissing Values Per Column:-")
print(df.isna().sum())