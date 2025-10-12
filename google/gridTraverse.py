def gridTraverse(grid):
    #  m x m dimensions
    rows = len(grid)
    cols = len(grid[0])

    visited = [False] * rows
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1 and not visited[r]:
                dfs(grid[r][c])
    
    def dfs(node):
        # base case
        if node:
            pass


matrix = [
    [1, 0, 1, 0],
    [1, 1, 0, 1],
    [0, 1, 1, 0],
    [1, 0, 1, 1]
]
