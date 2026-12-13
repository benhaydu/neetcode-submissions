class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):    #must be the same length to contain the same characters
            return False

        thisDict = {}
        for char in s:
            thisDict[char] = thisDict.get(char, 0) + 1

        for char in t:
            if char not in thisDict:
                return False
            thisDict[char] -= 1
            if thisDict[char] == 0:
                del thisDict[char]

        return len(thisDict) == 0
        