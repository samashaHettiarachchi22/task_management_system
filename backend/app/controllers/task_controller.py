from datetime import datetime
from uuid import UUID

from sqlalchemy.orm import Session

from app.services.task_service import (
    create_task,
    delete_task,
    get_all_tasks,
    search_by_date,
    update_task,
)
from app.utils.response import ResponseMessages, error_response, success_response


def _serialize_task(task) -> dict:
    return {
        "id": str(task.id),
        "title": task.title,
        "description": task.description,
        "task_date": task.task_date.isoformat() if task.task_date else None,
        "priority": task.priority,
    }


def create_task_controller(db: Session, task_data: dict):
    try:
        task = create_task(db, task_data)
        return success_response(
            message=ResponseMessages.TASK_CREATED,
            code=201,
            data=_serialize_task(task),
        )
    except Exception as error:
        return error_response(
            message=ResponseMessages.CREATE_TASK_FAILED,
            code=500,
            metadata={"error": str(error)},
        )


def get_tasks_controller(db: Session):
    try:
        tasks = get_all_tasks(db)
        return success_response(
            message=ResponseMessages.TASKS_FETCHED,
            data=[_serialize_task(task) for task in tasks],
            metadata={"count": len(tasks)},
        )
    except Exception as error:
        return error_response(
            message=ResponseMessages.FETCH_TASKS_FAILED,
            code=500,
            metadata={"error": str(error)},
        )


def update_task_controller(db: Session, task_id: UUID, task_data: dict):
    try:
        task = update_task(db, task_id, task_data)
        if not task:
            return error_response(
                message=ResponseMessages.TASK_NOT_FOUND,
                code=404,
                metadata={"task_id": str(task_id)},
            )

        return success_response(
            message=ResponseMessages.TASK_UPDATED,
            data=_serialize_task(task),
        )
    except Exception as error:
        return error_response(
            message=ResponseMessages.UPDATE_TASK_FAILED,
            code=500,
            metadata={"error": str(error), "task_id": str(task_id)},
        )


def delete_task_controller(db: Session, task_id: UUID):
    try:
        task = delete_task(db, task_id)
        if not task:
            return error_response(
                message=ResponseMessages.TASK_NOT_FOUND,
                code=404,
                metadata={"task_id": str(task_id)},
            )

        return success_response(
            message=ResponseMessages.TASK_DELETED,
            data=_serialize_task(task),
        )
    except Exception as error:
        return error_response(
            message=ResponseMessages.DELETE_TASK_FAILED,
            code=500,
            metadata={"error": str(error), "task_id": str(task_id)},
        )


def search_tasks_by_date_controller(db: Session, task_date: str):
    try:
        datetime.strptime(task_date, "%Y-%m-%d")

        tasks = search_by_date(db, task_date)
        return success_response(
            message=ResponseMessages.TASKS_FETCHED,
            data=[_serialize_task(task) for task in tasks],
            metadata={"count": len(tasks), "task_date": task_date},
        )
    except ValueError:
        return error_response(
            message=ResponseMessages.INVALID_DATE_FORMAT,
            code=400,
        )
    except Exception as error:
        return error_response(
            message=ResponseMessages.SEARCH_TASKS_FAILED,
            code=500,
            metadata={"error": str(error), "task_date": task_date},
        )
