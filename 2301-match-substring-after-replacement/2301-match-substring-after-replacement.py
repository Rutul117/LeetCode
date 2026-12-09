class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        ok = {}
        for a, b in mappings:
            ok.setdefault(a, set()).add(b)
        m = len(sub)
        for i in range(len(s) - m + 1):
            for j in range(m):
                x, y = sub[j], s[i + j]
                if x != y and y not in ok.get(x, ()):
                    break
            else:
                return True
        return False