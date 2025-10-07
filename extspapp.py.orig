import dash
from dash import dcc
from dash import html
from elements.form import *
import dash_bootstrap_components as dbc
from elements.callbacks import register_callbacks
import os

# for deployment, pass app.server (which is the actual flask app) to WSGI etc
pages_folder=os.path.join(os.path.dirname(__name__), "pages")
app = dash.Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP],title='exTSP',use_pages=True,pages_folder=pages_folder, requests_pathname_prefix='/extspwebserver/',suppress_callback_exceptions=True)

output_text = html.Div([
    # ... other components                                                                                                                                                        
    html.Div(id='outputtextcontainer')
])

twoform = dbc.Container(
    [dbc.Row([
        dbc.Col([
            form
        ],width=4),
        dbc.Col([
            output_text,
            #dcc.Graph(figure=fig),                                  
        ],width=8)
    ])],
    fluid=False
)


navbar = get_navbar(app)
register_callbacks(app);
print(dash.page_registry['pages.contact']['relative_path'])
print(dash.page_registry['pages.results']['relative_path'])
print(app.pages_folder)
app.layout = html.Div([
    dcc.Location(id="main-url"),
    navbar,
    twoform,
    dash.page_container,
])





'''
PORT = 8000
ADDRESS = '127.0.0.1'
server = app.server

if __name__ == '__main__':
    app.run(
        port=PORT,
        host=ADDRESS,
        debug=True
    )

    
'''
