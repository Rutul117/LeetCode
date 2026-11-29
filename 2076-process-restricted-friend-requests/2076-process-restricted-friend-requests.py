class Solution:
    def friendRequests(self, n: int, restrictions: List[List[int]], requests: List[List[int]]) -> List[bool]:
        parent = list(range(n))
        size = [1] * n
        
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        
        def union(a, b):
            ra, rb = find(a), find(b)
            if ra == rb:
                return True
            # union by size
            if size[ra] < size[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            size[ra] += size[rb]
            return True
        
        ans = []
        
        for u, v in requests:
            ru, rv = find(u), find(v)
            
            if ru == rv:
                ans.append(True)
                continue
            
            # Check all restrictions BEFORE committing union
            violate = False
            for x, y in restrictions:
                rx, ry = find(x), find(y)
                # If merging ru and rv merges these two restricted sets -> violation
                if (ru == rx and rv == ry) or (ru == ry and rv == rx):
                    violate = True
                    break
            
            if violate:
                ans.append(False)
            else:
                union(u, v)
                ans.append(True)
        
        return ans
