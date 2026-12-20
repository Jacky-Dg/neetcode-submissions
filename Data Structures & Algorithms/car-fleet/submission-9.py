class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleets = sorted(zip(position, speed), reverse=True)
        s = []

        for pos, spd in fleets:
            t = (target - pos) / spd

            if not s or t > s[-1]:
                s.append(t)
        
        return len(s)
                

