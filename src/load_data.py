import csv

rows = []
with open("data/source.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        rows.append(row)

print("Первые 5 строк:")
for r in rows[:5]:
    print(r)

print("Строк и столбцов:", len(rows), len(rows[0]))

print("Пропуски:")
for col in rows[0].keys():
    missing = 0
    for r in rows:
        if r[col] == "" or r[col] is None:
            missing += 1
    print(col, missing)

f = open("results/answers.txt", "w", encoding="utf-8")
f.write("Первые 5 строк:\n")
for r in rows[:5]:
    f.write(str(r) + "\n")
f.write("\nРазмер: " + str(len(rows)) + " строк, " + str(len(rows[0])) + " столбцов\n\n")
f.write("Пропуски:\n")
for col in rows[0].keys():
    missing = 0
    for r in rows:
        if r[col] == "" or r[col] is None:
            missing += 1
    f.write(col + ": " + str(missing) + "\n")
f.close()

print("Готово! answers.txt сохранён")