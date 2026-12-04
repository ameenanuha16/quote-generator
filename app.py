from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os
import random

app = Flask(__name__)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "quotes.db")

QUOTES = [
    ("Believe you can and you're halfway there.", "Theodore Roosevelt"),
    ("The only way to do great work is to love what you do.", "Steve Jobs"),
    ("It always seems impossible until it's done.", "Nelson Mandela"),
    ("Don't watch the clock; do what it does. Keep going.", "Sam Levenson"),
    ("Success is not final, failure is not fatal.", "Winston Churchill"),
    ("Hard work beats talent when talent doesn't work hard.", "Tim Notke"),
    ("Dream big and dare to fail.", "Norman Vaughan"),
    ("Stay hungry, stay foolish.", "Steve Jobs"),
    ("What we think, we become.", "Buddha"),
    ("The best way out is always through.", "Robert Frost"),
]

def create_database():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            quote TEXT NOT NULL,
            author TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

create_database()

@app.route("/", methods=["GET", "POST"])
def home():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    if request.method == "POST":
        quote, author = random.choice(QUOTES)
        cursor.execute("INSERT INTO history (quote, author) VALUES (?, ?)", (quote, author))
        conn.commit()
        conn.close()
        return redirect(url_for("home"))
    cursor.execute("SELECT * FROM history ORDER BY id DESC LIMIT 1")
    latest = cursor.fetchone()
    cursor.execute("SELECT * FROM history ORDER BY id DESC LIMIT 20")
    history = cursor.fetchall()
    conn.close()
    return render_template("index.html", latest=latest, history=history)

@app.route("/clear")
def clear():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("DELETE FROM history")
    conn.commit()
    conn.close()
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)