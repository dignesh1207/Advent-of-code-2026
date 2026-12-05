with open("inputd4.txt", "r") as file:
    lines = file.read().strip()

total = 0

for code in lines:
    n = len(code)

    for p in range(1, n + 1):         
        ok = True

        for i in range(n):
            j = i + p
            while j < n:              
                if code[i] != '?' and code[j] != '?':
                    if code[i] != code[j]:
                        ok = False     
                j = j + p

        if ok:                         
            total = total + p
            print(p)
            break

print(total)