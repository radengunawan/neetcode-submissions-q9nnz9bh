class Solution:
    def canJump(self, nums: List[int]) -> bool:
        N = len(nums)
        cache = [None]*N

        def can_reach_from(i):
            if i == N-1:
                return True
            if cache[i] is not None:
                return cache[i]

            end = min(i + nums[i], N-1)

            for j in range(i+1, end+1):
                if can_reach_from(j):
                    cache[j] = True
                    return True
            
            cache[i] = False
            return False

        return can_reach_from(0)

        