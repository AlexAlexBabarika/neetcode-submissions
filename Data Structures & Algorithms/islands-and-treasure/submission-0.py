from collections import deque

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        INF = 2^31 - 1
        m = len(grid)
        n = len(grid[0])

        dirs = ((-1, 0), (1, 0), (0, 1), (0, -1))
        lock_map = [[False] * n for _ in range(m)]

        chest_pos = []
        for y in range(m):
            for x in range(n):
                if grid[y][x] == 0:
                    chest_pos.append(((y, x), 0))

        for chest in chest_pos:
            lock_map[chest[0][0]][chest[0][1]] = True

        queue = deque(chest_pos)

        while queue:
            # print(queue)
            curr_pos, curr_dist = queue.popleft()

            for dir in dirs:
                new_pos = (curr_pos[0] + dir[0], curr_pos[1] + dir[1])
                # print(new_pos)

                if not (0 <= new_pos[0] < m) or (not (0 <= new_pos[1] < n)): continue
                if grid[new_pos[0]][new_pos[1]] == -1: continue
                if lock_map[new_pos[0]][new_pos[1]]: continue

                grid[new_pos[0]][new_pos[1]] = curr_dist + 1
                lock_map[new_pos[0]][new_pos[1]] = True

                queue.append((new_pos, curr_dist + 1))