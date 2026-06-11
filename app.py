from flask import Flask, render_template, request
import os

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/", methods=["GET", "POST"])
def home():

    profile = None

    if request.method == "POST":

        name = request.form["name"]
        bio = request.form["bio"]

        image = request.files["image"]

        filename = image.filename

        image.save(
            os.path.join(
                app.config["UPLOAD_FOLDER"],
                filename
            )
        )

        profile = {
            "name": name,
            "bio": bio,
            "image": filename
        }

    return render_template(
        "index.html",
        profile=profile
    )


if __name__ == "__main__":
    app.run(debug=True)