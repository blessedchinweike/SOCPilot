from pydantic import BaseModel


class AssistantRequest(BaseModel):

    incident_id: int

    question: str

from pydantic import BaseModel


class AssistantResponse(BaseModel):

    answer: str