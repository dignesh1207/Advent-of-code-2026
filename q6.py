with open("inputd3.txt", "r") as file:
    grid = file.read().strip().split("\n")

rows = len(grid)
cols = len(grid[0])
size = max(rows, cols)
count = 0

for r in range(rows):
    for c in range(cols):
        if grid[r][c] == '#':                      # corner 1
            for a in range(1, size):               # columns right
                for b in range(0, size):           # rows down
                    if r + a + b < rows and c + a < cols and c - b >= 0:   # fits on map?
                        if grid[r + b][c + a] == '#':                  # corner 2
                            if grid[r + a + b][c + a - b] == '#':      # corner 3
                                if grid[r + a][c - b] == '#':          # corner 4
                                    count = count + 1

print(count)