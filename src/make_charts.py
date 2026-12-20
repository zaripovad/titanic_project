import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("data/titanic.csv")

female = df[df["Sex"] == "female"]["Survived"].mean() * 100
male = df[df["Sex"] == "male"]["Survived"].mean() * 100

plt.bar(["Женщины", "Мужчины"], [female, male], color=["pink", "blue"])
plt.title("Выживаемость по полу")
plt.ylabel("Процент выживших")
plt.savefig("charts/chart_sex.png")
plt.close()

p1 = df[df["Pclass"] == 1]["Survived"].mean() * 100
p2 = df[df["Pclass"] == 2]["Survived"].mean() * 100
p3 = df[df["Pclass"] == 3]["Survived"].mean() * 100

plt.bar(["1 класс", "2 класс", "3 класс"], [p1, p2, p3], color=["gold", "silver", "brown"])
plt.title("Выживаемость по классу")
plt.ylabel("Процент выживших")
plt.savefig("charts/chart_class.png")
plt.close()

names = []
values = []
for sex in ["female", "male"]:
    for pclass in [1, 2, 3]:
        group = df[(df["Sex"] == sex) & (df["Pclass"] == pclass)]
        names.append(sex + " " + str(pclass))
        values.append(group["Survived"].mean() * 100)

plt.bar(names, values)
plt.title("Пол и класс")
plt.xticks(rotation=45)
plt.savefig("charts/chart_sex_class.png")
plt.close()

ages = df["Age"].dropna()
plt.hist(ages, bins=20, color="green")
plt.title("Возраст пассажиров")
plt.xlabel("Возраст")
plt.savefig("charts/histogram.png")
plt.close()

print("Графики готовы")