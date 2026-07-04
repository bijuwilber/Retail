
from database.db import get_connection, release_connection


def _fetch_products_from_db():
    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT id, product_name, stock, daily_sales
                FROM products
                """
            )
            rows = cur.fetchall()
            return [
                {
                    "id": row[0],
                    "name": row[1],
                    "stock": row[2] or 0,
                    "daily_sales": row[3] or 0,
                }
                for row in rows
            ]
    except Exception:
        try:
            if conn is not None:
                with conn.cursor() as cur:
                    cur.execute(
                        """
                        SELECT product_name, unit_price
                        FROM products
                        """
                    )
                    rows = cur.fetchall()
                    return [
                        {
                            "name": row[0],
                            "stock": 0,
                            "daily_sales": 0,
                        }
                        for row in rows
                    ]
        except Exception:
            return []
    finally:
        if conn is not None:
            release_connection(conn)