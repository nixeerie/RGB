from flask import Flask, send_from_directory , render_template

app = Flask(__name__)

@app.route("/")
def homepage():
    return send_from_directory('pages', 'mainpage.html')

@app.route("/<page>")
def serve_page(page):
    print(page)
    return send_from_directory('pages', page)