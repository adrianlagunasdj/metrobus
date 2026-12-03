import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output

metro = pd.read_csv("metrobus_limpio.csv")
lineas = sorted(metro["linea"].unique())        # lista de líneas para el menú

app = Dash(__name__)
server = app.server                             # Render busca esta variable

app.layout = html.Div([
    dcc.Dropdown(options=["Todas"] + lineas, value="Todas", id="menu_linea"),   # el menú
    dcc.Graph(id="grafica_anio"),                                               # la gráfica
])

@app.callback(Output("grafica_anio", "figure"), Input("menu_linea", "value"))   # menú -> gráfica
def actualizar(linea):
    datos = metro if linea == "Todas" else metro[metro["linea"] == linea]       # filtrar si eligió una línea
    por_anio = datos.groupby("anio")["afluencia"].sum().reset_index()           # sumar la afluencia de cada año
    return px.bar(por_anio, x="anio", y="afluencia", title=linea)              # barras por año

if __name__ == "__main__":
    app.run(debug=True)