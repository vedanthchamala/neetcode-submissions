class Solution:
    def solve(self, board: List[List[str]]) -> None:
        rows = len(board)
        cols = len(board[0])
        def getSafe(r, c):
            if r < 0 or c < 0 or r >= rows or c >= cols or board[r][c] != 'O' or board[r][c] == '#':
                return
            board[r][c] = '#'
            getSafe(r + 1, c)
            getSafe(r - 1, c)
            getSafe(r, c + 1)
            getSafe(r, c - 1)
        for r in range(rows):
            getSafe(r, 0)
            getSafe(r, cols - 1)
        for c in range(cols):
            getSafe(0, c)
            getSafe(rows - 1, c)
        
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == 'O':
                    board[r][c] = 'X'
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == '#':
                    board[r][c] = 'O'
        
        