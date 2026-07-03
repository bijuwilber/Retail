import logging

from fastapi import APIRouter
from pydantic import BaseModel

from database.db import get_connection, release_connection
from graphs.retailgraph import invoke_retail

logger = logging.getLogger(__name__)
router = APIRouter()


class Query(BaseModel):
    user_query: str


def search_products(user_query: str):
    conn = get_connection()
    try:
        cur = conn.cursor()
        try:
            cur.execute(
                """
                SELECT product_name, unit_price
                FROM products
                WHERE LOWER(product_name) LIKE %s
                """,
                (f"%{user_query.lower()}%",),
            )
            return cur.fetchall()
        finally:
            cur.close()
    except Exception as exc:
        logger.exception("Failed to fetch products from the database")
        return []
    finally:
        release_connection(conn)


@router.post("/get_available_products")
async def generate_available_products(request: Query):
    products = search_products(request.user_query)
    return {"products": products}
