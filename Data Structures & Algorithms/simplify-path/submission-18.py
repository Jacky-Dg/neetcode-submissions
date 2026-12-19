class Solution:
    def simplifyPath(self, path: str) -> str:
        s = []
        
        for dir_ in path.split("/"):
            if dir_ == "..":
                if s:
                    s.pop()
            elif dir_ and dir_ != ".":
                s.append(dir_)
        
        return "/" + "/".join(s)


