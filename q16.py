# Key idea: just simulate it.

# Keep one number, acc, starting at 2026. Go through the lines once, top to bottom:

# Check the condition (if there is one). If it's false, skip the line.
# Otherwise apply the line, either acc + X or X - acc.

# Whatever acc holds at the end is the answer.

# There's no searching, no recursion and no clever math. It's like following a recipe step by step. The only real work is reading each line correctly: which instruction it is, what number it uses, and whether it has an if.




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