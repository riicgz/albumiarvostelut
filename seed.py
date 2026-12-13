import random
import sqlite3
from werkzeug.security import generate_password_hash

db = sqlite3.connect("database.db")

db.execute("DELETE FROM images")
db.execute("DELETE FROM review_classes")
db.execute("DELETE FROM comments")
db.execute("DELETE FROM reviews")
db.execute("DELETE FROM users")

user_count = 1000
review_count = 10**5
comment_count = 10**6
password_hash = generate_password_hash("testpassword")

for i in range(1, user_count + 1):
    db.execute("""INSERT INTO users (username, password_hash)
                  VALUES (?, ?)""",
               ["user" + str(i), password_hash])

for i in range(1, review_count + 1):
    user_id = random.randint(1, user_count)
    verdict = random.randint(0, 5)
    db.execute("""INSERT INTO reviews (title, description, verdict, user_id)
                  VALUES (?, ?, ?, ?)""",
               ["album" + str(i), "review" + str(i), verdict, user_id])

for i in range(1, comment_count + 1):
    user_id = random.randint(1, user_count)
    review_id = random.randint(1, review_count)
    db.execute("""INSERT INTO comments (content, user_id, review_id)
                  VALUES (?, ?, ?)""",
               ["comment" + str(i), user_id, review_id])

db.commit()
db.close()
