class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        grid = [[0] * m] * n
        for c in range(m):
            grid[0][c] = 1
        for r in range(n):
            grid[r][0] = 1

        for i in range(1, n):
            for j in range(1, m):
                grid[i][j] = grid[i][j - 1] + grid[i - 1][j]
        return grid[n - 1][m - 1]

        