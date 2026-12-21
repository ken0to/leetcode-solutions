class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        if len(text1) < len(text2):
            text1, text2 = text2, text1

        prev = [0] * (len(text2) + 1)
        for ch1 in text1:
            curr = [0] * (len(text2) + 1)
            for j, ch2 in enumerate(text2):
                if ch1 == ch2:
                    curr[j + 1] = prev[j] + 1
                else:
                    curr[j + 1] = max(prev[j + 1], curr[j])
            prev = curr

        return prev[-1]
