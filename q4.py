with open("inputd2.txt", "r") as file:
    lines = file.read().strip()

clr = ['r', 'o', 'y', 'g', 'b', 'v']


order = ['r', 'v', 'b', 'g', 'y', 'o']
new_program = ""

for c in order:
    for char in lines:
        if char == c:
            new_program = new_program + char


pos = 0
total = 0

for char in new_program:
    while True:
        pos = pos + 1
        if pos == 6:
            pos = 0
        total = total + 1
        if clr[pos] == char:
            break

print(total)