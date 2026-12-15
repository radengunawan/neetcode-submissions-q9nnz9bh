class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # Recognize: k-th largest. Keep "best" larger k, min-heap size k, evict smallest
        # Analyze: n pushes, each cost log k -> time O(n log k), space O(k)
        h = []
        for num in nums:
            heapq.heappush(h, num)
            if len(h) > k:
                heapq.heappop(h)
        
        return h[0]

