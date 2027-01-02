class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        pacific = set()
        atlantic = set()
        rows = len(heights)
        cols = len(heights[0])



        def flow(r, c, ocean, prevHeight):
            if r < 0 or c < 0 or r >= rows or c >= cols or heights[r][c] < prevHeight or (r, c) in ocean:
                return
            height = heights[r][c]
            ocean.add((r, c))
            flow(r + 1, c, ocean, height)
            flow(r - 1, c, ocean, height)
            flow(r, c + 1, ocean, height)
            flow(r, c - 1, ocean, height)

        for r in range(rows):
            flow(r, 0, pacific, heights[r][0])
            flow(r, cols - 1, atlantic, heights[r][cols - 1])
        for c in range(cols):
            flow(0, c, pacific, heights[0][c])
            flow(rows - 1, c, atlantic, heights[rows - 1][c])
        

        return [[r, c] for (r, c) in atlantic & pacific]







        