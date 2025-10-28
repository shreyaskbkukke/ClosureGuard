from __future__ import annotations
from typing import Annotated, Optional
from datetime import datetime, timezone
from uuid import uuid4

from beanie import Document, Indexed, before_event, Insert, Replace, Save, Update
from pydantic import Field

class AgentBuilder(Document):
    agent_id: Annotated[str, Indexed(unique=True)] = Field(default_factory=lambda: uuid4().hex)

    title: Annotated[str, Indexed(unique=True)]
    description: Optional[str] = None
    is_active: bool = True

    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    @before_event(Insert)
    def _set_created_updated_on_insert(self):
        now = datetime.now(timezone.utc)
        self.created_at = now
        self.updated_at = now

    @before_event(Replace)
    @before_event(Save)
    @before_event(Update)
    def _touch_updated_on_update(self):
        self.updated_at = datetime.now(timezone.utc)

    class Settings:
        name = "agent_builders"
