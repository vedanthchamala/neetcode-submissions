class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        endd = intervals[0][1]
        res = []
        ans = 0
        for start, end in intervals:
            if res and start < endd:
                endd = min(endd, end)
                ans += 1
            else:
                res.append([start, end])
                endd = end
        return ans
        