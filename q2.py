with open("input.txt", "r") as file:
    lines = file.readlines()



counts = {}

# Go through each line one by one
for element in lines:
    element = element.strip()  # remove the newline "\n" at the end

    if element in counts:
        counts[element] = counts[element] + 1   
    else:
        counts[element] = 1                     



lowest = 1000   # start BIG for min (start small for max)
for element, count in counts.items():
    lowest = min(lowest, count)   # bigger stays 



answer = 1      # start at 1 
found = 0    #elements found so far   
level = lowest

while found < 3:
    for element, count in counts.items():
        if count == level and found < 3:
            answer = answer * int(element)   # multiply it in right away
            found = found + 1
            print(element, "seen", count, "times")
    level = level + 1   # go UP for least common

print("Answer:", answer)
