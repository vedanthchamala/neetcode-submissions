class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        endd = intervals[0][1]
        ans = 0
        for start, end in intervals[1:]:
            if start < endd:
                endd = min(endd, end)
                ans += 1
            else:
                endd = end
        return ans
        