# Add to this file for the sample app labfrom flask import Flask, render_template, request, redirect, url_for, session, flash
from flask import Flask, render_template, request, redirect, url_for, session, flash
app = Flask(__name__)
app.secret_key = "replace_this_with_a_random_secret"  # change this for production

# ----- Simple demo user store (for demo only) -----
USERS = {
    "demo@example.com": {"password": "demo123", "name": "Demo User"}
}

# ----- Routes -----
@app.route("/")
def home():
    client_ip = request.remote_addr
    is_auth = session.get("user") is not None
    return render_template("index.html", client_ip=client_ip, is_auth=is_auth, user=session.get("user"))

@app.route("/about")
def about():
    return render_template("about.html", is_auth=session.get("user") is not None, user=session.get("user"))

@app.route("/products")
def products():
    return render_template("products.html", is_auth=session.get("user") is not None, user=session.get("user"))

@app.route("/contact")
def contact():
    return render_template("contact.html", is_auth=session.get("user") is not None, user=session.get("user"))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").lower()
        password = request.form.get("password", "")
        user = USERS.get(email)
        if user and user["password"] == password:
            session["user"] = {"email": email, "name": user.get("name", email)}
            return redirect(url_for("home"))
        else:
            flash("Invalid credentials", "error")
            return redirect(url_for("login"))
    return render_template("login.html")

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        email = request.form.get("email", "").lower()
        password = request.form.get("password", "")
        name = request.form.get("name", "")
        if not email or not password:
            flash("Email and password required", "error")
            return redirect(url_for("signup"))
        if email in USERS:
            flash("User already exists. Try logging in.", "error")
            return redirect(url_for("login"))
        USERS[email] = {"password": password, "name": name or email}
        session["user"] = {"email": email, "name": name or email}
        return redirect(url_for("home"))
    return render_template("signup.html")

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("home"))

@app.route("/dashboard")
def dashboard():
    if not session.get("user"):
        return redirect(url_for("login"))
    return render_template("dashboard.html", user=session.get("user"))

# Run
if __name__ == "__main__":
    # host 0.0.0.0 and port 8080 match the sample lab instructions
    app.run(host="0.0.0.0", port=8080)

