class KthLargest:
    # Recognize: stream + kth largest: min-heap of size k
    # Analyze: each add is one push and at most one pop -> O(log k)

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.h = []
        for num in nums:
            heapq.heappush(self.h,num)
            if len(self.h) > self.k:
                heapq.heappop(self.h)
        
    def add(self, val: int) -> int:
        heapq.heappush(self.h, val)
        if len(self.h) > self.k:
            heapq.heappop(self.h)
        return self.h[0]
        
        