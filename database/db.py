import os

import psycopg2
from psycopg2 import pool

DB_POOL = None


def init_pool():
    global DB_POOL
    if DB_POOL is None:
        DB_POOL = pool.SimpleConnectionPool(
            minconn=1,
            maxconn=10,
            host=os.getenv("DB_HOST", "db.atjvxraopitcsdjajmhh.supabase.co"),
            database=os.getenv("DB_NAME", "postgres"),
            user=os.getenv("DB_USER", "postgres"),
            password=os.getenv("DB_PASSWORD", "vj5kXgLAxTw7+ip"),
            port=int(os.getenv("DB_PORT", "5432")),
            sslmode=os.getenv("DB_SSLMODE", "require"),
        )
    return DB_POOL


def get_connection():
    pool_obj = init_pool()
    return pool_obj.getconn()


def release_connection(conn):
    if DB_POOL is not None:
        DB_POOL.putconn(conn)


def close_pool():
    global DB_POOL
    if DB_POOL is not None:
        DB_POOL.closeall()
        DB_POOL = None




