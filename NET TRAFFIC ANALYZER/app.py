import dash
from dash import dcc, html
from dash.dependencies import Input, Output
import plotly.express as px
from traffic_capture import get_live_stats, start_capture

# Start packet capture in background
start_capture()

# Initialize Dash app
app = dash.Dash(__name__)

app.layout = html.Div([
    html.H1("Network Traffic Analyzer Dashboard"),
    dcc.Graph(id='protocol-chart'),
    dcc.Graph(id='top-talkers'),
    dcc.Interval(id='interval-component', interval=1000, n_intervals=0)
])

@app.callback(
    Output('protocol-chart', 'figure'),
    Output('top-talkers', 'figure'),
    Input('interval-component', 'n_intervals')
)
def update_dashboard(n):
    stats = get_live_stats()

    # Handle empty stats
    protocols = stats['protocols'] if stats['protocols'] else {'No data': 1}
    top_ips = stats['top_ips'] if stats['top_ips'] else {'No data': 1}

    fig_protocol = px.bar(
        x=list(protocols.keys()),
        y=list(protocols.values()),
        title='Protocol Distribution'
    )
    fig_talkers = px.pie(
        names=list(top_ips.keys()),
        values=list(top_ips.values()),
        title='Top Talkers'
    )

    return fig_protocol, fig_talkers

if __name__ == '__main__':
    # Dash 3.x uses app.run() instead of app.run_server()
    app.run(debug=True, host="127.0.0.1", port=8050)
