class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        s1_counts = [0] * 26
        window_counts = [0] * 26
        base = ord("a")

        for ch in s1:
            s1_counts[ord(ch) - base] += 1

        window_size = len(s1)
        for i, ch in enumerate(s2):
            window_counts[ord(ch) - base] += 1
            if i >= window_size:
                window_counts[ord(s2[i - window_size]) - base] -= 1
            if window_counts == s1_counts:
                return True

        return False
