file = open("input.txt", "r")
program = file.readlines()[0]

waypointCount = {}

for nextWaypoint in program:
  prev = waypointCount.get(nextWaypoint)
  waypointCount[nextWaypoint] = 1 if prev == None else 1 + prev

currentPos = 0
waypoints = "roygbv"
path = "rvbgyo"

result = 0

for waypoint in path:
  count = waypointCount.get(waypoint)
  if count == None:
    continue

  newPos = waypoints.index(waypoint)
  firstDistance = newPos - currentPos
  if firstDistance <= 0:
    firstDistance += len(waypoints)
  currentPos = newPos

  result += firstDistance + ((count - 1) * len(waypoints))
    
print(result)