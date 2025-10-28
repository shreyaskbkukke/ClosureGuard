from __future__ import annotations
from fastapi import APIRouter, HTTPException, Query
from typing import Optional

from services.agent_builder_service import AgentBuilderService
from schemas.agent_builder import AgentBuilderCreate, AgentBuilderUpdate, AgentBuilderRead
from schemas.base_schema import (
    SuccessResponse, ErrorResponse, PaginatedSuccessResponse
)
from schemas.base_schema import APIResponse
from .response_utils import make_responses

router = APIRouter(prefix="/{tenant_name}/agent-builder/v1", tags=["Agent Builders"])

app = AgentBuilderService()

@router.get(
    "/agents",
    response_model=PaginatedSuccessResponse[list[AgentBuilderRead]],
    responses=make_responses(
        success_code=200,
        success_model=PaginatedSuccessResponse[list[AgentBuilderRead]],
        success_description="List of agent builders",
        include_403=True,
    ),
)
async def list_agent_builders(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=10),
    search: Optional[str] = Query(None, description="Search in title/description"),
    active: Optional[bool] = Query(None, description="Filter by is_active"),
):
    items, total, page, limit = await app.list(
        page=page, limit=limit, search_text=search, is_active=active
    )
    return PaginatedSuccessResponse(message="OK", data=items, total=total, page=page, limit=limit)


@router.get(
    "/agent/{agent_id}",
    response_model=SuccessResponse[AgentBuilderRead],
    responses=make_responses(
        success_code=200,
        success_model=SuccessResponse[AgentBuilderRead],
        success_description="Agent builder found",
        include_404=True,
    ),
)
async def get_agent_builder(agent_id: str):
    found = await app.get(agent_id)
    if not found:
        raise HTTPException(status_code=404, detail="Agent not found")
    return SuccessResponse(message="OK", data=found)


@router.post(
    "/agent",
    response_model=SuccessResponse[AgentBuilderRead],
    responses=make_responses(
        success_code=201,
        success_model=SuccessResponse[AgentBuilderRead],
        success_description="Agent builder created",
    ),
)
async def create_agent_builder(payload: AgentBuilderCreate):
    try:
        created = await app.create(payload)
        return SuccessResponse(message="Created", data=created)
    except ValueError as e:
        raise HTTPException(status_code=409, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.put(
    "/agent/{agent_id}",
    response_model=SuccessResponse[AgentBuilderRead],
    responses=make_responses(
        success_code=200,
        success_model=SuccessResponse[AgentBuilderRead],
        success_description="Agent builder updated",
        include_404=True,
    ),
)
async def update_agent_builder(agent_id: str, payload: AgentBuilderUpdate):
    try:
        updated = await app.update(agent_id, payload)
        if not updated:
            raise HTTPException(status_code=404, detail="Agent not found")
        return SuccessResponse(message="Updated", data=updated)
    except ValueError as e:
        raise HTTPException(status_code=409, detail=str(e))


@router.delete(
    "/agent/{agent_id}",
    response_model=SuccessResponse[None],
    responses=make_responses(
        success_code=200,
        success_model=SuccessResponse[None],
        success_description="Agent builder deleted",
        include_404=True,
    ),
)
async def delete_agent_builder(agent_id: str):
    ok = await app.delete(agent_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Agent not found")
    return SuccessResponse(message="Deleted", data=None)
