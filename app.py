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

    # Header
    html.Div([
        html.H1("🍬 Pink Morsel Sales Dashboard",
                style={
                    "textAlign": "center",
                    "color": "white",
                    "fontSize": "36px",
                    "margin": "0",
                    "padding": "20px",
                    "letterSpacing": "2px"
                })
    ], style={
        "background": "linear-gradient(135deg, #ff69b4, #ff1493)",
        "boxShadow": "0 4px 6px rgba(0,0,0,0.2)",
        "marginBottom": "30px"
    }),

    # Filter section
    html.Div([
        html.H3("Filter by Region",
                style={
                    "color": "#ff1493",
                    "textAlign": "center",
                    "marginBottom": "15px"
                }),
        dcc.RadioItems(
            id="region-filter",
            options=[
                {"label": " All", "value": "all"},
                {"label": " North", "value": "north"},
                {"label": " South", "value": "south"},
                {"label": " East", "value": "east"},
                {"label": " West", "value": "west"}
            ],
            value="all",
            inline=True,
            style={
                "textAlign": "center",
                "fontSize": "18px",
                "color": "#333"
            },
            inputStyle={"marginRight": "5px", "marginLeft": "15px"},
            labelStyle={"cursor": "pointer"}
        )
    ], style={
        "backgroundColor": "white",
        "borderRadius": "15px",
        "padding": "20px",
        "margin": "0 40px 30px 40px",
        "boxShadow": "0 2px 10px rgba(255,105,180,0.2)",
        "border": "1px solid #ffb6c1"
    }),

    # Chart section
    html.Div([
        dcc.Graph(id="sales-chart")
    ], style={
        "backgroundColor": "white",
        "borderRadius": "15px",
        "padding": "20px",
        "margin": "0 40px 30px 40px",
        "boxShadow": "0 2px 10px rgba(255,105,180,0.2)",
        "border": "1px solid #ffb6c1"
    }),

    # Footer
    html.Div([
        html.P("Soul Foods — Pink Morsel Sales Analysis",
               style={
                   "textAlign": "center",
                   "color": "white",
                   "margin": "0",
                   "padding": "15px",
                   "fontSize": "14px"
               })
    ], style={
        "background": "linear-gradient(135deg, #ff69b4, #ff1493)",
        "marginTop": "20px"
    })

], style={
    "backgroundColor": "#fff0f5",
    "minHeight": "100vh",
    "fontFamily": "Arial, sans-serif"
})


# Callback
@app.callback(
    Output("sales-chart", "figure"),
    Input("region-filter", "value")
)
def update_chart(selected_region):
    if selected_region == "all":
        filtered_df = df.groupby("date")["sales"].sum().reset_index()
    else:
        filtered_df = df[df["region"] == selected_region]
        filtered_df = filtered_df.groupby("date")["sales"].sum().reset_index()

    fig = px.line(
        filtered_df,
        x="date",
        y="sales",
        title=f"Pink Morsel Sales Over Time — {selected_region.title()}",
        labels={"sales": "Total Sales ($)", "date": "Date"},
        color_discrete_sequence=["#ff69b4"]
    )

    # Price increase line
    fig.add_vline(
        x="2021-01-15",
        line_dash="dash",
        line_color="red",
        annotation_text="💰 Price Increase Jan 15, 2021",
        annotation_position="top left"
    )

    fig.update_layout(
        plot_bgcolor="#fff0f5",
        paper_bgcolor="white",
        hovermode="x unified",
        font={"family": "Arial", "size": 14},
        title_font={"size": 20, "color": "#ff1493"},
        xaxis={"gridcolor": "#ffb6c1"},
        yaxis={"gridcolor": "#ffb6c1"}
    )

    return fig


if __name__ == "__main__":
    app.run(debug=True)