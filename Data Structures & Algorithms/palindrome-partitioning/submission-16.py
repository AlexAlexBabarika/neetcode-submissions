
class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        def dfs(i, path, curr):
            if i == len(s):
                if path == "":
                    res.append(curr)
                return 

            path += s[i]
               
            # curr.append(s[i])
            dfs(i+1, path, curr.copy())

            if path == path[::-1]:
                dfs(i+1, "", curr + [path])

        dfs(0, "", [])
        return res 