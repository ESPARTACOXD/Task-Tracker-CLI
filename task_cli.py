#!/usr/bin/env python3

from argparse import ArgumentParser
from pprint import pprint
from storage import (
    add_task,
    delete_task,
    list_tasks,
    mark_task_status,
    update_task,
)


def set_args_structure(parser: ArgumentParser) -> None:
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
    parser = ArgumentParser(description="Task Tracker CLI.")
    set_args_structure(parser)
    args = parser.parse_args()

    match args.command:
        case "add":
            print(add_task(args.description))

        case "list":
            pprint(list_tasks(args.task_status))

        case "update":
            print(update_task(args.id, args.description))

        case "delete":
            print(delete_task(args.id))

        case "mark-in-progress":
            print(mark_task_status(args.id, "in-progress"))

        case "mark-done":
            print(mark_task_status(args.id, "done"))


if __name__ == "__main__":
    main()
