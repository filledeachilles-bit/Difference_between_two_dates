from flask import Flask, render_template, request
from datetime import datetime

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        d1 = request.form["date1"]
        d2 = request.form["date2"]
        diff = abs((datetime.fromisoformat(d2) - datetime.fromisoformat(d1)).days)
        result = f"Difference: {diff} day(s)"
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)