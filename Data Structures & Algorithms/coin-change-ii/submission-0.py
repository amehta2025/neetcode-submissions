class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        cache = {}
        def dfs(idx, total):
            if total == amount:
                return 1
            if idx >= len(coins) or total > amount:
                return 0
            if (idx,total) in cache:
                return cache[(idx,total)]

            
            cache[(idx,total)] = dfs(idx, total+coins[idx]) + dfs(idx+1,total)

            return cache[(idx, total)]
        
        return dfs(0,0)