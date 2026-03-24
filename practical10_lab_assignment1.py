import pandas as pd

df = pd.read_csv("books.csv")

print("Complete Report:")
print(df)

author = input("Enter author name: ")
print(df[df["author"] == author])

publisher = input("Enter publishing house: ")
print(df[df["publishing_house"] == publisher])

cheapest = df.loc[df["price"].idxmin()]
costliest = df.loc[df["price"].idxmax()]
print(cheapest["title"])
print(costliest["title"])

print(df.sort_values(by="publication_year"))