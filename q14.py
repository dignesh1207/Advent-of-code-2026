myfile = open("inputd9.txt", "r")
board = myfile.read().strip().split("\n")
myfile.close()

# board = """F-7
# |#|
# L-J""".split("\n")


height = len(board)
width = len(board[0])

# print(board)

def goes_up(shape):
    return shape == "|" or shape == "L" or shape == "J"

def goes_down(shape):
    return shape == "|" or shape == "F" or shape == "7"

def goes_left(shape):
    return shape == "-" or shape == "7" or shape == "J"

def goes_right(shape):
    return shape == "-" or shape == "F" or shape == "L"

def goes(shape, direction):
    if direction == "up":
        return goes_up(shape)
    if direction == "down":
        return goes_down(shape)
    if direction == "left":
        return goes_left(shape)
    return goes_right(shape)

def other_side(direction):
    if direction == "up":
        return "down"
    if direction == "down":
        return "up"
    if direction == "left":
        return "right"
    return "left"

possible = []
for row in range(height):
    line = []
    for col in range(width):
        tile = board[row][col]
        if tile == "#":
            line.append([])
        elif tile == ".":
            line.append(["|", "-", "F", "7", "L", "J"])
        else:
            line.append([tile])
    possible.append(line)

def neighbour(row, col, direction):
    if direction == "up":
        row = row - 1
    if direction == "down":
        row = row + 1
    if direction == "left":
        col = col - 1
    if direction == "right":
        col = col + 1
    if row < 0 or row >= height or col < 0 or col >= width:
        return []
    return possible[row][col]

something_changed = True
while something_changed:
    something_changed = False
    for row in range(height):
        for col in range(width):
            if len(possible[row][col]) == 0:
                continue
            for direction in ["up", "down", "left", "right"]:
                next_to_me = neighbour(row, col, direction)

                it_can_connect = False
                it_can_not_connect = False
                if len(next_to_me) == 0:
                    it_can_not_connect = True
                for shape in next_to_me:
                    if goes(shape, other_side(direction)):
                        it_can_connect = True
                    else:
                        it_can_not_connect = True

                still_ok = []
                for shape in possible[row][col]:
                    if goes(shape, direction):
                        if it_can_connect:
                            still_ok.append(shape)
                    else:
                        if it_can_not_connect:
                            still_ok.append(shape)

                if len(still_ok) < len(possible[row][col]):
                    possible[row][col] = still_ok
                    something_changed = True

def price(shape):
    if shape == "|":
        return 2
    if shape == "-":
        return 3
    if shape == "F":
        return 5
    if shape == "7":
        return 7
    if shape == "L":
        return 11
    return 13

total = 0
for row in range(height):
    for col in range(width):
        if len(possible[row][col]) == 1:
            shape = possible[row][col][0]
            factor = 1 + row + 1000 * col
            total = total + price(shape) * factor

print(total)