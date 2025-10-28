from __future__ import annotations

from dotenv import load_dotenv
from fastapi import APIRouter
from datetime import datetime, timezone
from pydantic import BaseModel
import os

from api.v1.endpoints.response_utils import make_responses
from schemas.base_schema import SuccessResponse
from schemas.meta_schema import LiveData, VersionData, HealthData

load_dotenv()

router = APIRouter(tags=["Server Meta"])

STARTED_AT = datetime.now(timezone.utc)


@router.get(
    "/health",
    response_model=HealthData,
    responses=make_responses(
        success_code=200,
        success_model=HealthData,
        success_description="Service health status (light response)",
        exclude_codes=[400, 409],
    ),
)
async def health():
    return HealthData(status="ok")


@router.get(
    "/live",
    response_model=SuccessResponse[LiveData],
    responses=make_responses(
        success_code=200,
        success_model=SuccessResponse[LiveData],
        success_description="Liveness information",
        exclude_codes=[400, 409],
    ),
)
async def liveness():
    data = LiveData(live=True, since=STARTED_AT.isoformat())
    return SuccessResponse(message="OK", data=data)


@router.get(
    "/version",
    response_model=SuccessResponse[VersionData],
    responses=make_responses(
        success_code=200,
        success_model=SuccessResponse[VersionData],
        success_description="Application version info",
        exclude_codes=[400, 409],
    ),
)
async def version():
    data = VersionData(
        version=os.getenv("APP_VERSION", "0.1.0"),
        commit=os.getenv("GIT_COMMIT", "unknown"),
        env=os.getenv("APP_ENV", "dev"),
    )
    return SuccessResponse(message="OK", data=data)