"""To-Do List with a clean graphical design (Tkinter).

Run:  python gui.py
Uses the same tasks.json as todo.py.
"""

import tkinter as tk
from tkinter import font

from todo import load_tasks, save_tasks

BG = "#f7f7f8"
PANEL = "#ffffff"
INK = "#18181b"
MUTED = "#71717a"
LINE = "#e7e7ea"
ACCENT = "#2563eb"
ACCENT_DARK = "#1d4ed8"
DONE_BG = "#eff4ff"


class TodoApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("To-Do List")
        self.geometry("460x620")
        self.minsize(380, 480)
        self.configure(bg=BG)
        self.tasks = load_tasks()

        title_font = font.Font(family="Segoe UI", size=24, weight="bold")
        normal = font.Font(family="Segoe UI", size=12)
        small = font.Font(family="Segoe UI", size=10)

        header = tk.Frame(self, bg=BG)
        header.pack(fill="x", padx=28, pady=(28, 4))
        tk.Label(header, text="To-Do List", font=title_font, bg=BG, fg=INK).pack(anchor="w")
        self.subtitle = tk.Label(header, text="", font=small, bg=BG, fg=MUTED)
        self.subtitle.pack(anchor="w", pady=(2, 0))

        add_row = tk.Frame(self, bg=BG)
        add_row.pack(fill="x", padx=28, pady=18)
        self.entry = tk.Entry(
            add_row, font=normal, relief="flat", bg=PANEL, fg=INK,
            highlightthickness=1, highlightbackground=LINE, highlightcolor=ACCENT,
        )
        self.entry.pack(side="left", fill="x", expand=True, ipady=9, padx=(0, 10))
        self.entry.bind("<Return>", lambda _e: self.add_task())
        tk.Button(
            add_row, text="+  Add", font=normal, bg=ACCENT, fg="white",
            activebackground=ACCENT_DARK, activeforeground="white",
            relief="flat", cursor="hand2", padx=18, pady=8, command=self.add_task,
        ).pack(side="right")

        self.list_frame = tk.Frame(self, bg=BG)
        self.list_frame.pack(fill="both", expand=True, padx=28)

        footer = tk.Frame(self, bg=BG)
        footer.pack(fill="x", padx=28, pady=18)
        tk.Button(
            footer, text="Clear completed", font=small, bg=BG, fg=MUTED,
            activebackground=BG, relief="flat", cursor="hand2", command=self.clear_done,
        ).pack(side="right")

        self.normal_font = normal
        self.small_font = small
        self.render()
        self.entry.focus_set()

    def render(self):
        for child in self.list_frame.winfo_children():
            child.destroy()

        done = sum(1 for t in self.tasks if t["done"])
        self.subtitle.config(text=f"{done} of {len(self.tasks)} tasks completed")

        if not self.tasks:
            tk.Label(
                self.list_frame, text="No tasks yet.\nAdd your first task above.",
                font=self.normal_font, bg=BG, fg=MUTED, justify="center",
            ).pack(pady=60)
            return

        for index, task in enumerate(self.tasks):
            row = tk.Frame(
                self.list_frame, bg=DONE_BG if task["done"] else PANEL,
                highlightthickness=1, highlightbackground=LINE,
            )
            row.pack(fill="x", pady=5)

            check = tk.Label(
                row, text="✓" if task["done"] else "○",
                font=self.normal_font, bg=row["bg"],
                fg=ACCENT if task["done"] else MUTED, cursor="hand2", padx=12,
            )
            check.pack(side="left", pady=12)
            check.bind("<Button-1>", lambda _e, i=index: self.toggle(i))

            label = tk.Label(
                row, text=task["title"], font=self.normal_font, bg=row["bg"],
                fg=MUTED if task["done"] else INK, anchor="w",
            )
            if task["done"]:
                label.config(font=font.Font(family="Segoe UI", size=12, overstrike=True))
            label.pack(side="left", fill="x", expand=True)

            delete = tk.Label(
                row, text="✕", font=self.small_font, bg=row["bg"],
                fg=MUTED, cursor="hand2", padx=14,
            )
            delete.pack(side="right")
            delete.bind("<Button-1>", lambda _e, i=index: self.delete(i))

    def add_task(self):
        title = self.entry.get().strip()
        if not title:
            return
        self.tasks.append({"title": title, "done": False})
        save_tasks(self.tasks)
        self.entry.delete(0, "end")
        self.render()

    def toggle(self, index):
        self.tasks[index]["done"] = not self.tasks[index]["done"]
        save_tasks(self.tasks)
        self.render()

    def delete(self, index):
        self.tasks.pop(index)
        save_tasks(self.tasks)
        self.render()

    def clear_done(self):
        self.tasks = [t for t in self.tasks if not t["done"]]
        save_tasks(self.tasks)
        self.render()


if __name__ == "__main__":
    TodoApp().mainloop()
