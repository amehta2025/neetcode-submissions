class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [float('inf')] * (amount+1)
        dp[0] = 0    #takes 0 coins to get 0
        
        for i in range(1, len(dp)):
            for c in coins:
                if i - c >= 0:
                    dp[i] = min(dp[i], 1+dp[i-c])  #1 accounts for the coin we just chose
        
        return dp[-1] if dp[-1] != float('inf') else -1
