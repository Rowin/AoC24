import numpy as np
import itertools
from dataclasses import dataclass
import time
import functools


from utils.AOC import GridAOC

@dataclass
class Point:
    x: int
    y: int

    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)

class Day4(GridAOC):
    DAY = 4
    
    def __init__(self):
        super().__init__()
        self.directions = [Point(*x) for x in itertools.product((-1, 0, 1), repeat=2) if x != (0, 0)]
        self.x_max, self.y_max = self.input.shape

    def get_point(self, point: Point):
        if 0 <= point.x < self.x_max and 0 <= point.y < self.y_max:
            return self.input[point.x, point.y]
        else:
            raise IndexError("Out of bounds")
    
    def part_1(self):
        count = 0
        for start_point in np.argwhere(self.input == "X"):
            for direction in self.directions:
                pos = Point(*start_point)
                for target in ("M", "A", "S"):
                    pos = pos + direction
                    try:
                        if self.get_point(pos) == target:
                            continue
                        break
                    except IndexError:
                        break
                else:
                    count += 1
                    
        return count
            
        
    def part_2(self):
        count = 0
        for start_point in np.argwhere(self.input == "A"):
            start_point = Point(*start_point)
            try:
                diag1 = sorted([self.get_point(start_point + direction) for direction in [Point(1, 1), Point(-1, -1)]])
                diag2 = sorted([self.get_point(start_point + direction) for direction in [Point(1, -1), Point(-1, 1)]])
            except IndexError:
                continue
            
            if (diag1 == ["M", "S"] and diag2 == ["M", "S"]):
                count += 1
                
        return count
                
        
if __name__ == "__main__":
    day_4 = Day4()
    print(day_4.part_1())
    print(day_4.part_2())