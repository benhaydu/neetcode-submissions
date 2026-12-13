class Solution:

    def encode(self, strs: List[str]) -> str:
        chuncks = []
        for string in strs:
            length = len(string)
            chuncks.append(f"{length}#{string}")
        return "".join(chuncks)
    def decode(self, s: str) -> List[str]:
        i = 0
        result = []
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            length = int(s[i:j])
            i = j + length + 1
            word = s[j + 1: i]
            result.append(word) 
        return result
