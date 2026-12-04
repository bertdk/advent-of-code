file = open("input.txt", "r")
barcodes = file.readlines()
barcode = "".join(map(lambda x: x.strip(), barcodes))
result = 0

for step in range(1, len(barcode.strip()) + 1):
  correctStep = True
  for offset in range(step):
    letters = set(barcode.strip()[offset::step])
    if len(letters - {"?"}) > 1:
      correctStep = False
      break
  if correctStep:
    result += step
    break
    
print(result)