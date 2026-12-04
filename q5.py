with open("inputd3.txt", "r") as file:
    grid = file.read().strip().split("\n")

rows = len(grid)
cols = len(grid[0])
count = 0

for r in range(rows):
    for c in range(cols):
        if grid[r][c] == '#':          # top-left corner is a tree
            s = 1
            while r + s < rows and c + s < cols:    # square fits on map
                if grid[r][c + s] == '#':           # top-right
                    if grid[r + s][c] == '#':       # bottom-left
                        if grid[r + s][c + s] == '#':   # bottom-right
                            count = count + 1
                s = s + 1

print(count)