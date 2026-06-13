from typing import Annotated, Literal

from pydantic import BaseModel, StringConstraints


AssistantMode = Literal["plan", "checklist", "ideas", "explain"]


class AssistantRequest(BaseModel):
    query: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
    mode: AssistantMode


class AssistantResponse(BaseModel):
    answer: str


class ErrorResponse(BaseModel):
    error: str
