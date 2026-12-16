class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        cars = sorted(zip(position, speed), reverse = True)
        stack = []
        fleets = 0
        prev = 0
        for pos, speed in cars:
            time = (target - pos) / speed
            if time > prev:
                fleets += 1
                prev = time
        return fleets



        