import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

movies = {
    "Movie": ["Avatar", "Inception", "Jawan", "3 Idiots", "Interstellar"],
    "Rating": [8.2, 8.8, 7.5, 8.4, 8.7],
    "Views_Million": [12, 15, 10, 18, 14]
}
df=pd.DataFrame(movies)
print(df)
print(np.array(df["Rating"]))

print("Total views",df["Views_Million"].sum())
print("Average rating",df["Rating"].mean())
print("Highest rating",df["Rating"].max())
print("Lowest rating",df["Rating"].min())

Lowest_rate= df[df["Rating"]==df["Rating"].min()]
print("Lowest rate",Lowest_rate)

Most_viewed= df["Views_Million"].max()
# movie_name=df["Movie"]
print("Movie name",Movie)
print("Most viewed",Most_viewed)