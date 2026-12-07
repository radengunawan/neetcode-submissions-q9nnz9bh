class DSU:
    def __init__ (self,n):
        self.n = n
        self.numbersOfGroups = n
        self.parent = list(range(n))
        self.size = [1]*n
    
    def find(self, node):
        leader = node
        if self.parent[node] != node:
            leader = self.find(self.parent[node])
            self.parent[node] = leader
        return leader
    
    def union(self, a, b):
        root_a = self.find(a)
        root_b = self.find(b)

        if root_a == root_b:
            return False
        
        if self.size[root_a] < self.size[root_b]:
            root_a, root_b = root_b, root_a
        
        self.parent[root_b] = root_a
        self.size[root_a] += self.size[root_b]
        self.numbersOfGroups -=1
        return True


class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid or not grid[0]:
            return 0
        
        R, C = len(grid), len(grid[0])
        g = DSU(R*C)
        waters = 0

        for r in range(R):
            for c in range(C):
                if grid[r][c] != "1":
                    waters +=1
                else:
                    for dr, dc in [(1,0), (0,1)]:
                        nr, nc = r+dr, c+dc
                        if nr < R and nc < C and grid[nr][nc] == "1":
                            g.union(r*C+c, nr*C+nc)
        
        return g.numbersOfGroups - waters
        