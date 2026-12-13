class Solution:

    def encode(self, strs: List[str]) -> str:
        chunks = []
        for string in strs:
            length = len(string)
            chunks.append(f"{length}#{string}")
        return "".join(chunks)
    def decode(self, s: str) -> List[str]:
        i = 0
        res = []
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            length = int(s[i:j])
            j += 1
            i = j + length
            word = s[j:i]
            res.append(word)
        return res