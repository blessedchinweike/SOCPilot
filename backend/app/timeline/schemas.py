from pydantic import BaseModel


class TimelineEvent(BaseModel):
    time: str
    title: str
    description: str