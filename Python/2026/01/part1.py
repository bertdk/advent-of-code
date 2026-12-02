file = open("input.txt", "r")
lines = file.readlines()

ids = {}

for line in lines:
    id = int(line)
    
    prev = ids.get(id)
    newCount = (prev + 1 if prev != None else 1)

    ids[id] = newCount

sorted_by_values = sorted(ids.items(), key=lambda item: item[1], reverse=True)

print(sorted_by_values[0][0] * sorted_by_values[1][0] * sorted_by_values[2][0])