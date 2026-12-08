
"""Core logic for the to-do list app."""
import numpy as np


class TodoList:
    def __init__(self):
        self._items = []

    def add_task(self, title):
        if not title or not title.strip():
            raise ValueError("title must not be empty")
        task_id = len(self._items) + 1
        self._items.append({"id": task_id, "title": title.strip(), "done": False})
        return task_id

    def complete_task(self, task_id):
        for item in self._items:
            if item["id"] == task_id:
                item["done"] = True
                return True
        raise KeyError(task_id)

    def list_tasks(self, only_open=False):
        if only_open:
            return [i for i in self._items if not i["done"]]
        return list(self._items)

    def completion_rate(self):
        if not self._items:
            return 0.0
        done = np.array([i["done"] for i in self._items], dtype=float)
        return float(np.round(done.mean(), 2))

    def mark_done(self, param):
        pass
