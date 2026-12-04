file = open("input.txt", "r")
grid = file.readlines()

result = 0
tree = "#"

for row in range(len(grid)):
  for col in range(len(grid)):
    if grid[row][col] == tree:
      for step in range(1, min(len(grid) - col, len(grid) - row)):
        if grid[row+step][col] == tree and grid[row][col+step] == tree and grid[row+step][col+step] == tree:
          result += 1
    
print(result)