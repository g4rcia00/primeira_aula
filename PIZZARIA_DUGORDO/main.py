from flask import Flask, render_template # type: ignore

app = Flask (__name__)

from views import *

if __name__ == "__main__":
    app.run(debug=True)