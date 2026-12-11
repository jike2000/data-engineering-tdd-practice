def find_duplicates(lst):
    """Return each repeated element once, in any order."""
    seen = set()
    duplicates = set()
    for item in lst:
        if item in seen:
            duplicates.add(item)
        seen.add(item)
    return list(duplicates)


def difference_set(a, b):
    """Return the elements in a that are absent from b."""
    return a - b


def square_tuple(tpl):
    """Return the square of each number as a tuple."""
    return tuple(value**2 for value in tpl)


def merge_dicts(d1, d2):
    """Merge two dictionaries, adding the numeric values at shared keys."""
    merged = d1.copy()
    for key, value in d2.items():
        merged[key] = merged.get(key, 0) + value
    return merged


class ToDo:
    """Manage an ordered list of tasks."""

    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def remove_task(self, task):
        if task in self.tasks:
            self.tasks.remove(task)

    def list_tasks(self):
        return self.tasks.copy()


def flatten_list_once(lst):
    """Expand the immediate list elements and preserve any deeper nesting."""
    flattened = []
    for item in lst:
        if isinstance(item, list):
            flattened.extend(item)
        else:
            flattened.append(item)
    return flattened
