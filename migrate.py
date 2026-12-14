"""Release step: create the comments table. Safe to run again."""

import os

import psycopg

with psycopg.connect(os.environ["DATABASE_URL"], autocommit=True) as conn:
    conn.execute(
        "CREATE TABLE IF NOT EXISTS comments ("
        " id BIGSERIAL PRIMARY KEY, page TEXT NOT NULL, author TEXT NOT NULL,"
        " body TEXT NOT NULL, created_at TIMESTAMPTZ DEFAULT now())")
