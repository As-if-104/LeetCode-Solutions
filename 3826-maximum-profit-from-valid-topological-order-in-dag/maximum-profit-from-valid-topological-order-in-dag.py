class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        # Special fast-path if there are no edges: sort scores ascending
        if not edges:
            score.sort()
            return sum(s * (i + 1) for i, s in enumerate(score))

        prereq = [0] * n
        for u, v in edges:
            prereq[v] |= (1 << u)
        
        full_mask = (1 << n) - 1
        dp = [-1] * (1 << n)
        dp[0] = 0
        
        for mask in range(full_mask):
            cur_profit = dp[mask]
            if cur_profit == -1:
                continue
            
            pos = mask.bit_count() + 1
            # Bitmask of all nodes NOT yet in mask
            rem = full_mask ^ mask
            
            while rem:
                # Extract the lowest set bit (e.g., 10110 -> 00010)
                lowbit = rem & -rem
                # Get the 0-based index of that bit
                v = lowbit.bit_length() - 1
                
                if (mask & prereq[v]) == prereq[v]:
                    nxt = mask | lowbit
                    val = cur_profit + score[v] * pos
                    if val > dp[nxt]:
                        dp[nxt] = val
                
                # Clear the lowest set bit to move to the next unvisited node
                rem ^= lowbit
                        
        return dp[full_mask]
