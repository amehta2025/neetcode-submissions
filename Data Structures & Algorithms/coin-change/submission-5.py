class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        cache = {}
        def dfs(remaining):
            if remaining == 0:
                return 0
            if remaining < 0:
                return float('inf')
            if remaining in cache:
                return cache[remaining]
            cache[remaining] = float('inf')
            for i, val in enumerate(coins):
                if remaining - val >= 0:
                    cache[remaining] = min(1+dfs(remaining-val), cache[remaining])
                
            return cache[remaining]
        

        res = dfs(amount)
        if res == float('inf'):
            return -1
        return res
