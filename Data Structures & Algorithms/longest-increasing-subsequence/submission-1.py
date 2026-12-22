class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        cache = {}
        def dfs(idx, prev):
            if idx >= len(nums):
                return 0
            if (idx,prev) in cache:
                return cache[(idx,prev)]
            if nums[idx] > prev:
                cache[(idx,prev)] = max(1 + dfs(idx+1, nums[idx]), dfs(idx+1,prev))
            else:
                cache[(idx,prev)] = dfs(idx+1,prev)
            
            return cache[(idx,prev)]


        return dfs(0,-float('inf'))