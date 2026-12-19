class Solution:
    def simplifyPath(self, path: str) -> str:
        s = []
        dirs = path.split("/")
        print(dirs)

        for dir_ in dirs:
            if dir_ == "..":
                if s:
                    s.pop()
            elif dir_ and dir_ != ".":
                s.append(dir_)
        
        return "/" + "/".join(s)


