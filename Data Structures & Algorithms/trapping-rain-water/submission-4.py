class Solution:
    def trap(self, height: List[int]) -> int:
        total = 0
        l, r = 0, len(height) - 1
        maxL, maxR = height[l], height[r]
        while l < r:
            if maxL < maxR:
                l += 1
                total += max(0, maxL - height[l])
                maxL = max(maxL, height[l])
            else:
                r -= 1
                total += max(0, maxR - height[r])
                maxR = max(maxR, height[r])
        return total
        