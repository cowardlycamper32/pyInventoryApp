# test barcode - 4088600276229

import flask
from barcode import detectandDecode
from APICalls import getName
from databaseManager import insertIntoInv, removeFromInv, getAllInv

app = flask.Flask(__name__)
@app.route('/')
def index():
    print(getAllInv())
    return "<p> This site is under construction </p>"


@app.route('/insert', methods=['POST'])
def insert():
    pass

@app.route('/remove', methods=['POST'])
def remove():
    pass

if __name__ == '__main__':
    app.run(debug=True)