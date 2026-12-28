class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n
        first, second = 1, 2
        for i in range(2, n):
            temp = second
            second = first + second
            first = temp
        return second



            


        