from datasets.products import PRODUCTS

async def get_products(state, runtime):

    print("Fetching inventory...")
    return {
        "products": PRODUCTS
    }