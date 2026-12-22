import csv
import numpy as np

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
    if total == 0:
        return 0
    return survived / total * 100

print("=== По полу ===")
for sex in ["female", "male"]:
    p = survival_rate(lambda r, s=sex: r["Sex"] == s)
    print(sex, "выжило %:", round(p, 1))

print("\n=== По классу ===")
for pclass in ["1", "2", "3"]:
    p = survival_rate(lambda r, c=pclass: r["Pclass"] == c)
    print("Класс", pclass, "выжило %:", round(p, 1))

print("\n=== По полу и классу ===")
for sex in ["female", "male"]:
    for pclass in ["1", "2", "3"]:
        p = survival_rate(lambda r, s=sex, c=pclass: r["Sex"] == s and r["Pclass"] == c)
        print(sex, "класс", pclass, "выжило %:", round(p, 1))

print("\n=== NumPy ===")
ages = []
for r in rows:
    if r["Age"] != "":
        ages.append(float(r["Age"]))
ages_np = np.array(ages)
print("Максимальный возраст:", np.max(ages_np))
print("Средний возраст:", round(np.mean(ages_np), 1))

survived = np.array([int(r["Survived"]) for r in rows])
print("Всего выживших:", int(np.sum(survived)))