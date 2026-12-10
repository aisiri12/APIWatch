
from flask import Flask, render_template, request, jsonify
import sqlite3
import requests
import time
from datetime import datetime
from apscheduler.schedulers.background import BackgroundScheduler

app = Flask(__name__)

def connect_db():
    return sqlite3.connect("apiwatch.db")

def create_table():
    con = connect_db()
    cur = con.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS apis (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        url TEXT,
        status TEXT,
        response_time REAL,
        last_checked TEXT
    )
    """)

    con.commit()
    con.close()

def check_api(api_id, url):
    start = time.time()

    try:
        response = requests.get(url, timeout=5)
        response_time = round((time.time() - start) * 1000, 2)
        status = "UP" if response.ok else "DOWN"
    except requests.RequestException:
        response_time = 0
        status = "DOWN"

    con = connect_db()
    cur = con.cursor()

    cur.execute("""
    UPDATE apis
    SET status=?, response_time=?, last_checked=?
    WHERE id=?
    """, (status, response_time,
          datetime.now().strftime("%Y-%m-%d %H:%M:%S"), api_id))

    con.commit()
    con.close()

    return status

def monitor_apis():
    con = connect_db()
    cur = con.cursor()
    cur.execute("SELECT id, url FROM apis")
    apis = cur.fetchall()
    con.close()

    for api_id, url in apis:
        check_api(api_id, url)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/add", methods=["POST"])
def add_api():
    data = request.json

    con = connect_db()
    cur = con.cursor()

    cur.execute(
        "INSERT INTO apis (name, url, status) VALUES (?, ?, ?)",
        (data["name"], data["url"], "CHECKING")
    )

    con.commit()
    api_id = cur.lastrowid
    con.close()

    check_api(api_id, data["url"])

    return jsonify({"message": "API added successfully"})

@app.route("/apis")
def get_apis():
    con = connect_db()
    con.row_factory = sqlite3.Row
    cur = con.cursor()

    cur.execute("SELECT * FROM apis")
    data = [dict(row) for row in cur.fetchall()]

    con.close()
    return jsonify(data)

@app.route("/check/<int:api_id>", methods=["POST"])
def manual_check(api_id):
    con = connect_db()
    cur = con.cursor()

    cur.execute("SELECT url FROM apis WHERE id=?", (api_id,))
    result = cur.fetchone()

    con.close()

    if not result:
        return jsonify({"error": "API not found"}), 404

    status = check_api(api_id, result[0])
    return jsonify({"status": status})

if __name__ == "__main__":
    create_table()

    scheduler = BackgroundScheduler()
    scheduler.add_job(monitor_apis, "interval", seconds=30)
    scheduler.start()

    app.run(host="0.0.0.0", port=5001, debug=False)
