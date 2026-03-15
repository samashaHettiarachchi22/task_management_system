from sqlalchemy import Column, String, Integer, Date
from sqlalchemy.dialects.postgresql import UUID
import uuid
from app.utils.database import Base

class Task(Base):
    __tablename__ = "tasks_list"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, nullable=False)
    title = Column(String, nullable=False)
    description = Column(String, nullable=True)
    task_date = Column(Date, nullable=True)
    priority = Column(Integer, nullable=True, default=1)