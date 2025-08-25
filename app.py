from flask import Flask, render_template, request, redirect, url_for, session, flash
from accounts_data import accounts

app = Flask(__name__)
app.secret_key = "bank123"  # required for session

# Homepage
@app.route("/")
def index():
    return render_template("index.html")

# Register
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username in accounts:
            flash("Username already exists!", "danger")
            return redirect(url_for("register"))

        accounts[username] = {"password": password, "balance": 0}
        flash("Account created successfully! Please login.", "success")
        return redirect(url_for("login"))

    return render_template("register.html")

# Login
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username in accounts and accounts[username]["password"] == password:
            session["user"] = username
            return redirect(url_for("dashboard"))
        else:
            flash("Invalid username or password!", "danger")
            return redirect(url_for("login"))

    return render_template("login.html")

# Dashboard
@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("login"))

    username = session["user"]
    balance = accounts[username]["balance"]
    return render_template("dashboard.html", username=username, balance=balance)

# Deposit
@app.route("/deposit", methods=["POST"])
def deposit():
    if "user" in session:
        amount = int(request.form["amount"])
        accounts[session["user"]]["balance"] += amount
        flash(f"Deposited ₹{amount} successfully!", "success")
    return redirect(url_for("dashboard"))

# Withdraw
@app.route("/withdraw", methods=["POST"])
def withdraw():
    if "user" in session:
        amount = int(request.form["amount"])
        if accounts[session["user"]]["balance"] >= amount:
            accounts[session["user"]]["balance"] -= amount
            flash(f"Withdrawn ₹{amount} successfully!", "success")
        else:
            flash("Insufficient Balance!", "danger")
    return redirect(url_for("dashboard"))

# Logout
@app.route("/logout")
def logout():
    session.pop("user", None)
    flash("Logged out successfully!", "info")
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True)
