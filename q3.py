with open("inputd2.txt", "r") as file:
    lines = file.read().strip()

clr = ['r', 'o', 'y', 'g', 'b', 'v']

pos = 0
total = 0

for char in lines:
    while True:
        pos = pos + 1
        if pos == 6:
            pos = 0
        total = total +1
        if clr[pos] == char:
            break


print(total) 




