import pandas as pd 
df = pd.read_csv("titanic.csv")

print("duplicate Rows",df.duplicated().sum())
df=df.drop(columns=["deck"])

meadian_age= df["age"].median()
df["age"]=df["age"].fillna(meadian_age)  

for column in ["embarked","embark_town"]:
    most_common = df[column].mode()[0]
    df[column]= df[column].fillna(most_common)

print("\n Print missing value after cleaning:")
print(df.isna().sum())

df.to_csv("titanic_clean.csv",index=False)

print("\n Survival Rate By sex:-")
print(df.groupby("sex")["survived"].mean().round(2))


print("\n Survival Rate By Ticket Clas:-")

print(df.groupby("pclass")["survived"].mean().round(2))

