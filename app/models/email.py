from typing import Literal
from pydantic import BaseModel, Field


class EmailAnalysis(BaseModel):
    category: Literal[
        'Work',
        'Personal',
        'Promotions',
        'Notifications',
        'Finance',
        'Other'
    ]

    priority: Literal['High', 'Medium', 'Low']

    summary: str = Field(
        description='A consice summary of the email in 2-3 sentences.'
    )

    requires_response: bool = Field(
        description='Whether the recipeint is expected to reply to this email.'
    )