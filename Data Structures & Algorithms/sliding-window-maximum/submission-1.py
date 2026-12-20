class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q = collections.deque()
        res = []
        l = r = 0
        while r < len(nums):
            while q and nums[r] > nums[q[-1]]:
                q.pop()
            q.append(r)
            if (r - q[0] + 1) > k:
                q.popleft()
            if (r + 1) >= k:
                res.append(nums[q[0]])
            r += 1
        return res






        