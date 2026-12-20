class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        check = set()
        best = 0
        for r in range(len(s)):
            
            while l < r and s[r] in check:
                check.remove(s[l])
                l += 1
            check.add(s[r])
            best = max(best, r - l + 1)
        return best
        