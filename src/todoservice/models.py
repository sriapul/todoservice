from datetime import time, datetime, timezone

from sqlalchemy import Enum
from sqlmodel import SQLModel, Field

class Status(Enum):
    NOT_STARTED = "Not Started"
    IN_PROGRESS = "InProgress"
    COMPLETED = "Completed"

class Todo(SQLModel, table= True):
    id: int = Field(default=None, primary_key= True)
    title: str
    status: str = Field(default=Status.NOT_STARTED)
    created_at: datetime = Field(default_factory= lambda: datetime.now(tz=timezone.utc))
    updated_at: datetime | None = None