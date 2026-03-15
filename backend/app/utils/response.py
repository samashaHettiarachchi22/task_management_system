from datetime import datetime, timezone
from typing import Any, Optional

from fastapi.responses import JSONResponse


class ResponseMessages:
    API_RUNNING = "Task Management API is running"
    TASK_CREATED = "Task created successfully"
    TASKS_FETCHED = "Tasks fetched successfully"
    TASK_UPDATED = "Task updated successfully"
    TASK_DELETED = "Task deleted successfully"
    TASK_NOT_FOUND = "Task not found"
    CREATE_TASK_FAILED = "Failed to create task"
    FETCH_TASKS_FAILED = "Failed to fetch tasks"
    UPDATE_TASK_FAILED = "Failed to update task"
    DELETE_TASK_FAILED = "Failed to delete task"
    SEARCH_TASKS_FAILED = "Failed to search tasks"
    INVALID_DATE_FORMAT = "Invalid date format. Use YYYY-MM-DD"


def build_response(
    message: str,
    code: int,
    data: Any = None,
    metadata: Optional[dict] = None,
) -> dict:
    default_metadata = {"timestamp": datetime.now(timezone.utc).isoformat()}

    if metadata:
        default_metadata.update(metadata)

    return {
        "message": message,
        "code": code,
        "data": data,
        "metadata": default_metadata,
    }


def success_response(
    message: str,
    data: Any = None,
    code: int = 200,
    metadata: Optional[dict] = None,
) -> dict:
    return build_response(message=message, code=code, data=data, metadata=metadata)


def error_response(
    message: str,
    code: int = 500,
    data: Any = None,
    metadata: Optional[dict] = None,
) -> JSONResponse:
    return JSONResponse(
        status_code=code,
        content=build_response(message=message, code=code, data=data, metadata=metadata),
    )
