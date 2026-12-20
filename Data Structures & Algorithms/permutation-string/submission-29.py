class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        win = len(s1)
        mp1 = {}
        for char in s1:
            mp1[char] = mp1.get(char, 0) + 1
        mp2 = {}
        l = 0
        best = 0
        for r in range(len(s2)):
            mp2[s2[r]] = 1 + mp2.get(s2[r], 0)

            while (r - l + 1) > win:
                mp2[s2[l]] -= 1
                if mp2[s2[l]] == 0:
                    del mp2[s2[l]]
                l += 1
            if mp1 == mp2:
                return True
        return False


        
        
        