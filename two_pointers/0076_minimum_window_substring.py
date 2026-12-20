from collections import Counter


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or not s or len(t) > len(s):
            return ""

        need = Counter(t)
        required = len(need)
        formed = 0
        window: Counter[str] = Counter()

        best_len = float("inf")
        best_range = (0, 0)
        left = 0

        for right, ch in enumerate(s):
            window[ch] += 1
            if ch in need and window[ch] == need[ch]:
                formed += 1

            while formed == required:
                if right - left + 1 < best_len:
                    best_len = right - left + 1
                    best_range = (left, right + 1)

                left_ch = s[left]
                window[left_ch] -= 1
                if left_ch in need and window[left_ch] < need[left_ch]:
                    formed -= 1
                left += 1

        return "" if best_len == float("inf") else s[best_range[0] : best_range[1]]
