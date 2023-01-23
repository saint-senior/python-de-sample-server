from flask import Flask

server = Flask(__name__)

@server.route('/healthcheck')
def healthcheck():
    return {
        'Status': 200,
        'State': 'Server is responding on Port 5000'
    }

