from dash import Dash, html, dcc, Input, Output
import plotly.express as px
import pandas as pd

# Load the processed data
df = pd.read_csv("formatted_sales_data.csv")
df["date"] = pd.to_datetime(df["date"])

# Create the Dash app
app = Dash(__name__)

# Define colors and styles
COLORS = {
    "background": "#f9f9f9",
    "text": "#2c3e50",
    "accent": "#e74c3c"
}

app.layout = html.Div(style={"backgroundColor": COLORS["background"], "padding": "20px", "fontFamily": "sans-serif"}, children=[
    html.H1(
        children="Soul Foods Sales Visualizer",
        style={"textAlign": "center", "color": COLORS["text"]}
    ),

    html.Div(children="Filter by Region:", style={"textAlign": "center", "fontWeight": "bold", "marginBottom": "10px"}),

    html.Div([
        dcc.RadioItems(
            id="region-filter",
            options=[
                {"label": "North", "value": "north"},
                {"label": "East", "value": "east"},
                {"label": "South", "value": "south"},
                {"label": "West", "value": "west"},
                {"label": "All", "value": "all"}
            ],
            value="all",
            inline=True,
            style={"textAlign": "center", "marginBottom": "20px"}
        )
    ]),

    dcc.Graph(id="sales-line-chart")
])

@app.callback(
    Output("sales-line-chart", "figure"),
    Input("region-filter", "value")
)
def update_graph(selected_region):
    filtered_df = df.copy()
    if selected_region != "all":
        filtered_df = filtered_df[filtered_df["region"] == selected_region]
    
    chart_data = filtered_df.groupby("date")["sales"].sum().reset_index()
    
    fig = px.line(
        chart_data,
        x="date",
        y="sales",
        title=f"Pink Morsel Sales - {selected_region.capitalize()} Region",
        template="plotly_white"
    )

    fig.add_shape(
        type="line",
        x0="2021-01-15", x1="2021-01-15",
        y0=0, y1=1, yref="paper",
        line=dict(color=COLORS["accent"], width=2, dash="dash")
    )
    
    fig.update_layout(
        transition_duration=500,
        plot_bgcolor=COLORS["background"],
        paper_bgcolor=COLORS["background"]
    )
    
    return fig

if __name__ == "__main__":
    app.run_server(debug=True)