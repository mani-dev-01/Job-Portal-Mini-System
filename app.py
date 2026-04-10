from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
 host="localhost",
 user="root",
 password="",
 database="job_portal"
)

cursor = db.cursor()

@app.route("/")
def index():
 cursor.execute("SELECT * FROM jobs")
 jobs = cursor.fetchall()
 return render_template("index.html", jobs=jobs)

@app.route("/add", methods=["GET", "POST"])
def add_job():
 if request.method == "POST":
 title = request.form["title"]
 company = request.form["company"]

 cursor.execute("INSERT INTO jobs (title, company) VALUES (%s, %s)", (title, company))
 db.commit()
 return redirect("/")

 return render_template("add_job.html")

app.run(debug=True)