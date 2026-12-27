from app.extensions import db
from app.models.task import TaskItem, KanbanStatus


class TaskService:

    @staticmethod
    def get_all_tasks():
        return (
            db.session.execute(
                db.select(TaskItem).order_by(TaskItem.id)
            )
            .scalars()
            .all()
        )

    @staticmethod
    def get_task(task_id):
        return db.session.get(TaskItem, task_id)

    @staticmethod
    def create_task(data):
        task = TaskItem(
            title=data["title"].strip(),
            description=data.get("description", ""),
            status=KanbanStatus.TODO.value
        )

        db.session.add(task)
        db.session.commit()

        return task

    @staticmethod
    def update_task(task_id, data):
        task = db.session.get(TaskItem, task_id)

        if task is None:
            return None

        task.title = data["title"].strip()
        task.description = data.get("description", "")
        task.status = data["status"]

        db.session.commit()

        return task

    @staticmethod
    def update_status(task_id, status):
        task = db.session.get(TaskItem, task_id)

        if task is None:
            return None

        task.status = status

        db.session.commit()

        return task

    @staticmethod
    def delete_task(task_id):
        task = db.session.get(TaskItem, task_id)

        if task is None:
            return False

        db.session.delete(task)
        db.session.commit()

        return True