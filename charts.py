import os

import matplotlib.pyplot as plt
import pandas as pd

os.makedirs("charts", exist_ok=True)

df = pd.read_csv("titanic_clean.csv")

rate_by_sex = df.groupby("sex")["survived"].mean()

rate_by_sex.plot(kind="bar", color=["#e07a5f", "#3d405b"])
plt.title("Survival rate by sex")
plt.ylabel("Survival rate")
plt.xlabel("")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("charts/survival_by_sex.png")
plt.close()