class Solution:
    def appendCharacters(self, s: str, t: str) -> int:
        tI = 0
        lenT = len(t)

        for c in s:
            if c == t[tI]:
                tI += 1
            if tI == lenT:
                return 0
        
        return lenT - tI