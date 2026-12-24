from flask import Flask, request, jsonify, render_template
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

app = Flask(__name__)
DATABASE = Path(__file__).with_name("notes.db")


def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                text TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/notes", methods=["POST"])
def save_note():
    data = request.get_json(silent=True) or {}
    note_text = data.get("text", "")

    if not isinstance(note_text, str) or not note_text.strip():
        return jsonify({"error": "Note cannot be empty"}), 400

    note_text = note_text.strip()
    created_at = datetime.now(timezone.utc).isoformat()

    with get_db() as conn:
        cursor = conn.execute(
            "INSERT INTO notes (text, created_at) VALUES (?, ?)",
            (note_text, created_at)
        )
        note_id = cursor.lastrowid

    return jsonify({
        "id": note_id,
        "text": note_text,
        "created_at": created_at
    }), 201


@app.route("/notes", methods=["GET"])
def get_notes():
    with get_db() as conn:
        notes = conn.execute(
            "SELECT id, text, created_at FROM notes ORDER BY id DESC"
        ).fetchall()

    return jsonify([dict(note) for note in notes])


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
