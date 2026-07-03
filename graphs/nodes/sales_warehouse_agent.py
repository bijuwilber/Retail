async def sales_warehouse_agent(state, runtime):

    analysis = []

    for product in state["products"]:

        days_remaining = round(
            product["stock"] / product["daily_sales"], 1
        )

        analysis.append(
            {
                "product_name": product["name"],
                "stock": product["stock"],
                "daily_sales": product["daily_sales"],
                "days_remaining": days_remaining,
                "reorder_required": days_remaining < 3,
            }
        )

    return {
        "inventory_analysis": analysis
    }