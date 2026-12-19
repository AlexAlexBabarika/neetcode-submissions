import heapq

class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        # min spanning tree prim?

        n = len(points)
        heap = [(0, 0)]
        total = 0
        visited = set()

        while len(visited) < n:
            cost, idx = heapq.heappop(heap)
            if idx in visited: continue
            total += cost
            visited.add(idx)

            x1, y1 = points[idx]
            for j in range(n):
                if j in visited: continue

                x2, y2 = points[j]
                dist = abs(x1 - x2) + abs(y1 - y2)
                heapq.heappush(heap, (dist, j))

        return total

                
        