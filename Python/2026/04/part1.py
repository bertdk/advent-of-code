file = open("input.txt", "r")
barcodes = file.readlines()

result = 0

for barcode in barcodes:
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