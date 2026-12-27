class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleet = 0
        max_cycle = 0.0
        combo = [[x, y] for x, y in zip(position, speed)]
        cars = sorted(combo, reverse = True)             

        for pos, spd in cars:
            cycle = (target - pos)/spd
            if cycle > max_cycle: 
                fleet += 1
                max_cycle = cycle

        return fleet