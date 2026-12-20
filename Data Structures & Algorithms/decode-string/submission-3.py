class Solution:
    def decodeString(self, str_: str) -> str:
        s = []

        for c in str_:
            if c != ']':
                s.append(c)
            else:
                substr = ""
                while s[-1] != '[':
                    substr = s.pop() + substr
                s.pop()
                
                k = ""
                while s and s[-1].isdigit():
                    k = s.pop() + k
                s.append(int(k) * substr)
            
        return "".join(s)

                


                