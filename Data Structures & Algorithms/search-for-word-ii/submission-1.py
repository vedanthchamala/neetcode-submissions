class Trie:
    def __init__(self):
        self.root = {}
    
    def insert(self, word):
        node = self.root
        for char in word:
            if char not in node:
                node[char] = {}
            node = node[char]
        node["*"] = word


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        trie = Trie()
        for word in words:
            trie.insert(word)
        res = []
        rows, cols = len(board), len(board[0])

        def dfs(r, c, node):
            if r < 0 or c < 0 or r >= rows or c >= cols or board[r][c] not in node:
                return
            char = board[r][c]
            child = node[char]
            if "*" in child:
                res.append(child["*"])
                del child["*"]
            board[r][c] = "#"
            dfs(r + 1, c, child)
            dfs(r - 1, c, child)
            dfs(r, c + 1, child)
            dfs(r, c - 1, child)
            board[r][c] = char



        for r in range(rows):
            for c in range(cols):
                if board[r][c] in trie.root:
                    dfs(r, c, trie.root)
        return res





        