class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        self.cache = {}
        def dfs(a):
            if a == 0:
                return 0
            if a in self.cache:
                return self.cache[a]
            self.cache[a] = float('inf')
            for c in coins:
                if a - c >=0:
                    self.cache[a] = min(self.cache[a], 1+dfs(a-c))
            
            return self.cache[a]
        
        res = dfs(amount)
        if res == float('inf'):
            return -1
        return res