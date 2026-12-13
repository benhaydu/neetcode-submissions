class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        current = 0;
        max = 0;
        streak = False
        for i in range(len(nums)):
            if nums[i] == 1:
                current += 1
                streak = True
            elif streak:
                if current > max:
                    max = current
                streak = False
                current = 0
        
        if current > max:
            max = current
        return max

