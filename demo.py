"""Synthetic grayscale inspection baseline. Python 3.10+."""
from statistics import median
from random import Random


def surface(seed, light, defect=False):
    rng = Random(seed)
    pixels = [[light + rng.randint(-5, 5) for _ in range(32)] for _ in range(32)]
    if defect:
        for y in range(10, 14):
            for x in range(6, 9):
                pixels[y][x] -= 35
    return pixels


def detect(image, threshold=20):
    baseline = median(value for row in image for value in row)
    return {(x, y) for y, row in enumerate(image)
            for x, value in enumerate(row) if baseline - value > threshold}


if __name__ == "__main__":
    for level in (90, 160):
        for defect in (False, True):
            print(level, defect, len(detect(surface(42, level, defect))))
