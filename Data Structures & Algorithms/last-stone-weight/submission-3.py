class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        if len(stones) == 1:
            return stones[0]

        heap_max = [-v for v in stones]
        heapq.heapify(heap_max)

        while len(heap_max) > 1:
            y = -heapq.heappop(heap_max)
            x = -heapq.heappop(heap_max)
            z = y - x
            if z > 0:
                heapq.heappush(heap_max, -z)

        return -heap_max[0] if heap_max else 0


        