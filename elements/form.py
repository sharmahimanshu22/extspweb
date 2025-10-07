import dash
from dash import html, dcc,  Input, Output, State
import dash_bootstrap_components as dbc

def get_navbar(app):
    navbar = dbc.Navbar(
        dbc.Container(
            [           
                dbc.Row(
                    [
                        dbc.Col(
                            [
                                dbc.NavItem(dbc.NavLink(html.Img(src=dash.get_asset_url("mutPred2_logo.png"), height="30px"), href="/extspwebserver/")),
                            ],
                            align="left",
                            className="g-0",
                        ),
                    ],
                ),
                dbc.NavbarToggler(id="navbar-toggler", n_clicks=0),
                dbc.Collapse(
                    dbc.Nav(
                        [
                            dbc.NavItem(dbc.NavLink("View Results", href=dash.page_registry['pages.results']['relative_path'],className="my-navlink"),style={"fontSize": "20px"}),
                            dbc.NavItem(dbc.NavLink("Contact", href=dash.page_registry['pages.contact']['relative_path'],className="my-navlink"),style={"fontSize": "20px"}),
                        ],
                        navbar=True,
                        #className="ms-auto",
                    
                ),
                    id="navbar-collapse",
                    is_open=True,
                ),
                
        ]),
        
    color="light",
        dark=False,
        className="mb2",
    )
    return navbar


variant_input = html.Div(
    [
        html.P("variant (VEP-style variant identifier separated by comma):"),
        dbc.Input(id="variantinput", placeholder="Type something...", type="text"),
        html.Br(),
        html.P(id="outputvariant"),
    ]
)

example_input=">P53_HUMAN R275H V143A\nMEEPQSDPSVEPPLSQETFSDLWKLLPENNVLSPLPSQAMDDLMLSPDDIEQWFTEDPGPDEAPRMPEAAPPVAPAPAAPTPAAPAPAPSWPLSSSVPSQKTYQGSYGFRLGFLHSGTAKSVTCTYSPALNKMFCQLAKTCPVQLWVDSTPPPGTRVRAMAIYKQSQHMTEVVRRCPHHERCSDSDGLAPPQHLIRVEGNLRVEYLDDRNTFRHSVVVPYEPPEVGSDCTTIHYNYMCNSSCMGGMNRRPILTIITLEDSSGNLLGRNSFEVRVCACPGRDRRTEEENLRKKGEPHHELPPGSTKRALPNNTSSSPQPKKKPLDGEYFTLQIRGRERFEMFRELNEALELKDAQAGKEPGGSRAHSSHLKSKKGQSTSRHKKLMFKTEGPDSD"

sequence_input = html.Div(
    [
        html.P("Enter the sequence:"),
        dcc.Textarea(
            id="seqinput",
            value=example_input,
            style={'width': '100%', 'height': 400},
        ),
        #dbc.Input(id="seqinput", placeholder=example_input, type="text", style={"height": "400px"}),
        html.Br(),
        html.P(id="outputsequence"),
    ]
)


pathogenicity_predictor = html.Div(
    [
        dbc.Label("Pathogenicity Predictor", html_for="dropdown"),
        dcc.Dropdown(
            id="pathogenicitypredictor",
            options=[
                {"label": "Mutpred2", "value": "Mutpred2"},
                {"label": "Revel", "value": "Revel"},
            ],
        ),
    ],
    className="mb-3",
)

beta_slider = html.Div(
    [
        dbc.Label("beta", html_for="slider"),
        dcc.Slider(id="betaslider", min=0, max=10, step=1, value=3),
    ],
    className="mb-3",
)

range_slider = html.Div(
    [
        dbc.Label("RangeSlider", html_for="range-slider"),
        dcc.RangeSlider(id="range-slider", min=0, max=10, value=[3, 7]),
    ],
    className="mb-3",
)


upload_input = html.Div([
    dbc.Label("Select File"),
    dcc.Upload(
        id='uploaddata',
        children=html.Div([
            'Drag and Drop or ',
            html.A('Select Files')
        ]),
        style={
            'width': '100%',
            'height': '60px',
            'lineHeight': '60px',
            'borderWidth': '1px',
            'borderStyle': 'dashed',
            'borderRadius': '5px',
            'textAlign': 'center',
            'margin': '10px'
        },
        # Allow multiple files to be uploaded
        multiple=False
    ),
    html.Div(id='output-data-upload'),
])

submit_button = html.Div([
    html.Button(
        'Submit',
        id='submit-button',
        n_clicks=0,
        style={
            'font-family': 'Arial, sans-serif',  # Specify font family
            'font-size': '16px',                # Specify font size
            'font-weight': 'bold',              # Optional: Make text bold
            'color': '#FFFFFF',                 # Optional: Set text color
            'background-color': '#007BFF',      # Optional: Set background color
            'padding': '10px 20px',             # Optional: Add padding
            'border-radius': '5px',             # Optional: Add rounded corners
            'border': 'none'                    # Optional: Remove border
        }
    )
    
])

form = dbc.Form([sequence_input, html.P("OR"), upload_input, submit_button], style={"backgroundColor": "#f0f0f0", "padding": "25px",},)
