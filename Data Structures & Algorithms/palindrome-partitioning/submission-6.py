class Solution:
    def partition(self, s: str) -> List[List[str]]:
        n = len(s)

        def check(part):
            return part == part[::-1]
        res = []
        path = []
        def backtrack(start):
            if start == n:
                res.append(path.copy())
            for end in range(start + 1, n + 1):
                part = s[start:end]
                if check(part) == True:
                    path.append(part)
                    backtrack(end)
                    path.pop()
        backtrack(0)
        return res

        


        