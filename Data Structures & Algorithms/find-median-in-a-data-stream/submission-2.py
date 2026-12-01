class MedianFinder:

    def __init__(self):
        self.left = []
        self.right = []
        

    def addNum(self, num: int) -> None:
        if self.left and num > self.left[0]:
            heapq.heappush(self.right, num)
            if len(self.right) > len(self.left):
                heapq.heappush_max(self.left, heapq.heappop(self.right))
        else:
            heapq.heappush_max(self.left, num)
            if len(self.left) > len(self.right) + 1:
                heapq.heappush(self.right, heapq.heappop_max(self.left))
            
            

        

    def findMedian(self) -> float:
        l = len(self.right) + len(self.left)
        median = 0.0
        if self.right and l % 2 == 0:
            median = (self.right[0] + self.left[0]) / 2
        else:
            median = self.left[0]
        return median 

        