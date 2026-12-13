class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numDict = {}
        for i in range(len(nums)):
            comp = target - nums[i]
            if comp in numDict:
                return [numDict.get(comp), i]
            numDict[nums[i]] = i
        