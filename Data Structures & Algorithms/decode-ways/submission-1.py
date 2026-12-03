class Solution:
    def numDecodings(self, s: str) -> int:
        self.cache = {}
        def dfs(i):
            if i == len(s):
                return 1
            if s[i] == "0":
                return 0
            if i in self.cache:
                return self.cache[i]
            
            self.cache[i] = dfs(i+1)  #always try decoding 1 digit number
            if i < len(s) - 1:    #try decoding a 2 digit number
                if s[i] == "1" or (s[i] == "2" and int(s[i+1]) < 7):
                    self.cache[i] += dfs(i+2)
            
            return self.cache[i]
            
        res = dfs(0)
        return res

            
#generate all groupings, then process them to see if a valid grouping can be made