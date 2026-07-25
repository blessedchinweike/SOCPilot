from pydantic import BaseModel


class TimelineEvent(BaseModel):
    time: str
    event: str