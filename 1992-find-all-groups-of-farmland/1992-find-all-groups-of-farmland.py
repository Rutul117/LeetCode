class Solution(object):
    def findFarmland(self, land):
        """
        :type land: List[List[int]]
        :rtype: List[List[int]]
        """
        def dfs(r, c):
            if r < 0 or r >= m or c < 0 or c >= n or land[r][c] == 0:
                return
            # Mark the current cell as visited
            land[r][c] = 0
            # Update boundaries
            farmland[0] = min(farmland[0], r)
            farmland[1] = min(farmland[1], c)
            farmland[2] = max(farmland[2], r)
            farmland[3] = max(farmland[3], c)
            # Explore neighbors
            dfs(r+1, c)
            dfs(r-1, c)
            dfs(r, c+1)
            dfs(r, c-1)
            
        m, n = len(land), len(land[0])
        result = []
        
        for i in range(m):
            for j in range(n):
                if land[i][j] == 1:
                    farmland = [i, j, i, j]  # [r1, c1, r2, c2]
                    dfs(i, j)
                    result.append(farmland)
        
        return result
