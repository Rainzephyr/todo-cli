#!/usr/bin/env python3
"""A tiny command-line todo manager that stores tasks in a JSON file.

Usage:
    python todo.py add "写周报"
    python todo.py list
    python todo.py done 1
    python todo.py remove 1
"""

import argparse
import json
import sys
import time
from pathlib import Path

DEFAULT_FILE = Path.home() / ".todo.json"


def load(path):
    """Load tasks from *path*. Missing or empty files yield an empty list."""
    path = Path(path)
    if not path.exists():
        return []
    try:
        with path.open(encoding="utf-8") as fh:
            data = json.load(fh)
    except (json.JSONDecodeError, OSError):
        return []
    return data if isinstance(data, list) else []


def save(path, tasks):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        json.dump(tasks, fh, ensure_ascii=False, indent=2)


def next_id(tasks):
    return max((t["id"] for t in tasks), default=0) + 1


def add_task(tasks, text):
    task = {
        "id": next_id(tasks),
        "text": text,
        "done": False,
        "created_at": time.strftime("%Y-%m-%d %H:%M:%S"),
    }
    tasks.append(task)
    return task


def find_task(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


def format_task(task):
    mark = "[x]" if task["done"] else "[ ]"
    return f"{task['id']:>3} {mark} {task['text']}"


def build_parser():
    parser = argparse.ArgumentParser(description="Tiny command-line todo manager")
    parser.add_argument("--file", default=str(DEFAULT_FILE), help="path to the JSON data file")
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="add a task")
    p_add.add_argument("text", help="task description")

    sub.add_parser("list", help="list all tasks")

    p_done = sub.add_parser("done", help="mark a task as done")
    p_done.add_argument("id", type=int)

    p_remove = sub.add_parser("remove", help="delete a task")
    p_remove.add_argument("id", type=int)
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    tasks = load(args.file)

    if args.command == "add":
        task = add_task(tasks, args.text)
        save(args.file, tasks)
        print(f"added: {format_task(task)}")
    elif args.command == "list":
        if not tasks:
            print("no tasks")
        for task in tasks:
            print(format_task(task))
    elif args.command == "done":
        task = find_task(tasks, args.id)
        if task is None:
            print(f"task {args.id} not found", file=sys.stderr)
            return 1
        task["done"] = True
        save(args.file, tasks)
        print(f"done: {format_task(task)}")
    elif args.command == "remove":
        task = find_task(tasks, args.id)
        if task is None:
            print(f"task {args.id} not found", file=sys.stderr)
            return 1
        tasks.remove(task)
        save(args.file, tasks)
        print(f"removed: {format_task(task)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
