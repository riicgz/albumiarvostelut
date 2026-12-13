import db

def get_all_classes():
    sql = "SELECT title, value FROM classes ORDER BY id"
    result = db.query(sql)

    classes = {}
    for title, value in result:
        if title not in classes:
            classes[title] = []
        classes[title].append(value)

    return classes

def add_review(title, description, verdict, user_id, classes):
    sql = """INSERT INTO reviews (title, description, verdict, user_id)
             VALUES (?, ?, ?, ?)"""
    db.execute(sql, [title, description, verdict, user_id])

    review_id = db.last_insert_id()

    sql = "INSERT INTO review_classes (review_id, title, value) VALUES (?, ?, ?)"
    for class_title, value in classes:
        db.execute(sql, [review_id, class_title, value])

    return review_id

def add_comment(review_id, user_id, content):
    sql = """INSERT INTO comments (review_id, user_id, content)
             VALUES (?, ?, ?)"""
    db.execute(sql, [review_id, user_id, content])

def get_comments(review_id):
    sql = """SELECT comments.content, users.id user_id, users.username
             FROM comments, users
             WHERE comments.review_id = ? AND comments.user_id = users.id
             ORDER BY comments.id DESC"""
    return db.query(sql, [review_id])

def get_images(review_id):
    sql = "SELECT id FROM images WHERE review_id = ?"
    return db.query(sql, [review_id])

def add_image(review_id, image):
    sql = "INSERT INTO images (review_id, image) VALUES (?, ?)"
    db.execute(sql, [review_id, image])

def get_image(image_id):
    sql = "SELECT image FROM images WHERE id = ?"
    result = db.query(sql, [image_id])
    return result[0][0] if result else None

def remove_image(review_id, image_id):
    sql = "DELETE FROM images WHERE id = ? AND review_id = ?"
    db.execute(sql, [image_id, review_id])

def get_classes(review_id):
    sql = "SELECT title, value FROM review_classes WHERE review_id = ?"
    return db.query(sql, [review_id])

def get_reviews(page, page_size):
    sql = """SELECT reviews.id,
                    reviews.title,
                    users.id user_id,
                    users.username,
                    COUNT(comments.id) comment_count
             FROM reviews JOIN users ON reviews.user_id = users.id
                          LEFT JOIN comments ON reviews.id = comments.review_id
             GROUP BY reviews.id
             ORDER BY reviews.id DESC
             LIMIT ? OFFSET ?"""
    limit = page_size
    offset = page_size * (page - 1)
    return db.query(sql, [limit, offset])

def review_count():
    sql = "SELECT COUNT(*) FROM reviews"
    return db.query(sql)[0][0]

def get_review(review_id):
    sql = """SELECT reviews.id,
                    reviews.title,
                    reviews.description,
                    reviews.verdict,
                    users.id user_id,
                    users.username
             FROM reviews, users
             WHERE reviews.user_id = users.id AND
             reviews.id = ?"""
    result = db.query(sql, [review_id])
    return result[0] if result else None

def update_review(review_id, title, description, verdict, classes):
    sql = """UPDATE reviews SET title = ?,
                                description = ?,
                                verdict = ?
                            WHERE id = ?"""
    db.execute(sql, [title, description, verdict, review_id])

    sql = "DELETE FROM review_classes WHERE review_id = ?"
    db.execute(sql, [review_id])

    sql = "INSERT INTO review_classes (review_id, title, value) VALUES (?, ?, ?)"
    for class_title, value in classes:
        db.execute(sql, [review_id, class_title, value])

def remove_review(review_id):
    sql = "DELETE FROM comments WHERE review_id = ?"
    db.execute(sql, [review_id])
    sql = "DELETE FROM images WHERE review_id = ?"
    db.execute(sql, [review_id])
    sql = "DELETE FROM review_classes WHERE review_id = ?"
    db.execute(sql, [review_id])
    sql = "DELETE FROM reviews WHERE id = ?"
    db.execute(sql, [review_id])

def find_reviews(query, page, page_size):
    sql = """SELECT id, title
             FROM reviews
             WHERE title LIKE ? OR description LIKE ?
             ORDER BY id DESC
             LIMIT ? OFFSET ?"""
    like = "%" + query + "%"
    limit = page_size
    offset = page_size * (page - 1)
    return db.query(sql, [like, like, limit, offset])

def find_review_count(query):
    sql = "SELECT COUNT(*) FROM reviews WHERE title LIKE ? OR description LIKE ?"
    like = "%" + query + "%"
    return db.query(sql, [like, like])[0][0]
