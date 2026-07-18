from flask import Flask, render_template, request

app = Flask(__name__)

PLANS = {
    "Basic": 0,
    "Pro": 249,
    "Premium": 299
}

REGISTERED_AGENT = 249
EIN = 79


@app.route("/", methods=["GET", "POST"])
def home():
    total = None

    if request.method == "POST":
        plan = request.form["plan"]
        state_fee = float(request.form["state_fee"])

        total = PLANS[plan] + state_fee

        if "agent" in request.form:
            total += REGISTERED_AGENT

        if "ein" in request.form:
            total += EIN

    return render_template("index.html", total=total)


if __name__ == "__main__":
    app.run(debug=True)