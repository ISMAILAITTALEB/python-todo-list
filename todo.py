"""Simple command-line To-Do List in Python.

Usage:
    python todo.py add "Buy milk"
    python todo.py list
    python todo.py done 1
    python todo.py delete 1
    python todo.py clear

Tasks are saved in tasks.json next to this file.
"""

import json
import sys
from pathlib import Path

DATA_FILE = Path(__file__).with_name("tasks.json")


def load_tasks():
    if not DATA_FILE.exists():
        return []
    try:
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return []


def save_tasks(tasks):
    DATA_FILE.write_text(json.dumps(tasks, indent=2), encoding="utf-8")


def add_task(title):
    tasks = load_tasks()
    tasks.append({"title": title, "done": False})
    save_tasks(tasks)
    print(f"Added: {title}")


def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks yet. Add one: python todo.py add \"My task\"")
        return
    for i, task in enumerate(tasks, start=1):
        mark = "x" if task["done"] else " "
        print(f"{i}. [{mark}] {task['title']}")
    done = sum(1 for t in tasks if t["done"])
    print(f"\n{done}/{len(tasks)} done")


def set_done(index):
    tasks = load_tasks()
    if not 1 <= index <= len(tasks):
        print("Invalid task number.")
        return
    tasks[index - 1]["done"] = True
    save_tasks(tasks)
    print(f"Done: {tasks[index - 1]['title']}")


def delete_task(index):
    tasks = load_tasks()
    if not 1 <= index <= len(tasks):
        print("Invalid task number.")
        return
    removed = tasks.pop(index - 1)
    save_tasks(tasks)
    print(f"Deleted: {removed['title']}")


def clear_done():
    tasks = [t for t in load_tasks() if not t["done"]]
    save_tasks(tasks)
    print("Cleared completed tasks.")


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return
    command = argv[1].lower()
    if command == "add" and len(argv) > 2:
        add_task(" ".join(argv[2:]))
    elif command == "list":
        list_tasks()
    elif command == "done" and len(argv) > 2 and argv[2].isdigit():
        set_done(int(argv[2]))
    elif command == "delete" and len(argv) > 2 and argv[2].isdigit():
        delete_task(int(argv[2]))
    elif command == "clear":
        clear_done()
    else:
        print(__doc__)


if __name__ == "__main__":
    main(sys.argv)
