import dash
from dash import dcc, html, Input, Output
import pandas as pd
import plotly.express as px

# Load processed data
df = pd.read_csv("data/output.csv")
df["date"] = pd.to_datetime(df["date"])

# Initialize app
app = dash.Dash(__name__)

# Layout
app.layout = html.Div([

    html.H1("Pink Morsel Sales Dashboard",
            style={"textAlign": "center", "color": "#ff69b4"}),

    # Region filter
    html.Div([
        html.Label("Select Region:", style={"fontWeight": "bold"}),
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
            inline=True,
            style={"margin": "10px"}
        )
    ], style={"textAlign": "center"}),

    # Line chart
    dcc.Graph(id="sales-chart")

], style={"fontFamily": "Arial", "maxWidth": "1200px", "margin": "auto"})


# Callback
@app.callback(
    Output("sales-chart", "figure"),
    Input("region-filter", "value")
)
def update_chart(selected_region):
    # Filter by region
    if selected_region == "all":
        filtered_df = df.groupby("date")["sales"].sum().reset_index()
    else:
        filtered_df = df[df["region"] == selected_region]
        filtered_df = filtered_df.groupby("date")["sales"].sum().reset_index()

    # Create line chart
    fig = px.line(
        filtered_df,
        x="date",
        y="sales",
        title=f"Pink Morsel Sales Over Time ({selected_region.title()})",
        labels={"sales": "Total Sales ($)", "date": "Date"},
        color_discrete_sequence=["#ff69b4"]
    )

    # Add price increase line
    fig.add_vline(
        x="2021-01-15",
        line_dash="dash",
        line_color="red",
        annotation_text="Price Increase",
        annotation_position="top left"
    )

    fig.update_layout(
        plot_bgcolor="white",
        paper_bgcolor="white",
        hovermode="x unified"
    )

    return fig


if __name__ == "__main__":
    app.run(debug=True)