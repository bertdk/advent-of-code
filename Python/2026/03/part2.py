file = open("input.txt", "r")
# ........ ........ ........ ........
# ....#..2 ....#... ....#... ....#...
# ........ .......2 ........ ........
# ........ ........ .......2 ........
# ....1..3 ...1.... ..1..... .......2
# ........ ......3. ........ ........
# ........ ........ .....3.. ........
# ........ ........ ........ ........
grid = file.readlines()

result = 0
tree = "#"

for row in range(len(grid)):
  for col in range(len(grid)):
    if grid[row][col] == tree:
      for step in range(1, min(len(grid) - col, len(grid) - row)):
        for rotation in range(len(grid)):
          if col - rotation < 0:
            continue
          if row+step+rotation >= len(grid):
            continue
          corner1 = grid[row+step][col-rotation]
          corner2 = grid[row+rotation][col+step]
          corner3 = grid[row+step+rotation][col+step-rotation]
          if corner1 == tree and corner2 == tree and corner3 == tree:
            result += 1
    
print(result)