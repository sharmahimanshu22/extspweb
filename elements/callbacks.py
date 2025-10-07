from dash import Input, Output, State, callback
import base64
from datetime import datetime
import os
import subprocess

upload_store_dir = "/hpc/users/sharmh15/www/extspwebserver/uploadedinputs"
extspscriptfile = "/hpc/users/sharmh15/www/extspwebserver/run.sh"
outdir = "/hpc/users/sharmh15/www/extspwebserver/processedresults"

def get_name(filename):
    now = datetime.now()    
    timestamp_str = now.strftime("%Y-%m-%d_%H-%M-%S")

    new_filename = f"{timestamp_str}_{filename}"
    return new_filename

def store_file(content, filename):
    #os.makedirs(upload_store_dir, exist_ok=True)    
    newname = get_name(filename)
    current_directory = os.getcwd()

    # Print the current working directory
    print(current_directory)
    storedfilepath = os.path.join(upload_store_dir,newname)
    with open(storedfilepath, "wb") as file:
        file.write(content)
    return storedfilepath 

def create_bsub_file(inputfilename, outdirname=outdir):
    c = None
    with open(extspscriptfile, 'r') as f:
        c = f.read().strip()
        c = c + " --input_fasta_file " + inputfilename
        c = c + " --outdir " + outdirname
        f.close()
    with open("/hpc/users/sharmh15/www/extspwebserver/run_file.sh", 'w') as f:
        f.write(c)
        f.close()
        print(c)

def process_text_input(textinput):
    return


def parse_file_content(content):
    content_type, content_string = content.split(',')
    decoded = base64.b64decode(content_string)
    return decoded

def process_file_input(content, filename, datemodified):
    decodedcontent = parse_file_content(content)
    storedfilepath = store_file(decodedcontent, filename)
    create_bsub_file(storedfilepath)
    try:
        result = subprocess.run(["bsub", "<", "run_file.sh"], 
                                capture_output=True, 
                                text=True, 
                                check=True)
        print("LSF Script submitted successfully:")
        print(result.stdout)
    except subprocess.CalledProcessError as e:
        print(f"Error submitting LSF script: {e}")
        print(f"Stderr: {e.stderr}")

    

def register_callbacks(app):
    
    @app.callback(
        Output('outputtextcontainer', 'children'),
        Input('submit-button', 'n_clicks'),
        State('seqinput', 'value'),
        State('uploaddata', 'contents'),
        State('uploaddata', 'filename'),
        State('uploaddata', 'last_modified')
    )
    def run_script(n_clicks, seqinput, content, filename, datemodified):
        if filename is not None:
            process_file_input(content, filename, datemodified)
        elif seqinput is not None:
            process_text_input()
        return f"The output text is: {n_clicks} , {filename}, {datemodified}"

    
    @app.callback(
        Output("navbar-collapse", "is_open"),
        [Input("navbar-toggler", "n_clicks")],
        [State("navbar-collapse", "is_open")],
    )
    def toggle_navbar_collapse(n, is_open):
        if n:
            return not is_open
        return is_open
