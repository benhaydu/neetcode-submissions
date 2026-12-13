class Solution:
    def trap(self, height: List[int]) -> int:
        l, r = 0, len(height) - 1
        lmax, rmax = height[l], height[r]
        res = 0
        while l <= r:
            if lmax < rmax:
                res += max(0, lmax - height[l])
                lmax = max(lmax, height[l])
                l += 1
            else:
                res += max(0, rmax - height[r])
                rmax = max(rmax, height[r])
                r -= 1
        return res