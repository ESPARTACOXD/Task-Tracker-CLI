import json
from datetime import datetime
from pathlib import Path
from typing import Literal, get_args

TaskStatus = Literal["todo", "in-progress", "done"]


def build_task(description: str, status: TaskStatus, created_at: str, updated_at: str) -> dict:
    return {
        "description": description,
        "status": status,
        "createdAt": created_at,
        "updatedAt": updated_at
    }


JSON_FILE = Path("tasks.json")


def _load_tasks() -> dict:
    try:
        with open(JSON_FILE, 'r', encoding='utf-8') as file:
            return json.load(file)
    except FileNotFoundError:
        tasks = {}
        _save_tasks(tasks)
        return tasks


def _save_tasks(tasks: dict):
    with open(JSON_FILE, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2, ensure_ascii=False)


def add_task(description: str) -> str:
    tasks = _load_tasks()

    task_id = str(max(map(int, tasks.keys()), default=0) + 1)

    now = datetime.now().isoformat()
    new_task = build_task(description, "todo", now, now)
    tasks[task_id] = new_task

    _save_tasks(tasks)
    return f"Task with ID: {task_id} added succesfully!"


def list_tasks(task_status: TaskStatus | None) -> dict:
    tasks = _load_tasks()

    if task_status in get_args(TaskStatus):
        tasks = {
            k: v for k, v in tasks.items()
            if v["status"] == task_status
        }

    return tasks


def update_task(task_id: str, description: str) -> str:
    tasks = _load_tasks()

    if task_id not in tasks:
        return f"Task with ID: {task_id} does not exist"

    tasks[task_id]["description"] = description
    tasks[task_id]["updatedAt"] = datetime.now().isoformat()

    _save_tasks(tasks)
    return f"Task with ID: {task_id} updated succesfully!"


def delete_task(task_id: str) -> str:
    tasks = _load_tasks()
    
    if task_id not in tasks:
        return f"Task with ID: {task_id} does not exist"

    tasks.pop(task_id, None)

    _save_tasks(tasks)
    return f"Task with ID: {task_id} deleted succesfully!"


def mark_task_status(task_id: str, status: TaskStatus) -> str:
    tasks = _load_tasks()

    if task_id not in tasks:
        return f"Task with ID: {task_id} does not exist"

    tasks[task_id]["status"] = status

    _save_tasks(tasks)
    return f"Task with ID: {task_id} marked as '{status}' succesfully!"
