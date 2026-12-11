class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freq = [0] * 26
        if len(s) != len(t): return False

        for idx in range(len(s)):
            indexOfS = ord(s[idx]) - ord('a')
            freq[indexOfS] += 1
            indexOfT = ord(t[idx]) - ord('a')
            freq[indexOfT] -= 1

        return all(x == 0 for x in freq)
        