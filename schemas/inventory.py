from typing import TypedDict, List


class Product(TypedDict):
    id: int
    name: str
    stock: int
    daily_sales: int


class InventoryAnalysis(TypedDict):
    product_name: str
    stock: int
    daily_sales: int
    days_remaining: float
    reorder_required: bool


class Recommendation(TypedDict):
    summary: str
    reorder_products: List[str]