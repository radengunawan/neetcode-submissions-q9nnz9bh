class DSU:
    def __init__ (self,N):
        self.parent = list(range(N))
        self.size = [1]*N
    
    def find(self, node):
        if self.parent[node] != node:
            self.parent[node] = self.find(self.parent[node])
        return self.parent[node]
    
    def union(self, a, b):
        root_a = self.find(a)
        root_b = self.find(b)

        if root_a == root_b:
            return False
        
        self.parent[root_b] = root_a
        self.size[root_a] += self.size[root_b]
        return True

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid or not grid[0]:
            return 0
        
        R, C = len(grid), len(grid[0])
        islands = 0
        g = DSU(R*C)

        for r in range(R):
            for c in range(C):
                if grid[r][c] == "1":
                    islands +=1
                    for dr, dc in [(1,0), (0,1)]:
                        nr, nc = r+dr, c+dc
                        if nr < R and nc < C and grid[nr][nc]=="1":
                            if g.union(r*C+c, nr*C+nc):
                                islands -=1
        
        return islands



        