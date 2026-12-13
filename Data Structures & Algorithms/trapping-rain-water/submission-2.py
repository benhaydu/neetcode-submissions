class Solution:
    def trap(self, height: List[int]) -> int:
        l = 0
        r = len(height) - 1
        lmax = 0
        rmax = 0
        count = 0

        while l < r:
            lmax = max(lmax, height[l])
            rmax = max(rmax, height[r])

            if lmax < rmax:
                l += 1
                count += max(0, lmax - height[l] )
            else:
                r -= 1
                count += max(0, rmax - height[r])
        
        return count