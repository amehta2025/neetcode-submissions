class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj_list = defaultdict(list)
        visited = set()

        for u,v,t in times:
            adj_list[u].append([v,t])
        
        minHeap = []
        heapq.heappush(minHeap, (0,k))
        costs = []

        #the idea is if you come across a node again, skip it because the minHeap guarantees that it will be the slower path
        while minHeap:
            cost, node = heapq.heappop(minHeap)
            if node in visited:
                continue
            visited.add(node)
            costs.append(cost)
            for dest,time in adj_list[node]:
                t = time +cost
                if dest not in visited:
                    heapq.heappush(minHeap, (t,dest))

        res = max(costs)
        if len(visited) != n:
            return -1
        return res
        
