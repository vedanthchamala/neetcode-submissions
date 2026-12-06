class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        mp = {}
        best = 0
        for r in range(len(s)):
            mp[s[r]] = mp.get(s[r], 0) + 1
            while l < r and mp[s[r]] > 1:
                mp[s[l]] -= 1
                if mp[s[l]] == 0:
                    del mp[s[l]]
                l += 1
            best = max(best, r - l + 1)
        return best

            



        