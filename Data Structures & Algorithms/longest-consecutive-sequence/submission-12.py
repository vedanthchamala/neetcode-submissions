class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        best = 0
        for num in nums:
            if (num - 1) in seen:
                continue
            cur = 1 
            while (num + cur) in seen:
                cur += 1
            best = max(best, cur)
        return best

            
            

        