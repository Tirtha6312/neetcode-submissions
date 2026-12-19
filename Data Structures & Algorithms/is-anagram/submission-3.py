class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        d1 = {}

        for ch in s:
            d1[ch] = d1.get(ch, 0) + 1

        for ch in t:
            d1[ch] = d1.get(ch, 0) - 1

        for value in d1.values():
            if value != 0:
                return False

        return True