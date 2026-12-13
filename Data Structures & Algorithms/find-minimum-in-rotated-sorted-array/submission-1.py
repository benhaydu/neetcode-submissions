class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        res = None
        while l <= r:
            mid = (l + r) // 2
            if res is None or res > nums[mid]:
                res = nums[mid]
            if nums[mid] > nums[r]:
                l = mid + 1
            else:
                r = mid - 1
        return res