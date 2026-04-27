import dash
from dash import dcc, html, Input, Output
import pandas as pd
import plotly.express as px

df = pd.concat([
    pd.read_csv("data/daily_sales_data_0.csv"),
    pd.read_csv("data/daily_sales_data_1.csv"),
    pd.read_csv("data/daily_sales_data_2.csv")
])

df["price"] = df["price"].str.replace("$", "").astype(float)
df["sales"] = df["price"] * df["quantity"]
df["date"] = pd.to_datetime(df["date"])
pink_df = df[df["product"] == "pink morsel"]

app = dash.Dash(__name__)

app.layout = html.Div([
    html.H1("Pink Morsel Sales Dashboard", style={"textAlign": "center", "color": "#ff69b4"}),
    html.Div([
        dcc.RadioItems(
            id="region-filter",
            options=[
                {"label": "All", "value": "all"},
                {"label": "North", "value": "north"},
                {"label": "South", "value": "south"},
                {"label": "East", "value": "east"},
                {"label": "West", "value": "west"}
            ],
            value="all",
            inline=True
        )
    ], style={"textAlign": "center"}),
    dcc.Graph(id="sales-chart")
])

@app.callback(
    Output("sales-chart", "figure"),
    Input("region-filter", "value")
)
def update_chart(selected_region):
    if selected_region == "all":
        filtered_df = pink_df.groupby("date")["sales"].sum().reset_index()
    else:
        filtered_df = pink_df[pink_df["region"] == selected_region].groupby("date")["sales"].sum().reset_index()
    return px.line(filtered_df, x="date", y="sales", title=f"Pink Morsel Sales - {selected_region.title()}")

if __name__ == "__main__":
    app.run(debug=True)