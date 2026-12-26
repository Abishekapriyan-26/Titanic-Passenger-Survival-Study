import pandas as pd
import matplotlib.pyplot as plt
d=pd.read_csv("titanic.csv")
print(d.Survived.mean())
print(d.groupby("Sex").Survived.mean())
print(d.groupby("Class").Survived.mean())
d.groupby("Sex").Survived.mean().plot.bar()
plt.tight_layout()
plt.savefig("survival.png")
