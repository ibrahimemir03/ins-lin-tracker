from datetime import datetime, timedelta
from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Veritabanını oluşturma
def init_db():
    conn = sqlite3.connect("insulin.db")
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS insulin_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            dose INTEGER NOT NULL,
            timestamp TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

init_db()

@app.route("/")
def index():
    conn = sqlite3.connect("insulin.db")
    c = conn.cursor()

    # Kayıtları çek
    c.execute("SELECT * FROM insulin_logs ORDER BY id DESC")
    records = c.fetchall()

    # Son 7 gün toplam doz
    cutoff = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d %H:%M:%S")
    c.execute(
        "SELECT COALESCE(SUM(dose), 0) FROM insulin_logs WHERE timestamp >= ?",
        (cutoff,)
    )
    last7_total = c.fetchone()[0]

    conn.close()
    return render_template("index.html", records=records, last7_total=last7_total)

@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        dose = request.form["dose"]
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        conn = sqlite3.connect("insulin.db")
        c = conn.cursor()
        c.execute(
            "INSERT INTO insulin_logs (dose, timestamp) VALUES (?, ?)",
            (dose, timestamp)
        )
        conn.commit()
        conn.close()
        return redirect("/")

    return render_template("add.html")

@app.route("/delete/<int:log_id>", methods=["POST"])
def delete(log_id):
    conn = sqlite3.connect("insulin.db")
    c = conn.cursor()
    c.execute("DELETE FROM insulin_logs WHERE id = ?", (log_id,))
    conn.commit()
    conn.close()
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)

