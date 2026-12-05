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
        l = r = 0

        while r < len(s):
            r = l
            while s[r] != "#":
                r += 1
            ln = int(s[l:r])
            l = r + 1
            r = l + ln
            word = s[l:r]
            res.append(word)
            l = r
        return res

            
