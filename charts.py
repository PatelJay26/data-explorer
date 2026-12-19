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

rate_by_class = df.groupby("pclass")["survived"].mean()

rate_by_class.plot(kind="bar", color="#81b29a")
plt.title("Survival rate by ticket class")
plt.ylabel("Survival rate")
plt.xlabel("Ticket class")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("charts/survival_by_class.png")
plt.close()

plt.hist(df["age"], bins=20, color="#f2cc8f", edgecolor="black")
plt.title("Passenger age distribution")
plt.xlabel("Age")
plt.ylabel("Number of passengers")
plt.tight_layout()
plt.savefig("charts/age_histogram.png")
plt.close()
rate_by_both = df.groupby(["pclass", "sex"])["survived"].mean().unstack()

rate_by_both.plot(kind="bar", color=["#e07a5f", "#3d405b"])
plt.title("Survival rate by class and sex")
plt.ylabel("Survival rate")
plt.xlabel("Ticket class")
plt.xticks(rotation=0)
plt.legend(title="Sex")
plt.tight_layout()
plt.savefig("charts/survival_class_sex.png")
plt.close()