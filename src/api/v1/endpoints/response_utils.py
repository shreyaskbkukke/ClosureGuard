from __future__ import annotations

from typing import Any, Dict, Type
from schemas.base_schema import ErrorResponse


GENERIC_ERROR_RESPONSES: Dict[int, Dict[str, Any]] = {
    400: {"model": ErrorResponse, "description": "Bad Request"},
    409: {"model": ErrorResponse, "description": "Conflict"},
    500: {"model": ErrorResponse, "description": "Internal server error"},
}


def make_responses(
    success_code: int,
    success_model: Type[Any],
    success_description: str = "",
    include_404: bool = False,
    include_403: bool = False,
    exclude_codes: list[int] | None = None,
) -> Dict[int, Dict[str, Any]]:
    """Build a responses dict for FastAPI route decorators.

    Args:
        success_code: HTTP status code for the success case (e.g. 200, 201).
        success_model: Pydantic model for the success case.
        success_description: Description for the success case shown in OpenAPI.
        include_404: Add a 404 error response (Not found).
        include_403: Add a 403 error response (Forbidden).

    Returns:
        A dict suitable for the `responses=` parameter of FastAPI route decorators.
    """
    responses = {
        success_code: {"model": success_model, "description": success_description}
    }
    responses.update(GENERIC_ERROR_RESPONSES)

    if include_404:
        responses[404] = {"model": ErrorResponse, "description": "Not found"}
    if include_403:
        responses[403] = {"model": ErrorResponse, "description": "Access forbidden"}
    
    if exclude_codes:
        for code in exclude_codes:
            responses.pop(code, None)

    return responses
