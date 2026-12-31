import json
from datetime import datetime
from typing import Literal, get_args
from pprint import pprint

JSON_FILE = 'tasks.json'
TaskStatus = Literal['todo', 'in-progress', 'done']

def createDict(description: str, status: TaskStatus, createdAt: datetime, updatedAt: datetime) -> dict:
    return {
        'description': description,
        'status': status,
        'createdAt': createdAt,
        'updatedAt': updatedAt
    }

def addTask(description: str):
    with open(JSON_FILE, 'r', encoding='utf-8') as file:
        tasks = json.load(file)
    
    id = max(map(int, tasks.keys()), default=0) + 1
    
    newTask = createDict(description, 'todo', datetime.now(), datetime.now())
    tasks[id] = newTask
    
    with open(JSON_FILE, 'w', encoding='utf-8') as file:
        json.dump(tasks, file, indent=2, ensure_ascii=False, default=str)

def listTasks(task_status: TaskStatus):
    with open(JSON_FILE, 'r', encoding='utf-8') as file:
        tasks = json.load(file)
    
    if task_status != None and task_status in get_args(TaskStatus):
        tasks = {
            k: v for k, v in tasks.items()
            if v['status'] == task_status
        }
    
    pprint(tasks)

def updateTask(id: str, description: str):
    with open(JSON_FILE, 'r', encoding='utf-8') as file:
        tasks = json.load(file)
    
    if id not in tasks.keys():
        print(f'Task with ID: {id} does not exist')
        return
    
    tasks[id] = createDict(description, tasks[id]['status'], tasks[id]['createdAt'], datetime.now())
    
    with open(JSON_FILE, 'w', encoding='utf-8') as file:
        json.dump(tasks, file, indent=2, ensure_ascii=False, default=str)

def deleteTask(id: str):
    with open(JSON_FILE, 'r', encoding='utf-8') as file:
        tasks = json.load(file)
    
    tasks.pop(id, None)
    
    with open(JSON_FILE, 'w', encoding='utf-8') as file:
        json.dump(tasks, file, indent=2, ensure_ascii=False, default=str)

def markInProgressTask(id: str):
    with open(JSON_FILE, 'r', encoding='utf-8') as file:
        tasks = json.load(file)
    
    if id not in tasks.keys():
        print(f'Task with ID: {id} does not exist')
        return
    
    tasks[id]['status'] = 'in-progress'
    
    with open(JSON_FILE, 'w', encoding='utf-8') as file:
        json.dump(tasks, file, indent=2, ensure_ascii=False, default=str)

def markDoneTask(id: str):
    with open(JSON_FILE, 'r', encoding='utf-8') as file:
        tasks = json.load(file)
    
    if id not in tasks.keys():
        print(f'Task with ID: {id} does not exist')
        return
    
    tasks[id]['status'] = 'done'
    
    with open(JSON_FILE, 'w', encoding='utf-8') as file:
        json.dump(tasks, file, indent=2, ensure_ascii=False, default=str)