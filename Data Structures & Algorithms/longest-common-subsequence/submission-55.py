class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        
        M, N = len(text1), len(text2)

        cache = [[None]* N for _ in range(M)]


        def LCS(i,j):
            if i == M or j == N:
                return 0
            if cache[i][j] is not None:
                return cache[i][j]
            
            res = 0
            if text1[i] == text2[j]:
                res = 1 + LCS(i+1,j+1)
            else:
                res = max(LCS(i+1,j), LCS(i,j+1))
            cache[i][j] = res
            return res
        
        return LCS(0,0)