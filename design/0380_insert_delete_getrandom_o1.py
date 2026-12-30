import random


class RandomizedSet:
    def __init__(self) -> None:
        self._values: list[int] = []
        self._indices: dict[int, int] = {}

    def insert(self, val: int) -> bool:
        if val in self._indices:
            return False
        self._indices[val] = len(self._values)
        self._values.append(val)
        return True

    def remove(self, val: int) -> bool:
        if val not in self._indices:
            return False
        idx = self._indices[val]
        last_val = self._values[-1]
        self._values[idx] = last_val
        self._indices[last_val] = idx
        self._values.pop()
        del self._indices[val]
        return True

    def getRandom(self) -> int:
        return random.choice(self._values)
