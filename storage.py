"""JSON-backed storage and task operations for Task Tracker CLI."""

import json
from datetime import datetime
from pathlib import Path
from typing import Literal, get_args

JSON_FILE = Path("tasks.json")
TaskStatus = Literal["todo", "in-progress", "done"]
VALID_STATUSES = set(get_args(TaskStatus))


def build_task(
    description: str,
    status: TaskStatus,
    created_at: str,
    updated_at: str,
) -> dict:
    """Build a dictionary representing a single task record."""
    return {
        "description": description,
        "status": status,
        "createdAt": created_at,
        "updatedAt": updated_at,
    }


def _load_tasks() -> dict:
    """Load tasks from JSON_FILE. Empty dict if not existent."""
    try:
        with JSON_FILE.open("r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}


def _save_tasks(tasks: dict) -> None:
    """Persist the given tasks mapping to JSON_FILE as UTF-8 JSON."""
    with JSON_FILE.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2, ensure_ascii=False)


def _ensure_task_exists(task_id: str, tasks: dict) -> None:
    """Raise KeyError if task_id is not in tasks."""
    if task_id not in tasks:
        raise KeyError(f"Task with ID: {task_id} does not exist")


def add_task(description: str) -> str:
    """Create and persist a new task with status 'todo' and return task_id."""
    tasks = _load_tasks()

    task_id = str(max(map(int, tasks.keys()), default=0) + 1)

    now = datetime.now().isoformat()
    new_task = build_task(description, "todo", now, now)
    tasks[task_id] = new_task

    _save_tasks(tasks)
    return task_id


def list_tasks(task_status: TaskStatus | None) -> dict:
    """Return all stored tasks, filtered by task_status when a valid status is given."""
    tasks = _load_tasks()

    if task_status in VALID_STATUSES:
        tasks = {
            k: v for k, v in tasks.items()
            if v["status"] == task_status
        }

    return tasks


def update_task(task_id: str, description: str) -> None:
    """Update the description and updatedAt timestamp of the specified task."""
    tasks = _load_tasks()

    _ensure_task_exists(task_id, tasks)

    tasks[task_id]["description"] = description
    tasks[task_id]["updatedAt"] = datetime.now().isoformat()

    _save_tasks(tasks)


def delete_task(task_id: str) -> None:
    """Delete the task with the given task_id."""
    tasks = _load_tasks()

    _ensure_task_exists(task_id, tasks)

    del tasks[task_id]

    _save_tasks(tasks)


def mark_task_status(task_id: str, status: TaskStatus) -> None:
    """Set the status of the task with the given task_id and persist the change."""
    tasks = _load_tasks()

    _ensure_task_exists(task_id, tasks)

    tasks[task_id]["status"] = status

    _save_tasks(tasks)

