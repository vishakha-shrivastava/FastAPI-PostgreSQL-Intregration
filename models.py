
from sqlalchemy import Column, Integer, String, Text, Boolean, CheckConstraint
from database import Base


class Task(Base):
    """
    Database model representing a task.

    Stores task details including title, description,
    priority level and completion status.
    """

    __tablename__ = "tasks"

    __table_args__ = (
        CheckConstraint(
            "priority IN ('low', 'medium', 'high')",
            name="check_task_priority"
        ),
    )

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    priority = Column(String, default="medium", nullable=False)
    completed = Column(Boolean, default=False, nullable=False)
