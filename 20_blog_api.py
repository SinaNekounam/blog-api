from fastapi import FastAPI, HTTPException
import sqlite3
from datetime import datetime
from pydantic import BaseModel


DB_NAME = "blog.db"

app = FastAPI()

class NewPost(BaseModel):
    title: str
    body: str

def setup_database():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS posts (
            id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            body TEXT NOT NULL,
            created TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


setup_database()


@app.get("/")
def home():
    return {"message": "Blog API is running"}


@app.get("/posts")
def get_posts():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT id, title, body, created FROM posts")

    rows = cursor.fetchall()
    conn.close()

    posts = []
    for row in rows:
        posts.append({
            "id": row[0],
            "title": row[1],
            "body": row[2],
            "created": row[3],
        })

    return posts

@app.post("/posts")
def create_post(post: NewPost):
    created = datetime.now().strftime("%Y-%m-%d")

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # INSERT into posts (title, body, created) with three ? placeholders.
    # the values come from the model: post.title, post.body, created
    cursor.execute("INSERT INTO posts (title, body, created) VALUES (?, ?, ?)", (post.title, post.body, created))

    conn.commit()
    new_id = cursor.lastrowid  # the id SQLite just gave this new row
    conn.close()

    return {"id": new_id, "title": post.title, "body": post.body, "created": created}


@app.get("/posts/{post_id}")
def get_post(post_id: int):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # SELECT id, title, body, created FROM posts WHERE id = ?
    # pass (post_id,) as the value
    cursor.execute("SELECT id, title, body, created FROM posts WHERE id = ?", (post_id,))

    row = cursor.fetchone()
    conn.close()

    # not found -> return a proper 404
    if row is None:
        raise HTTPException(status_code = 404, detail = "Post not found")

    return {"id": row[0], "title": row[1], "body": row[2], "created": row[3]}


@app.put("/posts/{post_id}")
def update_post(post_id: int, post: NewPost):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # UPDATE posts SET title = ?, body = ? WHERE id = ?
    # values: (post.title, post.body, post_id)
    cursor.execute("UPDATE posts SET title = ?, body = ? WHERE id = ?", (post.title, post.body, post_id))

    conn.commit()
    updated = cursor.rowcount   # how many rows actually changed
    conn.close()

    # if nothing matched that id, it doesn't exist
    if updated == 0:
        raise HTTPException(status_code = 404, detail = "Post not found")

    return {"id": post_id, "title": post.title, "body": post.body}


@app.delete("/posts/{post_id}")
def delete_post(post_id: int):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # DELETE FROM posts WHERE id = ?   (value: (post_id,))
    cursor.execute("DELETE FROM posts WHERE id = ?", (post_id,))

    conn.commit()
    deleted = cursor.rowcount   # 0 means no post had that id
    conn.close()

    if deleted == 0:
        raise HTTPException(status_code = 404, detail = "Post not found")

    return {"message": "Post deleted"}


# --- run block stays at the very bottom, after ALL endpoints ---
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app)




