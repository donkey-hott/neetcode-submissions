class Solution:
    def trap(self, height: List[int]) -> int:
        # water[i] = min(maxFromLeft, maxFromRight) - height[i]
        ans = 0
        l, r = 0, len(height) - 1
        maxLeft, maxRight = height[l], height[r]

        while l < r:
            if maxLeft < maxRight:
                ans += maxLeft - height[l]
                l += 1
                maxLeft = max(maxLeft, height[l])
            else:
                ans += maxRight - height[r]
                r -= 1
                maxRight = max(maxRight, height[r])
        return ans