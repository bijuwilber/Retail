from typing import Literal

from pydantic import BaseModel, Field


class UserIntent(BaseModel):
    """
    Structured output returned by the LLM.
    """

    intent: Literal[
        "inventory_status",
        "reorder_products",
        "top_selling_products",
        "sales_summary",
        "unknown",
    ] = Field(
        description="Detected user intent."
    )

    reasoning: str = Field(
        description="Short explanation for why this intent was selected."
    )