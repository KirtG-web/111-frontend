from flask import Flask, render_template, request, redirect, url_for, session
import requests

app = Flask(__name__)
app.secret_key = "secret123"

BACKEND_URL = "http://127.0.0.1:5000"

@app.route("/")
def home():
    expenses = []

    if "user_id" in session:
        response = requests.get(f"{BACKEND_URL}/expenses/{session['user_id']}")
        if response.status_code == 200:
            expenses = response.json()

    return render_template("home.html", expenses=expenses)

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        return redirect(url_for("home"))
    return render_template("contact.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    error = None

    if request.method == "POST":
        data = {
            "username": request.form["username"],
            "password": request.form["password"]
        }

        response = requests.post(f"{BACKEND_URL}/login", json=data)

        if response.status_code == 200:
            user = response.json()
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            return redirect(url_for("home"))
        else:
            error = "Invalid username or password"

    return render_template("login.html", error=error)

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(port=5001, debug=True)
