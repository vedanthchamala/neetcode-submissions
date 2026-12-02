class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])
        found = False

        def dfs(r, c, i):
            if r < 0 or c < 0 or r >= rows or c >= cols or board[r][c] != word[i]:
                return
            if i == len(word) - 1:
                return True
            char = board[r][c]
            board[r][c] = "#"
            found = dfs(r + 1, c, i + 1) or dfs(r - 1, c, i + 1) or dfs(r, c + 1, i + 1) or dfs(r, c - 1, i + 1)
            board[r][c] = char
            return found

        for r in range(rows):
            for c in range(cols):
                if board[r][c] == word[0]:
                    if dfs(r, c, 0) == True:
                        return True
                    else:
                        continue
        return False
                






        
        