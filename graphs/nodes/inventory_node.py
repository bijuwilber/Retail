from database.fetch_data import _fetch_products_from_db
from datasets.products import PRODUCTS


async def fetch_inventory(state, runtime):

    products = state.get("products")
    if not products:
        products = _fetch_products_from_db() or PRODUCTS

    analysis = [] 

    for product in products:
        stock = product.get("stock", 0)
        daily_sales = product.get("daily_sales", 0)

        if daily_sales:
            days_remaining = round(stock / daily_sales, 1)
        else:
            days_remaining = float("inf")

        analysis.append(
            {
                "product_id": product.get("id"),
                "product_name": product.get("name", "Unknown"),
                "stock": stock,
                "daily_sales": daily_sales,
                "days_remaining": days_remaining,
                "reorder_required": days_remaining < 3,
            }
        )

    return {
        "inventory_analysis": analysis,
        "products": products,
    }

async def analyze_stock(state, runtime):

    pass

    return 

async def forecast(state, runtime):

    pass

    return 

async def report(state, runtime):

    pass

    return 