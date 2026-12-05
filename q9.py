with open("inputd5.txt", "r") as file:
    buttons = file.read().split()

    print(buttons)


def press(value, button):
    b = button[1:-1]  
    #print(b)                  

    if b == "oct":
        return int(format(value, 'o'))  
    if b == "bksp":
        return value // 10
    if b[0] == '*':
        return value * int(b[1:])
    if b[0] == '/':
        return value // int(b[1:])
    if "->" in b:
        parts = b.split("->")
        return int(str(value).replace(parts[0], parts[1]))

    
    if value == 0:
        return int(b)
    return int(str(value) + b)


found = [0]                           

for btn1 in buttons:                    
    val1 = press(0, btn1) 
    if val1 not in found:
        found.append(val1)

    for btn2 in buttons:                  
        val2 = press(val1, btn2)
        if val2 not in found:
            found.append(val2)

        for btn3 in buttons:              
            val3 = press(val2, btn3)
            if val3 not in found:
                found.append(val3)

                #print(sum(found))

print(sum(found))