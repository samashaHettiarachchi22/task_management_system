from sqlalchemy.orm import Session

from app.models.task_model import Task


def create_task(db: Session, task_data: dict):
    cleaned_data = {key: value for key, value in task_data.items() if value is not None}

    try:
        task = Task(**cleaned_data)
        db.add(task)
        db.commit()
        db.refresh(task)
        return task
    except Exception:
        db.rollback()
        raise


def get_all_tasks(db: Session):
    return db.query(Task).all()


def get_task_by_id(db: Session, task_id):
    return db.query(Task).filter(Task.id == task_id).first()


def update_task(db: Session, task_id, data: dict):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        return None

    for key, value in data.items():
        setattr(task, key, value)

    db.commit()
    db.refresh(task)
    return task


def delete_task(db: Session, task_id):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        return None

    db.delete(task)
    db.commit()
    return task


def search_by_date(db: Session, task_date):
    return db.query(Task).filter(Task.task_date == task_date).all()
