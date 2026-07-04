from langgraph.graph import StateGraph
from langgraph.graph import START, END

from typing_extensions import TypedDict

from .nodes.getproducts import get_products
from .nodes.inventory_node import analyze_inventory
from .nodes.procurement_agent import procurement_agent
from .nodes.sales_warehouse_agent import sales_warehouse_agent
from .nodes.supervisor import route_supervisor
from schemas.inventory import (
    Product,
    InventoryAnalysis,
    Recommendation,
)


class ContextSchema(TypedDict):
    model_name: str
    prompt: str


class State(TypedDict):

    user_query: str
    intent: str
    products: list[Product]
    sales: list
    inventory_analysis: list[InventoryAnalysis]

    recommendation: Recommendation


def compile_everything():

    graph = StateGraph(
        State,
        context_schema=ContextSchema,
    )

    graph.add_node("procurement_agent", procurement_agent)

    graph.add_node("analyze_inventory",analyze_inventory)

    graph.add_node("sales_warehouse_agent",sales_warehouse_agent)
    graph.add_node( 
    "supervisor",
    route_supervisor,
)
    graph.add_edge(
        START,
        "supervisor",
    )
    graph.add_conditional_edges(
        "supervisor",
        route_supervisor,  # The routing function defined above
        {
            "analyze_inventory": "analyze_inventory",
            "procurement_agent": "procurement_agent",
            "sales_warehouse_agent": "sales_warehouse_agent",
            END: END
        }
    )
    graph.add_edge(
        "analyze_inventory",
        "END",
    )
    # graph.add_edge(START, "get_products")

    graph.add_edge(
        "procurement_agent",
        "END"
    )

    graph.add_edge(
        "sales_warehouse_agent",
        END
    )

    return graph.compile()

async def invoke_retail(user_query: str):

    graph = compile_everything()

    result = await graph.ainvoke(
        {
            "user_query": user_query
        },
        context={
            "model_name": "gpt-4o-mini",
            "prompt": "",
        },
    )

    return result["recommendation"]