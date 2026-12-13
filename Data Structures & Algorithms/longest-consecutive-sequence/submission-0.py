class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        long = 0
        for n in nums:
            if (n - 1) not in numSet:
                length = 0
                while length + n in numSet:
                    length += 1
                if long < length:
                    long = length
        return long
            
                