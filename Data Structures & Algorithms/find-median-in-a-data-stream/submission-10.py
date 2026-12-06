class MedianFinder:

    def __init__(self):
        self.left = []
        self.right = []

    def addNum(self, num: int) -> None:
        if self.right and num > self.right[0]:
            heapq.heappush(self.right, num)
            if len(self.right) > len(self.left):
                heapq.heappush_max(self.left, heapq.heappop(self.right))
        else:
            heapq.heappush_max(self.left, num)
            if len(self.left) > len(self.right) + 1:
                heapq.heappush(self.right, heapq.heappop_max(self.left))
                

    def findMedian(self) -> float:
        if (len(self.right) + len(self.left)) % 2 == 0:
            return (self.left[0] + self.right[0]) / 2
        else:
            return self.left[0]
        
        