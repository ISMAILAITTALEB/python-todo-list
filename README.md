# Python To-Do List

A simple command-line to-do list app written in Python. Tasks are saved in `tasks.json`.

## Usage

```bash
python todo.py add "Learn Python"
python todo.py add "Build a project"
python todo.py list
python todo.py done 1
python todo.py delete 2
python todo.py clear
```

## Features

- Add, list, complete, and delete tasks
- Clear all completed tasks
- Data persists in `tasks.json`
- No external dependencies — Python 3 only

## Graphical design (GUI)

```bash
python gui.py
```

Clean minimal design — white cards, charcoal text, blue accent. Click the circle to complete a task, ✕ to delete, Enter to add. Shares the same `tasks.json` with the CLI.
