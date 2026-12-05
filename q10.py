# import sys
# sys.setrecursionlimit(20000)     

with open("inputd5.txt", "r") as file:
    buttons = file.read().split()

def press(value, button):
    b = button[1:-1]                   

    if b == "oct":
        new = int(format(value, 'o'))
    elif b == "bksp":
        new = value // 10
    elif b[0] == '*':
        new = value * int(b[1:])
    elif b[0] == '/':
        new = value // int(b[1:])
    elif "->" in b:
        parts = b.split("->")
        new = int(str(value).replace(parts[0], parts[1]))
    elif value == 0:
        new = int(b)
    else:
        new = int(str(value) + b)

    if new > 9999:                     
        return value
    return new


# found = []


# ##Slowwwwwwwwwwwwwww
# for v in found:
#     for b in buttons:
#         n = press(v, b)
#         if n not in found:
#             found.append(n)

seen = [False] * 10000                
found = [] 

def dfs(v):
    if v in found:
        return
    found.append(v)
    for b in buttons:
        dfs(press(v, b))    
dfs(0)

print(sum(found))


