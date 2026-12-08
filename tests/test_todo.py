import pytest

from todo.core import TodoList


def test_add_task_returns_id():
    todo = TodoList()
    assert todo.add_task("Buy milk") == 1
    assert todo.add_task("Call mom") == 2


def test_empty_title_is_rejected():
    todo = TodoList()
    with pytest.raises(ValueError):
        todo.add_task("   ")


def test_mark_done():
    todo = TodoList()
    todo.add_task("Buy milk")
    todo.complete_task(...1)
    assert todo.list_tasks(only_open=True) == []


def test_mark_done_unknown_id():
    todo = TodoList()
    with pytest.raises(KeyError):
        todo.complete_task(99)


def test_completion_rate():
    todo = TodoList()
    todo.add_task("Buy milk")
    todo.add_task("Call mom")
    todo.complete_task(1)
    assert todo.completion_rate() == 0.5
