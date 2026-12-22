import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

rows = []
with open("data/source.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        rows.append(row)

def survival_rate(filter_func):
    total = 0
    survived = 0
    for r in rows:
        if filter_func(r):
            total += 1
            if r["Survived"] == "1":
                survived += 1
    return survived / total * 100 if total else 0

female = survival_rate(lambda r: r["Sex"] == "female")
male = survival_rate(lambda r: r["Sex"] == "male")

plt.bar(["Женщины", "Мужчины"], [female, male], color=["pink", "blue"])
plt.title("Выживаемость по полу")
plt.ylabel("Процент выживших")
plt.savefig("charts/chart_sex.png")
plt.close()

p1 = survival_rate(lambda r: r["Pclass"] == "1")
p2 = survival_rate(lambda r: r["Pclass"] == "2")
p3 = survival_rate(lambda r: r["Pclass"] == "3")

plt.bar(["1 класс", "2 класс", "3 класс"], [p1, p2, p3], color=["gold", "silver", "brown"])
plt.title("Выживаемость по классу")
plt.ylabel("Процент выживших")
plt.savefig("charts/chart_class.png")
plt.close()

names = []
values = []
for sex in ["female", "male"]:
    for pclass in ["1", "2", "3"]:
        names.append(sex + " " + pclass)
        values.append(survival_rate(lambda r, s=sex, c=pclass: r["Sex"] == s and r["Pclass"] == c))

plt.bar(names, values)
plt.title("Пол и класс")
plt.xticks(rotation=45)
plt.savefig("charts/chart_sex_class.png")
plt.close()

ages = []
for r in rows:
    if r["Age"] != "":
        ages.append(float(r["Age"]))

plt.hist(ages, bins=20, color="green")
plt.title("Возраст пассажиров")
plt.xlabel("Возраст")
plt.savefig("charts/histogram.png")
plt.close()

print("Графики готовы")