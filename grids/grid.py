def griddfs(grid):
    rows = len(grid)
    cols = len(grid[0])
    visited = set()
    explored = []
    def dfs(r,c):
        # boundaries
        if (r >= rows or 
            r < 0 or 
            c >= cols or
            c < 0 or 
            grid[r][c] == " " or 
            grid[r][c] == "2"):
            return False
        if grid[r][c] == "2":
            # stop
            return True
        
        visited.add((r,c))

        explored.append(grid[r][c])
        # each explored we mark it visited
        # directins
        
        directions = [(1,0),(-1,0),(0,-1),(0,1)]
        # explore 4 direction
        for dr,dc in directions:
            if (r+dr,c+dc) not in visited:
                print(grid[r+dr][c+dc])
                if dfs(r + dr,c+dc):
                    return True
        return  
    for r in range(rows):
        for c in range(cols):
            return dfs(r, c)
    return explored

# inefficient to search
board = [
    ["#","#","#","#"],
    ["#"," "," ","#"],
    ["#"," ","#","#"],
    ["#"," "," ","2"]
]

print(griddfs(board))