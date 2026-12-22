import csv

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
p1 = survival_rate(lambda r: r["Pclass"] == "1")
p2 = survival_rate(lambda r: r["Pclass"] == "2")
p3 = survival_rate(lambda r: r["Pclass"] == "3")

f = open("report.md", "w", encoding="utf-8")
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

print("Отчёт готов: report.md")