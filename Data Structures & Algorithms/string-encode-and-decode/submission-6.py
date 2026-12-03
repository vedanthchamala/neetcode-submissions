class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []
        for word in strs:
            res.append(str(len(word)))
            res.append("#")
            res.append(word)
        return "".join(res)


    def decode(self, s: str) -> List[str]:
        res = []
        l = 0
        while l < len(s):
            r = l
            while s[r] != "#":
                r += 1
            ln = int(s[l:r])
            l = r + 1
            r = l + ln
            res.append(s[l:r])
            l = r
        return res
            

            




