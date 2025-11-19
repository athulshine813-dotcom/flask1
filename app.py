from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# -----------------------------
# Connect to the database
# -----------------------------
def get_db():
    conn = sqlite3.connect("blog.db")
    conn.row_factory = sqlite3.Row
    return conn

# -----------------------------
# Home page - show all posts
# -----------------------------
@app.route("/")
def index():
    conn = get_db()
    posts = conn.execute("SELECT * FROM posts").fetchall()
    conn.close()
    return render_template("index.html", posts=posts)

# -----------------------------
# Add post
# -----------------------------
@app.route("/add", methods=["GET", "POST"])
def add_post():
    if request.method == "POST":
        title = request.form["title"]
        content = request.form["content"]

        conn = get_db()
        conn.execute(
            "INSERT INTO posts (title, content) VALUES (?, ?)",
            (title, content)
        )
        conn.commit()
        conn.close()

        return redirect("/")

    return render_template("add.html")

# -----------------------------
# Edit post
# -----------------------------
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_post(id):
    conn = get_db()

    if request.method == "POST":
        title = request.form["title"]
        content = request.form["content"]

        conn.execute(
            "UPDATE posts SET title=?, content=? WHERE id=?",
            (title, content, id)
        )
        conn.commit()
        conn.close()

        return redirect("/")

    post = conn.execute("SELECT * FROM posts WHERE id=?", (id,)).fetchone()
    conn.close()

    return render_template("edit.html", post=post)

# -----------------------------
# Delete post
# -----------------------------
@app.route("/delete/<int:id>")
def delete_post(id):
    conn = get_db()
    conn.execute("DELETE FROM posts WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect("/")

# -----------------------------
# Run the app + create table
# -----------------------------
if __name__ == "__main__":
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS posts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            content TEXT
        );
    """)
    conn.close()

    app.run(debug=True)
