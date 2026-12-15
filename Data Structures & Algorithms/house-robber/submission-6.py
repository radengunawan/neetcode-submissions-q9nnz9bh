class Solution:
    def rob(self, nums: List[int]) -> int:

        N = len(nums)
        cache = [None]*N

        def dfs(i):
            if i >= N:
                return 0
            if cache[i] is not None:
                return cache[i]
            
            cache[i] = max(dfs(i+1), nums[i] + dfs(i+2))
             
            return cache[i]

        return dfs(0)