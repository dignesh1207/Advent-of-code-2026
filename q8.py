with open("inputd4.txt", "r") as file:
    code = file.read().replace("\n", "").strip()   # CHANGE 1: one long barcode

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
        print(p)          
        break