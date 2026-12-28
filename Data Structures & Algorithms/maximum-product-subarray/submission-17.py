class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = nums[0]
        mx = 1
        mi = 1
        for num in nums:
            temp = mx 
            mx = max(num * mx, num * mi, num)
            mi = min(temp * num, num * mi, num)
            res = max(res, mx)
        return res
        