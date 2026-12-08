
from flask import Flask, render_template, request
from urllib.parse import urlparse

app = Flask(__name__)


def is_valid_image_url(url):
    if not url:
        return True

    parsed = urlparse(url)

    return (
        parsed.scheme in ("http", "https")
        and bool(parsed.netloc)
    )


@app.route("/", methods=["GET", "POST"])
def home():
    profile = None
    error = None

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        bio = request.form.get("bio", "").strip()
        image_url = request.form.get("image_url", "").strip()

        if not name or not bio:
            error = "Please enter your name and bio."

        elif len(name) > 100:
            error = "Name must be 100 characters or less."

        elif len(bio) > 500:
            error = "Bio must be 500 characters or less."

        elif not is_valid_image_url(image_url):
            error = "Please enter a valid image URL."

        else:
            profile = {
                "name": name,
                "bio": bio,
                "image_url": image_url
            }

    return render_template(
        "index.html",
        profile=profile,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)
