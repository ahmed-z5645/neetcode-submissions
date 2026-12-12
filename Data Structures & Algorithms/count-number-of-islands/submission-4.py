class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # iterate through the entire grid
        # everytime we see an island, we do a dfs
        # we add every coordinate we see to a set
        # count the number of islands we see!

        numIslands = 0
        seen = set()

        def dfs(x, y):
            directions = [(-1, 0), (0, -1), (1, 0), (0, 1)]

            for i in directions:
                dx, dy = i

                if (((x + dx) >= 0) and 
                    ((x + dx) < len(grid[0])) and
                    ((y + dy) >= 0) and
                    ((y + dy) < len(grid))):
                    if grid[y + dy][x + dx] == "1":
                        if ((x + dx), (y + dy)) not in seen:
                            seen.add(((x + dx), (y + dy)))
                            dfs(x + dx, y + dy)
            
        
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "1":
                    if (j, i) not in seen:
                        seen.add((j, i))
                        dfs(j, i)
                        numIslands += 1
        
        return numIslands