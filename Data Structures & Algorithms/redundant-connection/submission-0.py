class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        indegrees = [0] * (n+1)
        adj_list = defaultdict(list)

        for i,j in edges:
            adj_list[i].append(j)
            adj_list[j].append(i)
            indegrees[i]+=1
            indegrees[j]+=1
        
        q = deque()

        for i,degree in enumerate(indegrees):
            if degree == 1:
                q.append(i)
        visited = set()
       
        while q:
            idx = q.popleft()
            adjacent = adj_list[idx]
            for adj in adjacent:
                if (idx,adj) not in visited and (adj,idx) not in visited:
                    visited.add((idx,adj))
                    visited.add((adj,idx)) 
                    indegrees[idx]-=1
                    indegrees[adj]-=1
                    if indegrees[adj] == 1:
                        q.append(adj)
        res = []
        for i,j in edges:
            if (i,j) not in visited:
                res = [i,j]
        
        return res


