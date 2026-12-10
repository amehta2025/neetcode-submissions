class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        self.res = []
        def dfs(index, curr):
            if sum(curr) == target:
                self.res.append(curr[:])
                return
            elif sum(curr) > target or index >= len(candidates):
                return
            
            curr.append(candidates[index])
            dfs(index+1,curr)
            curr.pop()
            while (index < len(candidates) - 1 and candidates[index] == candidates[index+1]):
                index+=1 
                #1,1,1,3,4,5
            dfs(index+1,curr)
        
        dfs(0,[])
        return self.res


    #1,1,2,3,4