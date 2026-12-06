class Solution:
    def maxArea(self, heights: List[int]) -> int:
        best = 0
        l, r = 0, len(heights) - 1
        while l < r:
            cur = min(heights[l], heights[r]) * (r - l)
            best = max(best, cur)
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        return best


        