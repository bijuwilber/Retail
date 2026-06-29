from langchain_core.messages import HumanMessage, SystemMessage

from llm import get_llm
from prompts.intentprompt import INTENT_CLASSIFIER_PROMPT
from schemas.intent import UserIntent


async def understand_intent(state, runtime):
    model_name = "gemini-2.5-flash" 
    # llm = get_llm(runtime.context["model_name"])
    llm = get_llm(model_name)

    structured_llm = llm.with_structured_output(UserIntent)

    response: UserIntent = await structured_llm.ainvoke(
        [
            SystemMessage(content=INTENT_CLASSIFIER_PROMPT),
            HumanMessage(content=state["user_query"]),
        ]
    )

    print("=" * 50)
    print("Intent :", response.intent)
    print("Reason :", response.reasoning)
    print("=" * 50)

    return {
        "intent": response.intent
    }