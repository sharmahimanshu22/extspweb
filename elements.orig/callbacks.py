from dash import Input, Output, State, callback


def register_callbacks(app):
    print("registercallback called")
    
    @app.callback(
        Output('outputtextcontainer', 'children'),
        Input('submit-button', 'n_clicks'),
        State('variantinput', 'value'),
        State('seqinput', 'value'),
        State('pathogenicitypredictor', 'value'),
        State('betaslider','value'),
    )
    def run_script(n_clicks, variantinput, seqinput, predictor, beta):
        print("callback registered")
        
        return f"The output text is: {n_clicks}, {variantinput}, {seqinput}, {predictor}, {beta}"

    
    @app.callback(
        Output("navbar-collapse", "is_open"),
        [Input("navbar-toggler", "n_clicks")],
        [State("navbar-collapse", "is_open")],
    )
    def toggle_navbar_collapse(n, is_open):
        if n:
            return not is_open
        return is_open
