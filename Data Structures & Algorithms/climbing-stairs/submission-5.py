class Solution:
    def climbStairs(self, n: int) -> int:
        self.cache = {}
        def recur(stair):
            if stair < 0:
                return 0
            elif stair == 0:
                return 1
            if stair in self.cache:
                return self.cache[stair]
            self.cache[stair] = recur(stair-1) + recur(stair-2)
            return self.cache[stair]
        
        res = recur(n)
        return res