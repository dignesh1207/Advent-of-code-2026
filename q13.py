file = open("inputd8.txt", "r")
lines = file.read().strip().split("\n")
file.close()

seed = lines[0].split(": ")[1]
start = int(lines[1].split(": ")[1])
length = int(lines[2].split(": ")[1])

s = seed
n = 1

while len(s) < start - 1 + length:
    first = n - 1
    last = n - 1 + n - 1
    i = last
    while i >= first:
        s = s + s[i]
        i = i - 1
    n = n + 1

password = ""
i = start - 1
while i < start - 1 + length:
    password = password + s[i]
    i = i + 1

print(password)