# Dash-ready script for Soul Foods Pink Morsel Sales Performance
import pandas as pd
from dash import Dash, html, dcc, Input, Output
import plotly.express as px

# Data Loading
df = pd.read_csv('formatted_sales_data.csv')
df['date'] = pd.to_datetime(df['date'])

app = Dash(__name__)

app.layout = html.Div(children=[
    html.H1("Soul Foods: Pink Morsel Sales Performance"),
    dcc.Dropdown(
        id='region-dropdown',
        options=[{'label': i.capitalize(), 'value': i} for i in ['all', 'north', 'south', 'east', 'west']],
        value='all'
    ),
    dcc.Graph(id='sales-graph')
])

@app.callback(
    Output('sales-graph', 'figure'),
    Input('region-dropdown', 'value')
)
def update_graph(region_name):
    filtered_df = df if region_name == 'all' else df[df['region'] == region_name]
    fig = px.line(filtered_df, x='date', y='sales', title=f'Sales for {region_name.capitalize()}')
    fig.add_vline(x='2021-01-15', line_dash='dash', line_color='red')
    return fig

if __name__ == '__main__':
    app.run_server(debug=True)
