class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        if not word1 and not word2:
            return 0
        
        if not word1:
            return len(word2)
        
        if not word2:
            return len(word1)
        
        if word1 == word2:
            return 0
        
        M, N = len(word1), len(word2)

        cache = [[None]*N for _ in range(M)]

        def dfs(i,j):
            if i == M and j ==N:
                return 0
            if i == M:
                return N-j
            if j == N:
                return M - i
            if cache[i][j] is not None:
                return cache[i][j]
            
            res = 0
            if word1[i] == word2[j]:
                res = dfs(i+1,j+1)
            else:
                replace = 1 + dfs(i+1,j+1)
                delete = 1 + dfs(i+1,j)
                insert = 1 + dfs(i,j+1) 
                res = min(replace, delete, insert)
            cache[i][j] = res
            return res


        


        return dfs(0,0)
        