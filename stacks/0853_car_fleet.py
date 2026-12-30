from typing import List


class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted(zip(position, speed), reverse=True)
        fleets: list[float] = []

        for pos, spd in cars:
            arrival = (target - pos) / spd
            if not fleets or arrival > fleets[-1]:
                fleets.append(arrival)

        return len(fleets)
