from flask import Flask, render_template, request, redirect, url_for, jsonify, session
import os

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-secret-key-change-in-production")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/services")
def services():
    return render_template("services.html")

@app.route("/gallery")
def gallery():
    return render_template("gallery.html")

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name    = request.form.get("name", "").strip()
        email   = request.form.get("email", "").strip()
        subject = request.form.get("subject", "").strip()
        message = request.form.get("message", "").strip()

        if not name or not email or not message:
            return jsonify({"status": "error", "message": "Please fill in all required fields."})

        print(f"[Contact] From: {name} <{email}> | Subject: {subject}\n{message}")
        return jsonify({"status": "success", "message": "Message sent! We'll be in touch soon."})

    return render_template("contact.html")



@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()

        if username and password:
            session["user"] = username
            return jsonify({"status": "success", "message": "Login successful! Redirecting…", "redirect": url_for("index")})
        return jsonify({"status": "error", "message": "Invalid username or password."})

    return render_template("login.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        fullname         = request.form.get("fullname", "").strip()
        email            = request.form.get("email", "").strip()
        username         = request.form.get("username", "").strip()
        password         = request.form.get("password", "").strip()
        confirm_password = request.form.get("confirm_password", "").strip()

        if not all([fullname, email, username, password, confirm_password]):
            return jsonify({"status": "error", "message": "All fields are required."})
        if password != confirm_password:
            return jsonify({"status": "error", "message": "Passwords do not match."})
        if len(password) < 6:
            return jsonify({"status": "error", "message": "Password must be at least 6 characters."})

        print(f"[Register] New user: {fullname} | {email} | @{username}")
        return jsonify({"status": "success", "message": "Account created! You can now log in.", "redirect": url_for("login")})

    return render_template("register.html")

if __name__ == "__main__":
    app.run(debug=True)
