file = open("inputd7.txt", "r")
lines = file.read().strip().split("\n")
file.close()

info = {}
for line in lines:
    words = line.split(" ")
    info[words[0]] = words

done = {}

def dfs(name):
    if name in done:
        return done[name]

    words = info[name]

    if words[2] == "at":
        nums = words[3].split(",")
        x = int(nums[0])
        y = int(nums[1])

    elif words[2] == "between":
        first = dfs(words[3])
        second = dfs(words[5])
        x = (first[0] + second[0]) / 2
        y = (first[1] + second[1]) / 2

    else:
        nums = words[2].split(",")
        start = dfs(words[4])
        x = start[0] + int(nums[0])
        y = start[1] + int(nums[1])

    done[name] = [x, y]
    return [x, y]

answer = dfs("SHOVEL")
print(str(int(answer[0])) + "," + str(int(answer[1])))