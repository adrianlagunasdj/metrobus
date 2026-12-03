import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output

metro = pd.read_csv("metrobus_limpio.csv")
lineas = sorted(metro["linea"].unique())

app = Dash(__name__)
server = app.
server
                      # lo necesita Render

app.layout = html.Div([
    dcc.
Dropdown
(options=["Todas"] + lineas, value="Todas", id="menu_linea"),
    dcc.Graph(id="grafica_anio"),
])

@app.callback(Output("grafica_anio", "figure"), 
Input
("menu_linea", "value"))
def actualizar(linea):
    datos = metro if linea == "Todas" else metro[metro["linea"] == linea]
    por_anio = datos.groupby("anio")["afluencia"].sum().reset_index()
    return px.
bar
(por_anio, x="anio", y="afluencia", title=linea)

if __name__ == "__main__":
    app.run(debug=True)