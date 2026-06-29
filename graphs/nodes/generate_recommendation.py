async def generate_recommendation(state, runtime):

    reorder_products = []

    for item in state["inventory_analysis"]:

        if item["reorder_required"]:
            reorder_products.append(item["product_name"])

    if reorder_products:

        summary = (
            f"{len(reorder_products)} product(s) require replenishment."
        )

    else:

        summary = "Inventory levels are healthy."

    return {
        "recommendation": {
            "summary": summary,
            "reorder_products": reorder_products,
        }
    }