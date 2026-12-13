class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Recognize: top k frequent: keep "best" large k by count. Min heap w size k
        # analyze: counting is O(n); then up to u pushes

        counts = Counter(nums)
        h = []
        for value, count in counts.items():
            heapq.heappush(h,(count,value))
            if len(h) > k:
                heapq.heappop(h)

        return [value for count, value in h]
        