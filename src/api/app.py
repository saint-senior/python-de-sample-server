from flask import render_template
import connexion
import logging

logging.basicConfig(level=logging.DEBUG)

PORT = 8000

app = connexion.App(__name__, specification_dir="./")
app.add_api('swagger.yml')


@app.route('/healthcheck')
def healthcheck():
    return {
        'Status': 200,
        'State': f'Server is responding on Port {PORT}'
    }


@app.route("/")
def home():
    return render_template("home.html")


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=PORT, debug=True)
