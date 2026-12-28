class Solution:
    def rob(self, nums: List[int]) -> int:

        return max(max(self.dp(nums[1:]), self.dp(nums[:-1])), nums[0])

    
    def dp(self, houses):
        rob1, rob2 = 0, 0 
        for house in houses:
            temp = rob2
            rob2 = max(house + rob1, rob2)
            rob1 = temp
        return rob2

        