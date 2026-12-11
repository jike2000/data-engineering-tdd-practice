import pytest

from python_exercises import (
    ToDo,
    difference_set,
    find_duplicates,
    flatten_list_once,
    merge_dicts,
    square_tuple,
)


@pytest.mark.parametrize(
    ("items", "expected"),
    [([1, 2, 2, 3, 4, 4, 5], {2, 4}), ([1, 2, 3], set()), ([2, 2, 2], {2})],
)
def test_find_duplicates(items, expected):
    duplicates = find_duplicates(items)

    assert set(duplicates) == expected
    assert len(duplicates) == len(expected)


@pytest.mark.parametrize(
    ("first", "second", "expected"),
    [({1, 2, 3}, {2, 3, 4}, {1}), ({1}, {1}, set())],
)
def test_difference_set(first, second, expected):
    assert difference_set(first, second) == expected


@pytest.mark.parametrize(
    ("values", "expected"),
    [((1, 2, 3), (1, 4, 9)), ((), ()), ((-2, 0, 1.5), (4, 0, 2.25))],
)
def test_square_tuple(values, expected):
    assert square_tuple(values) == expected


def test_merge_dicts():
    first = {"a": 1, "b": 2}
    second = {"b": 3, "c": 4}

    assert merge_dicts(first, second) == {"a": 1, "b": 5, "c": 4}
    assert first == {"a": 1, "b": 2}
    assert second == {"b": 3, "c": 4}


def test_todo_adds_and_removes_tasks():
    todo = ToDo()
    todo.add_task("task1")
    todo.add_task("task2")
    assert todo.list_tasks() == ["task1", "task2"]

    todo.remove_task("task1")
    todo.remove_task("missing")

    assert todo.list_tasks() == ["task2"]


def test_todo_returns_a_copy():
    todo = ToDo()
    todo.add_task("original")

    todo.list_tasks().append("outside")

    assert todo.list_tasks() == ["original"]


@pytest.mark.parametrize(
    ("items", "expected"),
    [([[1, 2], [3, 4], 5], [1, 2, 3, 4, 5]), ([], []), ([[[1]], (2, 3)], [[1], (2, 3)])],
)
def test_flatten_list_once(items, expected):
    assert flatten_list_once(items) == expected
