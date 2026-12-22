class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2 != 0:
            return False
        
        total = sum(nums)
        cache = {}
        def dfs(i, val):
            if val == total / 2:
                return True
            if val > total/2 or i >= len(nums):
                return False
            if (i,val) in cache:
                return cache[(i,val)]
                
            cache[(i,val)] = dfs(i+1, val+nums[i]) or dfs(i+1,val)
            
            return cache[(i,val)]

        
        return dfs(0,0)
            