#!/usr/bin/env python3

import argparse
from datetime import datetime
from utils import *

def setArgsStructure(parser):
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    # ADD - DESCRIPTION
    parser_add = subparsers.add_parser("add", help="Add a task to the list")
    parser_add.add_argument("description")

    # LIST - *TASK_STATUS
    parser_list = subparsers.add_parser("list", help="List all tasks from the list")
    parser_list.add_argument("task_status", nargs="?")
    
    # UPDATE - ID - DESCRIPTION
    parser_update = subparsers.add_parser("update", help="Update a task from the list")
    parser_update.add_argument("id")
    parser_update.add_argument("description")
    
    # DELETE - ID
    parser_delete = subparsers.add_parser("delete", help="Delete a task from the list")
    parser_delete.add_argument("id")
    
    # MARK-IN-PROGRESS - ID
    parser_mark_in_progress = subparsers.add_parser("mark-in-progress", help='Mark a task as "in-progress"')
    parser_mark_in_progress.add_argument("id")
    
    # MARK-DONE - ID
    parser_mark_done = subparsers.add_parser("mark-done", help='Mark a task as "done"')
    parser_mark_done.add_argument("id")

def main():
    try:
        with open(JSON_FILE, "x", encoding="utf-8") as file:
            file.write("{}")
    except FileExistsError:
        pass
    
    parser = argparse.ArgumentParser(description='Task Tracker CLI.')
    setArgsStructure(parser)
    args = parser.parse_args()
    
    match args.command:
        case 'add':
            addTask(args.description)
        
        case 'list':
            listTasks(args.task_status)
        
        case 'update':
            updateTask(args.id, args.description)
        
        case 'delete':
            deleteTask(args.id)
        
        case 'mark-in-progress':
            markInProgressTask(args.id)
        
        case 'mark-done':
            markDoneTask(args.id)

if __name__ == "__main__":
    main()