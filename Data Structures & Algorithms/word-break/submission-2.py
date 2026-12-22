class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        cache = {}
        def dfs(idx):
            if idx == len(s):
                return True
            if idx in cache:
                return cache[idx]
            cache[idx] = False
            for j in range(idx, len(s)):
                if s[idx:j+1] in wordDict:
                    if dfs(j+1):
                        cache[idx] = True
                    
            
            return cache[idx]
        
        return dfs(0)