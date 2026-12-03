class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        self.cache = {}
        def recurse(i):
            if i == len(s):
                return True
            if i in self.cache:
                return self.cache[i]
            result = False
            for j in range(i, len(s)):  #the key is, it doesn't stop when reaching a word
                if s[i:j+1] in wordDict:
                    result = result or recurse(j+1)
                    
            self.cache[i] = result
            return self.cache[i]
        
        return recurse(0)
            


#appleno   [app, apple, no]