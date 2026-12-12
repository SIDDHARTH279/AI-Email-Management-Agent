
from typing import Literal
from pydantic import BaseModel, Field, ConfigDict


class SuggestedAction(BaseModel):
    model_config = ConfigDict(extra="forbid")

    action_type: Literal[
        "reply",
        "attend_meeting",
        "apply",
        "pay",
        "submit",
        "review",
        "schedule",
        "follow_up",
        "other"
    ] = Field(
        description="The type of action that should be performed."
    )

    description: str = Field(
        description="A concise description of the suggested action."
    )


class ExtractedEntity(BaseModel):
    model_config = ConfigDict(extra="forbid")

    type: Literal[
        "person",
        "organization",
        "role",
        "date",
        "time",
        "location",
        "amount",
        "url",
        "other"
    ] = Field(
        description="The type of information extracted."
    )

    value: str = Field(
        description="The exact information extracted from the email."
    )


class EmailAnalysis(BaseModel):
    model_config = ConfigDict(extra="forbid")

    category: Literal[
        "Work",
        "Personal",
        "Promotions",
        "Notifications",
        "Finance",
        "Other"
    ]

    event_datetime: str | None = Field(
        default=None,
        description=(
            "The date and time of an event such as an interview, "
            "meeting, or appointment in ISO 8601 format. "
            "Return null if the event date or time is not sufficiently clear. "
            "Never invent a time or timezone."
        )
    )

    priority: Literal["High", "Medium", "Low"]

    summary: str = Field(
        description="A concise summary of the email in 2-3 sentences."
    )

    requires_response: bool = Field(
        description="Whether the recipient is expected to reply."
    )

    action_required: bool = Field(
        description="Whether the recipient needs to perform any action."
    )

    deadline: str | None = Field(
        default=None,
        description="An explicitly stated deadline in ISO 8601 format, if available."
    )

    suggested_actions: list[SuggestedAction] = Field(
        default_factory=list,
        description="Specific actions the recipient should consider taking."
    )

    entities: list[ExtractedEntity] = Field(
        default_factory=list,
        description="Important entities extracted from the email."
    )
