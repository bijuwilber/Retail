from langgraph.graph import StateGraph
from langgraph.graph import START, END

from typing_extensions import TypedDict

from .nodes.getproducts import get_products
from .nodes.analyze_inventory import analyze_inventory
from .nodes.generate_recommendation import generate_recommendation
from .nodes.understand_intent import understand_intent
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

    graph.add_node("get_products", get_products)

    graph.add_node("analyze_inventory",analyze_inventory)

    graph.add_node("generate_recommendation",generate_recommendation)
    graph.add_node(
    "understand_intent",
    understand_intent,
)
    graph.add_edge(
        START,
        "understand_intent",
    )

    graph.add_edge(
        "understand_intent",
        "get_products",
    )
    # graph.add_edge(START, "get_products")

    graph.add_edge(
        "get_products",
        "analyze_inventory"
    )
    graph.add_edge(
        "analyze_inventory",
        "generate_recommendation"
    )
    graph.add_edge(
        "generate_recommendation",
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