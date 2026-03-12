from flask import Flask

#Initialize the flask App
app = Flask(__name__)

from routes import *

if __name__ == "__main__":
    app.run(debug=True)