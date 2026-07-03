

from langgraph.graph import StateGraph
from nodes.inventory_node import fetch_inventory, analyze_stock, forecast, report

from langgraph.graph import START, END

from typing_extensions import TypedDict

from graphs.supergraph import State
inventory_graph = StateGraph(State)

inventory_graph.add_node("fetch_inventory", fetch_inventory)
inventory_graph.add_node("analyze_stock", analyze_stock)
inventory_graph.add_node("forecast", forecast)
inventory_graph.add_node("report", report)

inventory_graph.add_edge(START, "fetch_inventory")
inventory_graph.add_edge("fetch_inventory", "analyze_stock")
inventory_graph.add_edge("analyze_stock", "forecast")
inventory_graph.add_edge("forecast", "report")
inventory_graph.add_edge("report", END)

inventory_subgraph = inventory_graph.compile()