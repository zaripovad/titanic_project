import pandas as pd

df = pd.read_csv("data/titanic.csv")

female = df[df["Sex"] == "female"]["Survived"].mean() * 100
male = df[df["Sex"] == "male"]["Survived"].mean() * 100

p1 = df[df["Pclass"] == 1]["Survived"].mean() * 100
p2 = df[df["Pclass"] == 2]["Survived"].mean() * 100
p3 = df[df["Pclass"] == 3]["Survived"].mean() * 100

f = open("charts/report.md", "w", encoding="utf-8")
f.write("# Отчёт по Титанику\n\n")
f.write("Вопрос: как пол и класс влияли на выживание?\n\n")
f.write("Женщины выжили: " + str(round(female, 1)) + "%\n")
f.write("Мужчины выжили: " + str(round(male, 1)) + "%\n\n")
f.write("1 класс выжил: " + str(round(p1, 1)) + "%\n")
f.write("2 класс выжил: " + str(round(p2, 1)) + "%\n")
f.write("3 класс выжил: " + str(round(p3, 1)) + "%\n\n")
f.write("Вывод: пол и класс сильно влияли на шанс выжить.\n")
f.write("Женщины спасались чаще, а 1 класс был в привилегии.\n")
f.close()

print("Отчёт готов: charts/report.md")