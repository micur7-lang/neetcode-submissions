class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        ana = {}
        anaTwo = {}

        if len(s) != len(t):
            return False
            
        for i in s:
            if i not in ana:
                ana[i] = 0
            ana[i] += 1

        for i in t:
            if i not in anaTwo:
                anaTwo[i] = 0
            anaTwo[i] += 1

        return anaTwo == ana