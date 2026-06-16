import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
data={
    "players": ["ronaldo","messi","mbappe","haaland"],
    "goals": [5,6,7,4]
}
df=pd.DataFrame(data)
sns.barplot(x="players", y="goals", data=df)
plt.show()

sns.lineplot(x="players", y="goals", data=df)
plt.show()

sns.histplot(df['goals'])
plt.show()

sns.boxplot(df['goals'])
plt.show()

