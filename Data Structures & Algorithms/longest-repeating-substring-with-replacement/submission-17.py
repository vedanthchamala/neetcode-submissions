class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        best = 0
        mp = {}
        l = 0
        maj = 0
        maj_char = 0
        for r in range(len(s)):
            mp[s[r]] = 1 + mp.get(s[r], 0)
            while (r - l + 1) - max(mp.values()) > k:
                mp[s[l]] -= 1
                l += 1
            best = max(best, r - l + 1)
        return best







        