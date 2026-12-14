"""Client preview of a website redesign.

Serves the new site from ``site/`` and lets the client leave a comment on any
page. The agency reads every comment on ``feedback.html``.
"""

import os

import psycopg
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

app = FastAPI(title="Chez Margaux, site preview")


class Comment(BaseModel):
    """A comment left by the client on one page of the preview."""

    page: str = Field(min_length=1, max_length=100)
    author: str = Field(min_length=1, max_length=80)
    body: str = Field(min_length=1, max_length=2000)


def db() -> psycopg.Connection:
    """Open a connection to the Postgres database Nerdit bound to this app."""
    return psycopg.connect(os.environ["DATABASE_URL"], autocommit=True)


@app.get("/health")
def health() -> dict:
    """Liveness probe. Never touches the database."""
    return {"status": "ok"}


@app.get("/api/comments")
def list_comments() -> list[dict]:
    """Every comment, newest first. The page escapes them before showing them."""
    with db() as conn:
        rows = conn.execute("SELECT page, author, body, created_at FROM comments ORDER BY id DESC LIMIT 200").fetchall()
    return [{"page": p, "author": a, "body": b, "at": at.isoformat()} for p, a, b, at in rows]


@app.post("/api/comments", status_code=201)
def add_comment(comment: Comment) -> dict:
    """Store one comment."""
    with db() as conn:
        conn.execute("INSERT INTO comments (page, author, body) VALUES (%s, %s, %s)",
                     (comment.page, comment.author, comment.body))
    return {"saved": True}


app.mount("/", StaticFiles(directory="site", html=True), name="site")
