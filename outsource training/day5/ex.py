import pandas as pd

data={
    "players": ["ronaldo","messi","mbappe","haaland"],
    "goals":[5,6,7,4]

}
df=pd.DataFrame(data)
#print(df)
print("total goals", df["goals"].sum())
print("total goals", df["goals"].mean())
print("total goals", df["goals"].max())
print("total goals", df["goals"].min())
print("/n Top Scorer")
print(df[df["goals"]==df["goals"].max()])