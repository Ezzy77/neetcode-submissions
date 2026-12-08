class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows = len(grid)
        cols = len(grid[0])

        islands = 0

        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

        def dfs(r, c):
            if r >= rows or c >= cols or r < 0 or c < 0 or grid[r][c]=="0":
                return
            grid[r][c] = "0"

            # explore in four directions
            for new_r, new_c in directions:
                dfs(r + new_r, c + new_c)

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    dfs(r, c)
                    islands += 1
        return islands
