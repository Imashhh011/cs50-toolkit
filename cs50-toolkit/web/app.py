from flask import Flask, render_template, request
import sys
import os

# Allow imports from python folder
sys.path.append(os.path.abspath("python"))

from algorithms import linear_search, binary_search
from password_checker import check_strength

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/algorithms", methods=["GET", "POST"])
def algorithms():
    result = None

    if request.method == "POST":
        numbers = list(map(int, request.form["numbers"].split()))
        target = int(request.form["target"])

        linear = linear_search(numbers, target)
        binary = binary_search(sorted(numbers), target)

        result = {
            "linear": linear,
            "binary": binary
        }

    return render_template("algorithms.html", result=result)


@app.route("/password", methods=["GET", "POST"])
def password():
    strength = None

    if request.method == "POST":
        password = request.form["password"]
        strength = check_strength(password)

    return render_template("password.html", strength=strength)


if __name__ == "__main__":
    app.run(debug=True)
