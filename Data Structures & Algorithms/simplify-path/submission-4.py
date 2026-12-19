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
        
        res = ""
        for dir_ in s:
            res = res + "/" + dir_
        return res if res else "/"


