from langchain_google_genai import ChatGoogleGenerativeAI

from settings import GOOGLE_API_KEY


def get_llm(model_name: str):
    # Normalize the string to lower case to prevent typos
    model_lower = model_name.lower()
    
    # Route to OpenAI if the context asks for a GPT model
    # if "gpt" in model_lower:
    #     return ChatOpenAI(
    #         model=model_name,
    #         openai_api_key=os.getenv("OPENAI_API_KEY"),
    #         temperature=0.2,
    #     )
    
    # Default to Google Gemini for everything else
    return ChatGoogleGenerativeAI(
        model=model_name,
        google_api_key=GOOGLE_API_KEY,
        temperature=0.2,
    )