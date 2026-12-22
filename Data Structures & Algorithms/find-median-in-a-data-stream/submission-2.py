# from heapq import heappush, heappop, heappushpop

class MedianFinder:
    def __init__(self):
        self.lo = []  # max-heap (negated): lower half
        self.hi = []  # min-heap: upper half

    def addNum(self, num):
        # pass through lo, and send lo's largest to hi
        heapq.heappush(self.hi, -heapq.heappushpop(self.lo, -num))
        # keep lo equal in size to hi, or one larger
        if len(self.hi) > len(self.lo):
            heapq.heappush(self.lo, -heapq.heappop(self.hi))

    def findMedian(self):
        if len(self.lo) > len(self.hi):
            return -self.lo[0]
        return (-self.lo[0] + self.hi[0]) / 2