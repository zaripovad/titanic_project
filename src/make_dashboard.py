import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd

df = pd.read_csv("data/titanic.csv")

female = df[df["Sex"] == "female"]["Survived"].mean() * 100
male = df[df["Sex"] == "male"]["Survived"].mean() * 100

p1 = df[df["Pclass"] == 1]["Survived"].mean() * 100
p2 = df[df["Pclass"] == 2]["Survived"].mean() * 100
p3 = df[df["Pclass"] == 3]["Survived"].mean() * 100

fig = make_subplots(
    rows=2, cols=2,
    subplot_titles=("По полу", "По классу", "Пол и класс", "Возраст")
)

fig.add_trace(go.Bar(x=["Женщины", "Мужчины"], y=[female, male]), row=1, col=1)
fig.add_trace(go.Bar(x=["1 класс", "2 класс", "3 класс"], y=[p1, p2, p3]), row=1, col=2)

names = []
values = []
for sex in ["female", "male"]:
    for pclass in [1, 2, 3]:
        group = df[(df["Sex"] == sex) & (df["Pclass"] == pclass)]
        names.append(sex + " " + str(pclass))
        values.append(group["Survived"].mean() * 100)

fig.add_trace(go.Bar(x=names, y=values), row=2, col=1)
fig.add_trace(go.Histogram(x=df["Age"].dropna()), row=2, col=2)

fig.update_layout(title="Титаник: выживаемость", height=800)
fig.write_html("charts/dashboard.html")

print("Дашборд готов: charts/dashboard.html")