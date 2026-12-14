from flask import Flask
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

compteur = 0

@app.route("/")
def hello_world():
    return "<p>Hello, Ceci est un compteur!</p>"


@app.route("/cpt")
def get_compteur():
    global compteur
    return f'{compteur}'

@app.route("/incr")
def incr_compteur():
    global compteur
    compteur+=1
    return f'{compteur}'

@app.route("/decr")
def decr_compteur():
    global compteur
    compteur-=1
    return f'{compteur}'