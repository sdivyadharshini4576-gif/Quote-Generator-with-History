
from flask import Flask, render_template, jsonify
import requests
import sqlite3

app = Flask(__name__)

# Create database
def create_database():
    conn = sqlite3.connect("quotes.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS quotes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            quote TEXT UNIQUE,
            author TEXT
        )
    """)

    conn.commit()
    conn.close()


# Fetch random quote
@app.route("/")
def home():
    return render_template("index.html")


@app.route("/get_quote")
def get_quote():
    try:
        response = requests.get(
            "https://dummyjson.com/quotes/random",
            timeout=10
        )
        response.raise_for_status()

        data = response.json()

        quote = data["quote"]
        author = data["author"]

        conn = sqlite3.connect("quotes.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT OR IGNORE INTO quotes (quote, author) VALUES (?, ?)",
            (quote, author)
        )

        conn.commit()
        conn.close()

        return jsonify({
            "quote": quote,
            "author": author
        })

    except Exception:
        return jsonify({
            "error": "Unable to fetch quote. Please try again!"
        }), 500


# Quote history
@app.route("/history")
def history():
    conn = sqlite3.connect("quotes.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT quote, author FROM quotes
        ORDER BY id DESC LIMIT 10
    """)

    quotes = cursor.fetchall()
    conn.close()

    return jsonify(quotes)


if __name__ == "__main__":
    create_database()
    app.run(debug=True)
