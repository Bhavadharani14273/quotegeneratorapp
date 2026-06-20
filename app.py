from flask import Flask, jsonify
from flask_cors import CORS
import sqlite3
import requests

app = Flask(__name__)
CORS(app)

DB = "quotes.db"

def init_db():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS history(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        quote TEXT,
        author TEXT
    )
    """)

    conn.commit()
    conn.close()

init_db()

@app.route("/")
def home():
    return "Quote Generator Backend Running Successfully!"

@app.route("/quote")
def quote():

    response = requests.get("https://dummyjson.com/quotes/random")

    data = response.json()

    quote = data["quote"]
    author = data["author"]

    conn = sqlite3.connect(DB)
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO history(quote,author) VALUES(?,?)",
        (quote,author)
    )

    conn.commit()
    conn.close()

    return jsonify({
        "quote":quote,
        "author":author
    })


@app.route("/history")
def history():

    conn = sqlite3.connect(DB)
    cur = conn.cursor()

    cur.execute("SELECT quote,author FROM history ORDER BY id DESC")

    rows = cur.fetchall()

    conn.close()

    history=[]

    for row in rows:
        history.append({
            "quote":row[0],
            "author":row[1]
        })

    return jsonify(history)

if __name__=="__main__":
    app.run(debug=True)