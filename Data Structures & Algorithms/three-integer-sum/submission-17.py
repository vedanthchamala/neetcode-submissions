class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        l = 0
        res = []
        while l < len(nums) - 1:
            if nums[l] > 0:
                return res
            a = l + 1
            b = len(nums) - 1
            
            while a < b:
                cur = nums[l] + nums[a] + nums[b]
                if cur == 0:
                    res.append([nums[l], nums[a], nums[b]])
                    a += 1
                    while a < b and nums[a] == nums[a - 1]:
                        a += 1
                elif cur < 0:
                    a += 1
                else:
                    b -= 1
            while l < len(nums) - 1 and nums[l] == nums[l + 1]:
                l +=1 
            l += 1
        return res
            
        