class MedianFinder:

    def __init__(self):
        self.left = []
        self.right = []

    def addNum(self, num: int) -> None:
        if not self.right or num <= self.right[0]:
            heapq.heappush_max(self.left, num)
            if len(self.left) > len(self.right) + 1:
                heapq.heappush(self.right, heapq.heappop_max(self.left))
        else:
            heapq.heappush(self.right, num)
            if len(self.right) > len(self.left):
                heapq.heappush_max(self.left, heapq.heappop(self.right))
        

    def findMedian(self) -> float:
        if len(self.right) == len(self.left):
            return (self.right[0] + self.left[0]) / 2
        else:
            return self.left[0]
        
        