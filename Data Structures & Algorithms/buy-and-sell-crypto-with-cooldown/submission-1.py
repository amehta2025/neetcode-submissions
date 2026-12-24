class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        cache = {}
        def dfs(idx, bought):
            if idx >= len(prices):
                return 0
            if idx == len(prices) -1:
                if not bought[0]:
                    return 0
                else:
                    return prices[idx] - bought[1]
            if (idx,bought) in cache:
                return cache[(idx,bought)]
            
            cache[(idx,bought)] = -float('inf')
            if not bought[0]:
                cache[(idx,bought)] = max(dfs(idx+1, (True, prices[idx])), dfs(idx+1, (False,0)))
            else:
                cache[(idx,bought)] = max(prices[idx] - bought[1] + dfs(idx+2, (False,0)), dfs(idx+1,bought))
            
            return cache[(idx,bought)]

        return dfs(0,(False,0))