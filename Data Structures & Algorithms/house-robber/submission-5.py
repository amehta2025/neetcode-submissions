class Solution:
    def rob(self, nums: List[int]) -> int:
        res = 0
        self.cache = {}
        def dfs(i):
            if i >= len(nums):
                return 0
            if i in self.cache:
                return self.cache[i]

            self.cache[i] = max(dfs(i+1), nums[i] + dfs(i+2))

            return self.cache[i]
        
        res = dfs(0)
        return res
            
            