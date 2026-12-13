class Solution:
    def trap(self, height: List[int]) -> int:
        l = 0
        r = len(height) - 1
        lmax = height[l]
        rmax = height[r]
        count = 0

        while l < r:

            if lmax < rmax:
                l += 1
                count += max(0, lmax - height[l])
                lmax = max(lmax, height[l])
            else:
                r -= 1
                count += max(0, rmax - height[r])
                rmax = max(rmax, height[r])
        return count