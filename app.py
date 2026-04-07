import os
from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "secret123"

USERNAME = "admin"
PASSWORD = "1234"


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = request.form.get("username")
        pwd = request.form.get("password")

        if user == USERNAME and pwd == PASSWORD:
            session["user"] = user
            session["count"] = 0   # 🔥 initialize counter
            return redirect(url_for("home"))

    return render_template("login.html")


@app.route("/")
def home():
    if "user" not in session:
        return redirect(url_for("login"))
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():
    style = request.form.get("style")
    room = request.form.get("room")
    file = request.files.get("image")

    if file:
        filepath = os.path.join("static/uploads", file.filename)
        file.save(filepath)

        # 🔥 store path in session
        session["uploaded"] = file.filename

    return redirect(url_for("result", style=style, room=room))


@app.route("/result")
def result():
    if "user" not in session:
        return redirect(url_for("login"))

    style = request.args.get("style")

    # 🔥 demo images
    images = [
        "https://images.unsplash.com/photo-1616594039964-ae9021a400a0",
        "https://images.unsplash.com/photo-1586023492125-27b2c045efd7",
        "https://images.unsplash.com/photo-1505691938895-1758d7feb511"
    ]

    count = session.get("count", 0)
    image = images[count % 3]
    session["count"] = count + 1

    # 🔥 get uploaded image path
    uploaded_file = session.get("uploaded")

    if uploaded_file:
        uploaded = url_for('static', filename='uploads/' + uploaded_file)
    else:
        uploaded = ""

    result_data = {
        "colors": f"{style} color palette",
        "furniture": f"{style} furniture setup",
        "decor": f"{style} decorative elements"
    }

    return render_template(
        "result.html",
        image=image,
        uploaded=uploaded,
        result=result_data
    )


if __name__ == "__main__":
    app.run(debug=True)