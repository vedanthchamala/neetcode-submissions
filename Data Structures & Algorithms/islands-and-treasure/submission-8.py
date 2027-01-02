class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows = len(grid)
        cols = len(grid[0])
        visit = set()
        INF = 2147483647
        queue = collections.deque()
        def bfs(r, c):
            if r < 0 or c < 0 or r >= rows or c >= cols or (r, c) in visit or grid[r][c] != INF:
                return
            queue.append([r, c])
            visit.add((r, c))


        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    queue.append([r, c])
                    visit.add((r, c))
        dist = 0
        while queue:
            for _ in range(len(queue)):
                row, col = queue.popleft()
                grid[row][col] = dist
                bfs(row + 1, col)
                bfs(row - 1, col)
                bfs(row, col + 1)
                bfs(row, col - 1)
            dist += 1
        


                



        