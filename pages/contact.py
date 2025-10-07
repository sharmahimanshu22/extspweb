import dash
from dash import html

dash.register_page(__name__, path ='/contact')

output_text = html.Div([
    html.Div(id='outputtcontact')
])

layout = html.Div([
    output_text
])
#layout = html.H1("Contact Info..")
