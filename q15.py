myfile = open("inputd10.txt", "r")
all_text = myfile.read().strip()
myfile.close()

answer = 1

for region in all_text.split("\n\n"):
    board = region.split("\n")

    robots = []
    shelters = []
    for row in range(len(board)):
        for col in range(len(board[row])):
            if board[row][col] == "@":
                robots.append((row, col))
            if board[row][col] == "S":
                shelters.append((row, col))

    robot_steps = []
    for robot in robots:
        steps = {robot: 0}
        to_visit = [robot]
        for spot in to_visit:
            row = spot[0]
            col = spot[1]
            for next_spot in [(row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1)]:
                if board[next_spot[0]][next_spot[1]] != "#" and next_spot not in steps:
                    steps[next_spot] = steps[spot] + 1
                    to_visit.append(next_spot)
        robot_steps.append(steps)

    number_of_robots = len(robots)

    reachable = []
    for r in range(number_of_robots):
        my_shelters = []
        for shelter in shelters:
            if shelter in robot_steps[r]:
                my_shelters.append(shelter)
        reachable.append(my_shelters)

    pick = []
    for i in range(number_of_robots):
        pick.append(0)

    smallest = 999999999
    done = False
    while done == False:
        all_different = True
        for a in range(number_of_robots):
            for b in range(number_of_robots):
                if a != b and reachable[a][pick[a]] == reachable[b][pick[b]]:
                    all_different = False

        if all_different:
            total = 0
            for r in range(number_of_robots):
                shelter = reachable[r][pick[r]]
                total = total + robot_steps[r][shelter]
            if total < smallest:
                smallest = total

        position = number_of_robots - 1
        while position >= 0:
            pick[position] = pick[position] + 1
            if pick[position] < len(reachable[position]):
                break
            pick[position] = 0
            position = position - 1
        if position < 0:
            done = True

    answer = answer * smallest

print(answer)