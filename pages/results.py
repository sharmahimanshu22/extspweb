import dash
from dash import html

dash.register_page(__name__, path='/results')

output_text = html.Div([
    html.Div(id='outputtextresults')
])

layout = html.Div([
    output_text
])
