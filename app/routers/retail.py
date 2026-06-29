from fastapi import APIRouter
from pydantic import BaseModel

from graphs.retailgraph import invoke_retail

router = APIRouter()


class Query(BaseModel):
    user_query: str


@router.post("/get_available_products")
async def generate_available_products(request: Query):
    return await invoke_retail(request.user_query)
