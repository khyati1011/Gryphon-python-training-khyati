import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data={
    "Column1": [10, 40, 70],
    "Column2": [20, 50, 80],
    "Column3": [30, 60, 90]
}

sns.heatmap(data, annot=True)

plt.title("Student marks heatmap")
plt.show()
