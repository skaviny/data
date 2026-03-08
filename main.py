import pandas as pd
df=pd.read_csv("data.csv")

print(df.shape)

print(df.head())

print(df.tail())

print(df.info())

print(df.describe())

print(df.isnull().sum())

print(df.dropna(inplace=True))

print(df.drop_duplicates(inplace=True))

print(df.isnull().sum())

print(df.dtypes)

df["Internet Access"] = df["Internet Access"].astype("bool")
print(df.dtypes)

df.to_csv("cleaned_data.csv", index=False)
print(df)