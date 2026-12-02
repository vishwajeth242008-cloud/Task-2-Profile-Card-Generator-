import sqlite3
from pathlib import Path
from flask import Flask, render_template, request

app = Flask(__name__)
DB = Path(__file__).with_name("profiles.db")

def initialize():
    with sqlite3.connect(DB) as db:
        db.execute("CREATE TABLE IF NOT EXISTS profiles (id INTEGER PRIMARY KEY, name TEXT, bio TEXT, image_url TEXT)")

@app.route("/", methods=["GET", "POST"])
def index():
    profile = None
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        bio = request.form.get("bio", "").strip()
        image_url = request.form.get("image_url", "").strip()
        if name and bio:
            with sqlite3.connect(DB) as db:
                db.execute("INSERT INTO profiles (name, bio, image_url) VALUES (?, ?, ?)", (name, bio, image_url))
            profile = {"name": name, "bio": bio, "image_url": image_url}
    return render_template("index.html", profile=profile)

if __name__ == "__main__":
    initialize()
    app.run(debug=True)
