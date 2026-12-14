from typing import Literal
from pydantic import BaseModel, ConfigDict, Field


class CustomerSupportTicket(BaseModel):

    model_config = ConfigDict(extra="forbid")

    customer_name: str = Field(
        description="Customer name, or Not provided if unknown."
    )

    issue_summary: str

    sentiment: Literal["positive", "neutral", "negative"]

    priority: Literal["low", "medium", "high", "urgent"]

    refund_requested: bool

    recommended_action: str