class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        new = sorted(zip(position, speed), reverse = True)
        prev = 0
        fleets = 0
        for pos, speed in new:
            time = (target - pos) / speed
            if time > prev:
                fleets += 1
                prev = time
        return fleets



        