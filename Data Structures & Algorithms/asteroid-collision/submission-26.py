class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        s = []

        for asteroid in asteroids:
            if asteroid > 0:
                s.append(asteroid)
            
            else:
                while s and s[-1] > 0 and s[-1] <= abs(asteroid):
                    s.pop()

                # if s and s[-1] == abs(asteroid):
                #     s.pop()

                if not s or s[-1] < 0:
                    s.append(asteroid)         
        
        return s