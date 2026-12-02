file = open("input.txt", "r")
program = file.readlines()[0]

waypoints = "roygbv"
currentPos = "r"

result = 0

for nextWaypoint in program:
  if currentPos == nextWaypoint:
    result += len(waypoints)

  currentI = waypoints.index(currentPos)
  newI = waypoints.index(nextWaypoint)

  step = newI - currentI
  currentPos = nextWaypoint

  if step < 0:
    step += len(waypoints)

  result += step  
    
print(result)