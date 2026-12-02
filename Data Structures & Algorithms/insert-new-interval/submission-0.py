class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []

        def add(start, end):
            if res and start <= res[-1][1]:
                res[-1][1] = max(end, res[-1][1])
            else:
                res.append([start, end])
        used = False
        for start, end in intervals:
            if not used and newInterval[0] <= start:
                add(newInterval[0], newInterval[1])
                used = True
            add(start, end)
        if not used:
            add(newInterval[0], newInterval[1])
        return res
            

        