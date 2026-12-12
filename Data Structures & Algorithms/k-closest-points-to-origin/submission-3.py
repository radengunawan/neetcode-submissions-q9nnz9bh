class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        h = []

        for x,y in points:
            heapq.heappush(h,[-(x*x+y*y), [x,y]])
            if len(h) > k:
                heapq.heappop(h)
        
        return [b for _,b in h]