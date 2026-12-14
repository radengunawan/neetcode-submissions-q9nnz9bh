class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        if len(stones) == 1:
            return stones[0]

        h = [-s for s in stones]
        heapq.heapify(h)

        while len(h) > 1:
            a = -heapq.heappop(h)
            b = -heapq.heappop(h)
            c = a - b
            if c > 0:
                heapq.heappush(h, -c)
        
        return -h[0] if h else 0
        