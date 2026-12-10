class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        
        def dfs(i, temp):
            if i >= len(s):
                res.append(temp[:])
                return
            
            for j in range(i, len(s)):
                if self.isPalindrome(i,j, s):
                    temp.append(s[i:j+1])
                    dfs(j+1,temp)
                    temp.pop()
        
        dfs(0,[])
        return res
            
        
    def isPalindrome(self, i,j, s):
        while i <=j:
            if s[i] != s[j]:
                return False
            i+=1
            j-=1
                
        return True
        
        
            


            
