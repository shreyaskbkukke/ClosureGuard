from __future__ import annotations

from pydantic import BaseModel


class LiveData(BaseModel):
    live: bool
    since: str


class VersionData(BaseModel):
    version: str
    commit: str
    env: str


class HealthData(BaseModel):
    status: str
