myfile = open("inputd11.txt", "r")
lines = myfile.read().strip().split("\n")
myfile.close()

acc = 2026

for line in lines:
    words = line.split(" ")

    run_it = True

    if len(words) == 9:
        sign = words[7]
        limit = int(words[8])
        if sign == "<":
            if acc >= limit:
                run_it = False
        if sign == ">":
            if acc <= limit:
                run_it = False

    if run_it == True:
        if words[2] == "acc":
            number = int(words[4])
            acc = acc + number
        else:
            number = int(words[2])
            acc = number - acc

print(acc)