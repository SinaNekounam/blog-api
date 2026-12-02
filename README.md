# Blog API

A simple REST API for managing blog posts, built with FastAPI and SQLite. Supports full CRUD operations (create, read, update, delete) with automatic data validation and interactive API documentation.

## Built With

- **Python**
- **FastAPI** — web framework
- **Uvicorn** — ASGI server
- **SQLite** — database (via Python's built-in `sqlite3`)

## Features

- Create, list, read, update, and delete blog posts
- Data stored in a SQLite database (persists between runs)
- Automatic request validation with Pydantic
- Proper HTTP status codes (`200` success, `404` not found)
- Interactive API docs auto-generated at `/docs`

## Getting Started

### 1. Install the dependencies

```bash
pip install fastapi uvicorn
```

### 2. Run the server

```bash
python 20_blog_api.py
```

The server will start at `http://127.0.0.1:8000`.

### 3. Open the interactive docs

Go to **http://127.0.0.1:8000/docs** in your browser to try every endpoint directly from the page.

## API Endpoints

| Method   | Endpoint          | Description              |
|----------|-------------------|--------------------------|
| `GET`    | `/posts`          | List all posts           |
| `GET`    | `/posts/{id}`     | Get a single post by id  |
| `POST`   | `/posts`          | Create a new post        |
| `PUT`    | `/posts/{id}`     | Update an existing post  |
| `DELETE` | `/posts/{id}`     | Delete a post            |

### Example: create a post

**Request** — `POST /posts`

```json
{
  "title": "My first post",
  "body": "Hello world"
}
```

**Response**

```json
{
  "id": 1,
  "title": "My first post",
  "body": "Hello world",
  "created": "2026-12-02"
}
```

## Data Model

Each post has the following fields:

| Field     | Type    | Description                     |
|-----------|---------|---------------------------------|
| `id`      | integer | Auto-assigned unique id         |
| `title`   | text    | Post title                      |
| `body`    | text    | Post content                    |
| `created` | text    | Date the post was created       |

## Possible Next Steps

- Add user accounts and authentication
- Add pagination to the post list
- Write automated tests
- Deploy to a cloud host
