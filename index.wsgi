import sys

# add your project directory to the sys.path
project_home = u'/hpc/users/sharmh15/www/extspwebserver'
if project_home not in sys.path:
    sys.path = [project_home] + sys.path
sys.path.append('/hpc/users/sharmh15/.local/lib/python3.9/site-packages/')
# need to pass the flask app as "application" for WSGI to work
# for a dash app, that is at app.server
# see https://plot.ly/dash/deployment
from extspapp import app
application = app.server


#app.config.update({
#    'requests_pathname_prefix': '/extspwebserver/index.wsgi/'
#})
