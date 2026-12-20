import pandas as pd

df = pd.read_csv("data/titanic.csv")

print("Первые 5 строк:")
print(df.head())

print("Строк и столбцов:", df.shape)

print("Пропуски:")
print(df.isna().sum())

f = open("charts/titanic_info.txt", "w", encoding="utf-8")
f.write("Первые 5 строк:\n")
f.write(str(df.head()) + "\n\n")
f.write("Размер: " + str(df.shape) + "\n\n")
f.write("Пропуски:\n")
f.write(str(df.isna().sum()) + "\n")
f.close()

print("Готово! titanic_info.txt сохранён")