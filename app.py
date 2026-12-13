import re
import secrets
import sqlite3
# import time

from flask import Flask
from flask import abort, flash, make_response, redirect, render_template, request, session # g
import markupsafe

import config
import reviews
import users

app = Flask(__name__)
app.secret_key = config.SECRET_KEY

@app.before_request
def create_csrf_token():
    if "csrf_token" not in session:
        session["csrf_token"] = secrets.token_hex(16)

# @app.before_request
# def before_request():
#     g.start_time = time.time()

# @app.after_request
# def after_request(response):
#     elapsed_time = round(time.time() - g.start_time, 2)
#     print("elapsed time:", elapsed_time, "s")
#     return response

def require_login():
    if "user_id" not in session:
        abort(403)

def check_csrf():
    if "csrf_token" not in request.form:
        abort(403)
    if request.form["csrf_token"] != session.get("csrf_token"):
        abort(403)

@app.template_filter()
def show_lines(content):
    content = str(markupsafe.escape(content))
    content = content.replace("\n", "<br />")
    return markupsafe.Markup(content)

@app.route("/")
def index():
    page = request.args.get("page", 1, type=int)
    page_size = 10
    review_count = reviews.review_count()
    page_count = max(1, (review_count + page_size - 1) // page_size)

    if page < 1 or page > page_count:
        abort(404)

    all_reviews = reviews.get_reviews(page, page_size)
    return render_template("index.html", reviews=all_reviews, page=page, page_count=page_count)

@app.route("/user/<int:user_id>")
def show_user(user_id):
    user = users.get_user(user_id)
    if not user:
        abort(404)

    page = request.args.get("page", 1, type=int)
    page_size = 10
    review_count = users.review_count(user_id)
    page_count = max(1, (review_count + page_size - 1) // page_size)

    if page < 1 or page > page_count:
        abort(404)

    review_list = users.get_reviews(user_id, page, page_size)
    return render_template("show_user.html", user=user, reviews=review_list,
                           page=page, page_count=page_count, review_count=review_count)

@app.route("/find_review")
def find_review():
    query = request.args.get("query", "").strip()
    page = request.args.get("page", 1, type=int)
    page_size = 10

    if query:
        review_count = reviews.find_review_count(query)
    else:
        review_count = 0

    page_count = max(1, (review_count + page_size - 1) // page_size)
    if page < 1 or page > page_count:
        abort(404)

    if query:
        results = reviews.find_reviews(query, page, page_size)
    else:
        results = []
    return render_template("find_review.html", query=query, results=results,
                           page=page, page_count=page_count)

@app.route("/review/<int:review_id>")
def show_review(review_id):
    review = reviews.get_review(review_id)
    if not review:
        abort(404)
    classes = reviews.get_classes(review_id)
    comments = reviews.get_comments(review_id)
    images = reviews.get_images(review_id)
    return render_template("show_review.html", review=review, classes=classes,
                           comments=comments, images=images)

@app.route("/image/<int:image_id>")
def show_image(image_id):
    image = reviews.get_image(image_id)
    if not image:
        abort(404)

    response = make_response(bytes(image))
    response.headers.set("Content-Type", "image/png")
    return response

@app.route("/new_review")
def new_review():
    require_login()
    classes = reviews.get_all_classes()
    return render_template("new_review.html", classes=classes)

@app.route("/create_review", methods=["POST"])
def create_review():
    require_login()
    check_csrf()

    title = request.form["title"].strip()
    if not title or len(title) > 150:
        abort(403)
    description = request.form["description"].strip()
    if not description or len(description) > 2000:
        abort(403)
    verdict = request.form["verdict"]
    if not re.fullmatch("[0-5]", verdict):
        abort(403)
    user_id = session.get("user_id")

    all_classes = reviews.get_all_classes()

    classes = []
    for entry in request.form.getlist("classes"):
        if entry:
            if ":" not in entry:
                abort(403)
            class_title, class_value = entry.split(":", 1)
            if class_title not in all_classes:
                abort(403)
            if class_value not in all_classes[class_title]:
                abort(403)
            classes.append((class_title, class_value))

    review_id = reviews.add_review(title, description, verdict, user_id, classes)

    return redirect("/review/" + str(review_id))

@app.route("/create_comment", methods=["POST"])
def create_comment():
    require_login()
    check_csrf()

    content = request.form["content"].strip()
    if not content or len(content) > 2000:
        abort(403)
    review_id = request.form["review_id"]
    review = reviews.get_review(review_id)
    if not review:
        abort(403)
    user_id = session["user_id"]

    reviews.add_comment(review_id, user_id, content)

    return redirect("/review/" + str(review_id))

@app.route("/edit_review/<int:review_id>")
def edit_review(review_id):
    require_login()
    review = reviews.get_review(review_id)
    if not review:
        abort(404)
    if review["user_id"] != session["user_id"]:
        abort(403)

    all_classes = reviews.get_all_classes()
    classes = {}
    for my_class in all_classes:
        classes[my_class] = ""
    for entry in reviews.get_classes(review_id):
        classes[entry["title"]] = entry["value"]

    return render_template("edit_review.html", review=review,
                           classes=classes, all_classes=all_classes)

@app.route("/images/<int:review_id>")
def edit_images(review_id):
    require_login()
    review = reviews.get_review(review_id)
    if not review:
        abort(404)
    if review["user_id"] != session["user_id"]:
        abort(403)

    images = reviews.get_images(review_id)

    return render_template("images.html", review=review, images=images)

@app.route("/add_image", methods=["POST"])
def add_image():
    require_login()
    check_csrf()

    review_id = request.form["review_id"]
    review = reviews.get_review(review_id)
    if not review:
        abort(404)
    if review["user_id"] != session["user_id"]:
        abort(403)

    file = request.files["image"]
    if not file.filename.endswith(".png"):
        flash("VIRHE: väärä tiedostomuoto")
        return redirect("/images/" + str(review_id))

    image = file.read()
    if len(image) > 100 * 1024:
        flash("VIRHE: liian suuri kuva")
        return redirect("/images/" + str(review_id))

    reviews.add_image(review_id, image)
    return redirect("/images/" + str(review_id))

@app.route("/remove_images", methods=["POST"])
def remove_images():
    require_login()
    check_csrf()

    review_id = request.form["review_id"]
    review = reviews.get_review(review_id)
    if not review:
        abort(404)
    if review["user_id"] != session["user_id"]:
        abort(403)

    for image_id in request.form.getlist("image_id"):
        reviews.remove_image(review_id, image_id)

    return redirect("/images/" + str(review_id))

@app.route("/update_review", methods=["POST"])
def update_review():
    require_login()
    check_csrf()

    review_id = request.form["review_id"]
    review = reviews.get_review(review_id)
    if not review:
        abort(404)
    if review["user_id"] != session["user_id"]:
        abort(403)

    title = request.form["title"].strip()
    if not title or len(title) > 150:
        abort(403)
    description = request.form["description"].strip()
    if not description or len(description) > 2000:
        abort(403)
    verdict = request.form["verdict"]
    if not re.fullmatch("[0-5]", verdict):
        abort(403)

    all_classes = reviews.get_all_classes()

    classes = []
    for entry in request.form.getlist("classes"):
        if entry:
            if ":" not in entry:
                abort(403)
            class_title, class_value = entry.split(":", 1)
            if class_title not in all_classes:
                abort(403)
            if class_value not in all_classes[class_title]:
                abort(403)
            classes.append((class_title, class_value))

    reviews.update_review(review_id, title, description, verdict, classes)

    return redirect("/review/" + str(review_id))

@app.route("/remove_review/<int:review_id>", methods=["GET", "POST"])
def remove_review(review_id):
    require_login()

    review = reviews.get_review(review_id)
    if not review:
        abort(404)
    if review["user_id"] != session["user_id"]:
        abort(403)

    if request.method == "GET":
        return render_template("remove_review.html", review=review)

    check_csrf()
    if "remove" in request.form:
        reviews.remove_review(review_id)
        return redirect("/")

    return redirect("/review/" + str(review_id))

@app.route("/register")
def register():
    return render_template("register.html")

@app.route("/create", methods=["POST"])
def create():
    check_csrf()
    username = request.form["username"].strip()
    password1 = request.form["password1"]
    password2 = request.form["password2"]

    if not username or len(username) > 30:
        flash("VIRHE: tunnus on tyhjä tai liian pitkä")
        return redirect("/register")

    if not password1 or len(password1) > 30:
        flash("VIRHE: salasana on tyhjä tai liian pitkä")
        return redirect("/register")

    if password1 != password2:
        flash("VIRHE: salasanat eivät ole samat")
        return redirect("/register")

    try:
        users.create_user(username, password1)
    except sqlite3.IntegrityError:
        flash("VIRHE: tunnus on jo varattu")
        return redirect("/register")

    return redirect("/")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("login.html")
    check_csrf()
    username = request.form["username"]
    password = request.form["password"]

    user_id = users.check_login(username, password)
    if user_id:
        session["user_id"] = user_id
        session["username"] = username
        session["csrf_token"] = secrets.token_hex(16)
        return redirect("/")

    flash("VIRHE: väärä tunnus tai salasana")
    return redirect("/login")

@app.route("/logout", methods=["POST"])
def logout():
    require_login()
    check_csrf()
    session.clear()
    return redirect("/")
