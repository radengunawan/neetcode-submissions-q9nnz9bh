class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        # closest point to origin:keep smallest, max heap
        if len(points) == k:
            return points
        
        h = [(-(x*x + y*y), x, y) for x,y in points]
        heapq.heapify(h)

        while len(h) > k:
            heapq.heappop(h)
        
        return [[x,y] for _,x,y in h]