class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count_t = {}
        count_s = {}
        if len(s) != len(t):
            return False

        return sorted(s) == sorted(t)
        


        