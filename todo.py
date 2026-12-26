"""A simple command-line to-do app.

Usage:
    python todo.py add "Finish assignment"
    python todo.py list
    python todo.py done 1
    python todo.py delete 1
"""
import argparse
import json
from pathlib import Path

FILE = Path(__file__).with_name("tasks.json")


def load():
    if not FILE.exists():
        return []
    return json.loads(FILE.read_text(encoding="utf-8"))


def save(tasks):
    FILE.write_text(json.dumps(tasks, indent=2), encoding="utf-8")


def show(tasks):
    if not tasks:
        print("No tasks yet.")
        return
    for number, task in enumerate(tasks, start=1):
        mark = "x" if task["done"] else " "
        print(f"{number}. [{mark}] {task['title']}")


def main():
    parser = argparse.ArgumentParser(description="Manage your to-do list.")
    commands = parser.add_subparsers(dest="command", required=True)

    commands.add_parser("add", help="add a task").add_argument("title")
    commands.add_parser("list", help="show all tasks")
    for name, text in (("done", "mark a task done"), ("delete", "remove a task")):
        commands.add_parser(name, help=text).add_argument("number", type=int)

    args = parser.parse_args()
    tasks = load()

    if args.command == "add":
        tasks.append({"title": args.title, "done": False})
    elif args.command in ("done", "delete"):
        if not 1 <= args.number <= len(tasks):
            parser.error(f"there is no task number {args.number}")
        if args.command == "done":
            tasks[args.number - 1]["done"] = True
        else:
            tasks.pop(args.number - 1)

    save(tasks)
    show(tasks)


if __name__ == "__main__":
    main()