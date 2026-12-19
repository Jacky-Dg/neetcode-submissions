class Solution:
    def simplifyPath(self, path: str) -> str:
        

        # transform string to a absolute canonical path
        # meaning when you encounter certain patterns apply a rule
        # rules
        # 1. "." and ".." are allowed
        # 2. '//' or '/' * n -> to single slash '/'
        # 3. three or more period are valid
        
        # Use a stack
        # iterate through string until you find a index of string
        # if you encounter a period and there is only one period in front of it then remove up through next slash
        # if string is empty return "/"

        parsed = ""

        stack = []
        

        names = path.split("/")
        # identify indices of all "/"

        for name in names:
            if name == "..": 
                if stack:
                    stack.pop()
            elif name and name != ".":
                stack.append(name)
            
        
        return "/" + "/".join(stack)
