from utils.AOC import LineGroupAOC

import dataclasses
from typing import List


@dataclasses.dataclass
class Rule:
    first: int
    second: int
    
    def __init__(self, rule: str) -> None:
        self.first, self.second = map(int, rule.split("|"))
        
    def check(self, update: List[int]) -> bool:
        try:
            return update.index(self.first) < update.index(self.second)      
        except ValueError:
            return True

class Day5(LineGroupAOC):
    DAY = 5

    def __init__(self):
        super().__init__()
        self.rules = self.parse_rules()
        self.updates = self.parse_updates()
        
    def parse_rules(self):
        rules = []
        for rule in self.input[0]:
            rules.append(Rule(rule))
            
        return rules
    
    def parse_updates(self):
        updates = []
        for update in self.input[1]:
            updates.append(list(map(int, update.split(","))))
            
        return updates

    def part_1(self):
        count = 0
        for update in filter(lambda x: all(rule.check(x) for rule in self.rules), self.updates):
            count += update[len(update)//2]
            
        return count
    
    def part_2(self):
        
    
if __name__ == "__main__":
    day = Day5()
    print(day.part_1())
    # print(day.part_2())