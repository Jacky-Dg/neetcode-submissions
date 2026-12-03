class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort()
        leng = len(people)
        num_boats = 0 if leng % 2 == 0 else 1

        l, r = 0, leng - 1
        while l < r:
            if people[l] + people[r] <= limit:
                l += 1
            r -= 1
            num_boats += 1
        
        return num_boats