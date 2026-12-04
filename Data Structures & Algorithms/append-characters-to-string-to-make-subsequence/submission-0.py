class Solution:
    def appendCharacters(self, s: str, t: str) -> int:
        # find the longest substring of t in s
        # len(t) - longest substring of t in s = return output

        sI = 0
        tI = 0
        lenT = len(t)
        longest = 0

        while sI != len(s) and tI != lenT:
            if s[sI] == t[tI]:
                tI += 1
                longest += 1
            
            sI += 1
        
        return lenT - longest