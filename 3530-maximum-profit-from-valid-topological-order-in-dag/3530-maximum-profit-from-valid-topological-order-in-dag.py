class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        if not edges:
            return sum((i + 1) * s for i, s in enumerate(sorted(score)))
        order = sorted(range(n), key=score.__getitem__)
        pos = [0] * n
        for new, old in enumerate(order):
            pos[old] = new
        pre = [0] * n
        for u, v in edges:
            pre[pos[v]] |= 1 << pos[u]
        sc = [score[o] for o in order]
        info = {1 << i: (pre[i], sc[i]) for i in range(n)}
        bits = [(1 << i, pre[i], sc[i]) for i in range(n)]
        full = (1 << n) - 1
        cur = {0: 0}
        for k in range(1, n + 1):
            nxt = {}
            get = nxt.get
            for mask, val in cur.items():
                low = (full ^ mask) & -(full ^ mask)
                p, s = info[low]
                if p & mask == p:
                    nm = mask | low
                    nv = val + s * k
                    if get(nm, -1) < nv:
                        nxt[nm] = nv
                    continue
                for b, p, s in bits:
                    if mask & b or p & mask != p:
                        continue
                    nm = mask | b
                    nv = val + s * k
                    if get(nm, -1) < nv:
                        nxt[nm] = nv
            cur = nxt
        return cur[full]