class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        sp = []
        sn = []

        for asteroid in asteroids:
            if asteroid < 0:
                sn.append(asteroid)
            if asteroid > 0:
                sp.append(asteroid)

            if sp and sn:
                if sp[-1] > abs(sn[-1]):
                    sn.pop()
                elif sp[-1] < abs(sn[-1]):
                    sp.pop()
                else:
                    sn.pop()
                    sp.pop()
    
        return sp if sp else sn