import path from "path";
import fs from "fs";

enum Overlap {
  INSIDE,
  OUTSIDE,
  LEFT,
  RIGHT,
  NONE,
}

const rangeOverlap = (first: number[], second: number[]): Overlap => {
  if (second[0] >= first[0] && second[0] <= first[1] && second[1] > first[1]) {
    return Overlap.RIGHT;
  }

  if (second[0] < first[0] && second[1] >= first[0] && second[1] <= first[1]) {
    return Overlap.LEFT;
  }

  if (first[0] <= second[0] && first[1] >= second[1]) {
    return Overlap.INSIDE;
  }

  if (first[0] > second[0] && first[1] < second[1]) {
    return Overlap.OUTSIDE;
  }

  return Overlap.NONE;
};

function main() {
  const filePath = path.join(__dirname, "input.txt");

  const file = fs.readFileSync(filePath);

  const mergeRanges = (ranges: number[][]) => {
    return ranges.reduce<number[][]>((newRanges, [min, max]) => {
      const rangesToAdjust = newRanges.map((range, i) => ({
        range,
        i,
        overlap: rangeOverlap(range, [min, max]),
      }));
      if (rangesToAdjust.every((a) => a.overlap === Overlap.NONE)) {
        return [...newRanges, [min, max]];
      }
      if (
        rangesToAdjust.some((x) => x.overlap === Overlap.OUTSIDE) ||
        rangesToAdjust.some((x) => x.overlap === Overlap.LEFT)
      ) {
        console.warn(`Sort failed for ${[min, max]}`);
      }
      rangesToAdjust
        .filter((x) => x.overlap === Overlap.RIGHT)
        .forEach((x) => {
          newRanges[x.i][1] = max;
        });
      return newRanges;
    }, []);
  };

  let ranges = file
    .toString()
    .split("\n\n")[0]
    .split("\n")
    .map((range) => range.split("-").map(Number))
    .sort((a, b) => a[0] - b[0]);

  ranges = mergeRanges(ranges);

  const result = ranges.reduce(
    (count, [min, max]) => count + (max - min) + 1,
    0
  );

  console.log(result);
}

main();
