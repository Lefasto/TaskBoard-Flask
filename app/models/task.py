from datetime import datetime, timezone
from enum import Enum

from app.extensions import db


class KanbanStatus(str, Enum):
    TODO = "Todo"
    IN_PROGRESS = "InProgress"
    DONE = "Done"


class TaskItem(db.Model):
    __tablename__ = "tasks"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    title = db.Column(
        db.String(100),
        nullable=False
    )

    description = db.Column(
        db.String(1000),
        nullable=False,
        default=""
    )

    status = db.Column(
        db.String(20),
        nullable=False,
        default=KanbanStatus.TODO.value
    )

    created_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc)
    )

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "createdAt": (
                self.created_at.isoformat()
                if self.created_at
                else None
            )
        }