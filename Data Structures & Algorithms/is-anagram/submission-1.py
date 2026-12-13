class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        char_count = {}
        if len(s) != len(t):    
            return False
        for letter in s:
           char_count[letter] = char_count.get(letter, 0) + 1 

        for letter in t:
            if letter not in char_count:
                return False
            else:
                char_count[letter] -= 1
                if char_count[letter] == 0:
                    del char_count[letter]

        if not char_count:
            return True
        return False
