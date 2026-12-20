import pandas as pd
import numpy as np

df = pd.read_csv("data/titanic.csv")

print("=== Выживаемость по полу ===")
for sex in ["female", "male"]:
    group = df[df["Sex"] == sex]
    percent = group["Survived"].mean() * 100
    print(sex, "выжило %:", round(percent, 1))

print("\n=== Выживаемость по классу ===")
for pclass in [1, 2, 3]:
    group = df[df["Pclass"] == pclass]
    percent = group["Survived"].mean() * 100
    print("Класс", pclass, "выжило %:", round(percent, 1))

print("\n=== Выживаемость по полу и классу ===")
for sex in ["female", "male"]:
    for pclass in [1, 2, 3]:
        group = df[(df["Sex"] == sex) & (df["Pclass"] == pclass)]
        percent = group["Survived"].mean() * 100
        print(sex, "класс", pclass, "выжило %:", round(percent, 1))

print("\n=== Средний возраст по классу ===")
for pclass in [1, 2, 3]:
    group = df[df["Pclass"] == pclass]
    age = group["Age"].mean()
    print("Класс", pclass, "средний возраст:", round(age, 1))

print("\n=== NumPy ===")
ages = df["Age"].dropna().to_numpy()
print("Максимальный возраст:", np.max(ages))
print("Средний возраст:", round(np.mean(ages), 1))
print("Всего выживших:", np.sum(df["Survived"] == 1))