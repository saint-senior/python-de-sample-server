from flask import Flask, render_template

app = Flask(__name__)

@app.route('/healthcheck')
def healthcheck():
    return {
        'Status': 200,
        'State': 'Server is responding on Port 5000'
    }


@app.route("/")
def home():
    return render_template("home.html")


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8000, debug=True)