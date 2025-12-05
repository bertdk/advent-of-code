import path from "path";
import fs from "fs";

function main() {
  const filePath = path.join(__dirname, "input.txt");

  const file = fs.readFileSync(filePath);
  const [rangesRaw, ingredients] = file.toString().split("\n\n");
  const ranges = rangesRaw
    .split("\n")
    .map((range) => range.split("-").map(Number));

  const result = ingredients
    .split("\n")
    .map(Number)
    .reduce((count, ing) => {
      const found = ranges.find((range) => range[0] <= ing && range[1] >= ing);
      if (found) {
        console.log(`Ing ${ing} found in range ${found}`);
        return count + 1;
      } else {
        console.log(`Ing ${ing} not fresh`);
      }
      return count;
    }, 0);

  console.log(result);
}

main();
