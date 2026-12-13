class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # Recognize: repeeatedly take the 2 largest. Crash. Repush
        # Analyze: Each round pop 2 times + 1 push: n rounds * log n
        h_neg = [-s for s in stones]
        heapq.heapify(h_neg)
        while len(h_neg) > 1:
            a = -heapq.heappop(h_neg)
            b = -heapq.heappop(h_neg)
            c = a - b
            if c > 0:
                heapq.heappush(h_neg,-c)
        
        return -h_neg[0] if h_neg else 0
        