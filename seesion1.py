import numpy as np
from dash import Dash, html, dcc
import pandas as pd
import dash_ag_grid as dag
from dash.dependencies import Input, Output

# Load data
df = pd.read_csv('/home/nawi/Documents/plotly dash/datasets/gapminder2007.csv')

app = Dash(__name__)

# Define columns
dfcolumns = [
    {'field': 'country', 'filter': 'agTextColumnFilter'},
    {'field': 'pop', 'headerName': 'Population', 'filter': 'agNumberColumnFilter'},
    {'field': 'continent', 'filter': 'agTextColumnFilter'},
    {'field': 'lifeExp', 'headerName': 'Life Expectancy', 'filter': 'agNumberColumnFilter'},
    {'field': 'gdpPercap', 'headerName': 'GDP per Capita', 'filter': 'agNumberColumnFilter'},
]

# AgGrid
grid = dag.AgGrid(
    id='getting-started',
    rowData=df.to_dict('records'),
    columnDefs=dfcolumns,
    dashGridOptions={"pagination": True, "sideBar": "filters"},
    columnSize='sizeToFit',
    className="ag-theme-alpine-dark",
    style={"height": "500px", "width": "100%"}
)

# Generate marks every 10k
gdp_min = int(df['gdpPercap'].min())
gdp_max = int(df['gdpPercap'].max())
marks = {i: f"{i:,}" for i in range(0, gdp_max+1, 10000)}

# Layout
app.layout = html.Div([
    html.H1(" Gapminder Data Explorer", style={"textAlign": "center"}),

    html.Div([
        html.Label(" Filter by Minimum GDP per Capita", 
                   style={"fontWeight": "bold", "fontSize": "18px", "display": "block", "marginBottom": "10px"}),

        dcc.Slider(
            id='gdpPercap-slider',
            min=gdp_min,
            max=gdp_max,
            step=10000,  # step every 10k
            value=gdp_min,
            marks=marks,
            tooltip={"placement": "bottom", "always_visible": True}
        )
    ], style={
        "margin": "30px 0",
        "padding": "20px",
        "backgroundColor": "#2c2c2c",
        "borderRadius": "12px",
        "color": "white"
    }),

    html.Div([
        html.Label(" Select Continent", style={"fontWeight": "bold", "fontSize": "18px"}),
        dcc.Dropdown(
            id="continent-dropdown",
            options=[{"label": c, "value": c} for c in df["continent"].unique()],
            value="Africa",
            style={"marginBottom": "20px"}
        ),
    ]),

    grid
], style={"maxWidth": "1000px", "margin": "0 auto", "padding": "20px"})


# Callback
@app.callback(
    Output("getting-started", "rowData"),
    Input("continent-dropdown", "value"),
    Input("gdpPercap-slider", "value")
)
def update_table(selected_continent, gdp_threshold):
    filtered = df[df["continent"] == selected_continent]
    filtered = filtered[filtered["gdpPercap"] >= gdp_threshold]

    return filtered.to_dict("records")


if __name__ == '__main__':
    app.run(debug=True)
