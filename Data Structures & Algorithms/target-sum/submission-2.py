class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        res =0
        self.cache = {}
        def backtrack(i, total):
            if i == len(nums):
                if total == target:
                    return 1
                else:
                    return 0
            if (i,total) in self.cache:
                return self.cache[(i,total)]

            self.cache[(i, total)] = backtrack(i+1,total+nums[i]) + backtrack(i+1, total-nums[i])
            
            return self.cache[(i,total)]
        
        res = backtrack(0,0)
        return res
