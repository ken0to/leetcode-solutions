from collections import defaultdict, deque
from typing import List


class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        word_set = set(wordList)
        if endWord not in word_set:
            return 0

        patterns: dict[str, list[str]] = defaultdict(list)
        word_len = len(beginWord)
        for word in word_set:
            for i in range(word_len):
                patterns[word[:i] + "*" + word[i + 1 :]].append(word)

        queue: deque[tuple[str, int]] = deque([(beginWord, 1)])
        visited = {beginWord}

        while queue:
            word, steps = queue.popleft()
            for i in range(word_len):
                pattern = word[:i] + "*" + word[i + 1 :]
                for neighbor in patterns[pattern]:
                    if neighbor == endWord:
                        return steps + 1
                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append((neighbor, steps + 1))

        return 0
