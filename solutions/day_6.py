import enum
from dataclasses import dataclass, astuple
import multiprocessing

import numpy as np
import tqdm

from utils.AOC import GridAOC

@dataclass(unsafe_hash=True)
class Position:
    x: int
    y: int

    def __add__(self, other):
        return Position(self.x + other.x, self.y + other.y)
    
    def rotate(self):
        self.x, self.y = self.y, -self.x


class Day6(GridAOC):
    DAY = 6

    def __init__(self):
        super().__init__()
        self.grid = np.pad(self.input, 1, "constant", constant_values="0")

    def patrol(self, obstacle=None):
        guard = Position(*np.argwhere(self.grid == "^")[0])
        direction = Position(-1, 0)

        visited = set()
        while True:
            if ((guard.x, guard.y), (direction.x, direction.y)) in visited:
                return (True, 0)

            next_position = guard + direction
            if next_position == obstacle:
                next_position_value = "#"
            else:
                next_position_value = self.grid[next_position.x, next_position.y]

            if next_position_value == "#":
                direction.rotate()
                continue
            elif next_position_value in (".", "^"):
                visited.add(((guard.x, guard.y), (direction.x, direction.y)))
                guard = next_position
                continue
            else:
                visited.add(((guard.x, guard.y), (direction.x, direction.y)))
                break

        return (False, set(position for position, _ in visited))

    def part_1(self):
        _, visited = self.patrol()

        return len(visited)
    
    def will_it_loop(self, obstacle: Position):
        is_loop, _ = self.patrol(obstacle)

        return is_loop

    def part_2(self):
        starting_position = Position(*np.argwhere(self.grid == "^")[0])

        _, visited = self.patrol()
        p = multiprocessing.Pool(4)
        return sum(tqdm.tqdm(p.imap(self.will_it_loop, [obstacle for obstacle in visited if obstacle != starting_position])))

        


if __name__ == "__main__":
    day_6 = Day6()
    import timeit
    print(timeit.timeit(day_6.part_1, number=100)/100)
    print(day_6.part_1())
    print(day_6.part_2())



