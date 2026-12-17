"""Практическое задание 25.
Постройте в Plotly интерактивную диаграмму рассеяния для набора Iris
с цветом по виду и подсказками при наведении.
"""

from pathlib import Path
import plotly.express as px
from sklearn.datasets import load_iris

iris = load_iris(as_frame=True)
df = iris.frame.copy()
df["species"] = df["target"].map(dict(enumerate(iris.target_names)))

fig = px.scatter(
    df,
    x="petal length (cm)",
    y="petal width (cm)",
    color="species",
    hover_data=["sepal length (cm)", "sepal width (cm)"],
    title="Интерактивная диаграмма рассеяния Iris (Plotly)",
)

plots_dir = Path(__file__).resolve().parent / "plots"
plots_dir.mkdir(exist_ok=True)
out_path = plots_dir / "25_iris_plotly_interactive.html"
fig.write_html(str(out_path))

print(f"Интерактивный график Plotly сохранен в HTML: {out_path}")
