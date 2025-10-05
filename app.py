from flask import Flask, render_template, request, redirect, url_for, session
from core import auth, events
from utils.config import SECRET_KEY
from calendar import monthrange, month_name
from datetime import datetime

app = Flask(__name__, template_folder="ui/templates", static_folder="ui/static")
app.secret_key = SECRET_KEY

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]
        if auth.login(email, password):
            session["user"] = email
            return redirect(url_for("calendar_view"))
        return "Invalid credentials"
    return render_template("login.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]
        auth.register(email, password)
        return redirect(url_for("login"))
    return render_template("register.html")

@app.route("/calendar")
def calendar_view():
    if "user" not in session:
        return redirect(url_for("login"))

    today = datetime.today()
    year = today.year
    month = today.month

    # Number of days in the current month
    days_in_month = monthrange(year, month)[1]

    # Get all events
    all_events = events.get_all()

    # Organize events by day
    events_by_day = {}
    for e in all_events:
        if e.date.month == month and e.date.year == year:
            events_by_day.setdefault(e.date.day, []).append(e)

    return render_template("calendar.html",
                           year=year,
                           month=month,
                           month_name=month_name[month],
                           days_in_month=days_in_month,
                           events_by_day=events_by_day)

@app.route("/add_event", methods=["POST"])
def add_event():
    title = request.form["title"]
    date = request.form["date"]
    time = request.form["time"]
    events.add(title, date, time)
    return redirect(url_for("calendar_view"))

if __name__ == "__main__":
    app.run(debug=True)
