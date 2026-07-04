from langchain_core.messages import HumanMessage, SystemMessage

from llm import get_llm
from prompts.intentprompt import INTENT_CLASSIFIER_PROMPT
from schemas.intent import UserIntent


async def route_supervisor(state, runtime):
    """
    Use the LLM to classify the incoming user request and route to the next node.
    """
    model_name = runtime.context.get("model_name", "gemini-2.5-flash")
    llm = get_llm(model_name)

    structured_llm = llm.with_structured_output(UserIntent)
    response: UserIntent = await structured_llm.ainvoke(
        [
            SystemMessage(content=INTENT_CLASSIFIER_PROMPT),
            HumanMessage(content=state.get("user_query", "")),
        ]
    )

    intent_map = {
        "inventory_status": "analyze_inventory",
        "reorder_products": "procurement_agent",
        "top_selling_products": "sales_warehouse_agent",
        "sales_summary": "sales_warehouse_agent",
    }

    return intent_map.get(response.intent, "END")