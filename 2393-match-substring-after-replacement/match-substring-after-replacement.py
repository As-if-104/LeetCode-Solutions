class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n, m = len(s), len(sub)

        reachable = defaultdict(set)
        for old, new in mappings:
            reachable[old].add(new)
        
        for start in range(n - m + 1):
            ok = True
            for j in range(m):
                ch_sub = sub[j]
                ch_s = s[start + j]

                if ch_sub != ch_s and ch_s not in reachable[ch_sub]:
                    ok = False
                    break
            if ok:
                return True
        
        return False