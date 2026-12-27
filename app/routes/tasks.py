from flask import Blueprint, request, jsonify
from marshmallow import ValidationError

from app.services.task_service import TaskService
from app.schemas.task_schema import (
    CreateTaskSchema,
    UpdateTaskSchema,
    UpdateTaskStatusSchema
)


tasks_bp = Blueprint("tasks", __name__, url_prefix="/api/tasks")

create_schema = CreateTaskSchema()
update_schema = UpdateTaskSchema()
status_schema = UpdateTaskStatusSchema()


def validate_request(schema):
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return None, (
            jsonify({"error": "Ungültiger JSON-Body."}),
            400
        )

    try:
        return schema.load(data), None

    except ValidationError as error:
        return None, (
            jsonify({"errors": error.messages}),
            400
        )


# GET /api/tasks
@tasks_bp.get("")
def get_tasks():
    tasks = TaskService.get_all_tasks()

    return jsonify([
        task.to_dict()
        for task in tasks
    ]), 200


# GET /api/tasks/1
@tasks_bp.get("/<int:task_id>")
def get_task(task_id):
    task = TaskService.get_task(task_id)

    if task is None:
        return jsonify({"error": "Aufgabe nicht gefunden."}), 404

    return jsonify(task.to_dict()), 200


# POST /api/tasks
@tasks_bp.post("")
def create_task():
    data, error = validate_request(create_schema)

    if error:
        return error

    task = TaskService.create_task(data)

    response = jsonify(task.to_dict())
    response.status_code = 201
    response.headers["Location"] = f"/api/tasks/{task.id}"

    return response


# PUT /api/tasks/1
@tasks_bp.put("/<int:task_id>")
def update_task(task_id):
    data, error = validate_request(update_schema)

    if error:
        return error

    task = TaskService.update_task(task_id, data)

    if task is None:
        return jsonify({"error": "Aufgabe nicht gefunden."}), 404

    return "", 204


# PATCH /api/tasks/1/status
@tasks_bp.patch("/<int:task_id>/status")
def update_status(task_id):
    data, error = validate_request(status_schema)

    if error:
        return error

    task = TaskService.update_status(
        task_id,
        data["status"]
    )

    if task is None:
        return jsonify({"error": "Aufgabe nicht gefunden."}), 404

    return "", 204


# DELETE /api/tasks/1
@tasks_bp.delete("/<int:task_id>")
def delete_task(task_id):
    deleted = TaskService.delete_task(task_id)

    if not deleted:
        return jsonify({"error": "Aufgabe nicht gefunden."}), 404

    return "", 204
