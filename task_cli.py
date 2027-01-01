#!/usr/bin/env python3
"""Command-line interface entry point for Task Tracker CLI."""

import sys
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
    """Register CLI subcommands and their arguments on the given parser."""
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
    parser_mark_in_progress = subparsers.add_parser(
        "mark-in-progress",
        help='Mark a task as "in-progress"',
    )
    parser_mark_in_progress.add_argument("id")

    # MARK-DONE - ID
    parser_mark_done = subparsers.add_parser(
        "mark-done",
        help='Mark a task as "done"',
    )
    parser_mark_done.add_argument("id")


def main() -> None:
    """Parse CLI arguments and dispatch the requested task command."""
    parser = ArgumentParser(description="Task Tracker CLI.")
    set_args_structure(parser)
    args = parser.parse_args()

    try:
        match args.command:
            case "add":
                task_id = add_task(args.description)
                print(f"Task with ID: {task_id} added successfully!")

            case "list":
                pprint(list_tasks(args.task_status))

            case "update":
                update_task(args.id, args.description)
                print(f"Task with ID: {args.id} updated successfully!")

            case "delete":
                delete_task(args.id)
                print(f"Task with ID: {args.id} deleted successfully!")

            case "mark-in-progress":
                status = "in-progress"
                mark_task_status(args.id, status)
                print(f"Task with ID: {args.id} marked as '{status}' successfully!")

            case "mark-done":
                status = "done"
                mark_task_status(args.id, status)
                print(f"Task with ID: {args.id} marked as '{status}' successfully!")
    except KeyError as err:
        sys.exit(err.args[0])


if __name__ == "__main__":
    main()

