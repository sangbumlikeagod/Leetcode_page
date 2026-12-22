from collections import deque
class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        visited = [1000000] * (n + 1)
        adjList = [[] for i in range(n + 1)]

        for time in times:
            adjList[time[0]].append((time[1], time[2]))

        q = deque()
        q.append((k, 0))
        visited[k] = 0
        answer = 0
        while q:
            node, time = q.popleft()
            # print(node)
            for adj, t in adjList[node]:
                # print("\t", adj)
                if time + t >= visited[adj]:
                    continue
                q.append((adj, time + t))
                visited[adj] = time + t
            
        for i in range(1, n + 1):
            if visited[i] == 1000000:
                return -1
            answer = max(answer, visited[i])
        return answer
            

