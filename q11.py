with open("inputd6.txt", "r") as file:
    lines = file.read().strip().split("\n")

neighbors = {}
for line in lines:
    parts = line.split("-")        
    a = parts[0]
    for b in parts[1].split(","):   
        if a not in neighbors:
            neighbors[a] = []
        if b not in neighbors:
            neighbors[b] = []
        neighbors[a].append(b)     
        neighbors[b].append(a)         

# peel the onion
remaining = set(neighbors.keys())

while len(remaining) > 1:
    keep = set()
    for light in remaining:
        count = 0
        for nb in neighbors[light]:
            if nb in remaining:        
                count = count + 1
        if count == 4:
            keep.add(light)
    remaining = keep

print(remaining)