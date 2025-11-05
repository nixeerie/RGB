from flask import Flask, send_from_directory

app = Flask(__name__)

@app.route("/")
def homepage():
    return send_from_directory('pages', 'mainpage.html')