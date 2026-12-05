class Solution:
    def isPalindrome(self, s: str) -> bool:
        lower = s.lower()
        for char in lower:
            if not char.isalnum():
                lower = lower.replace(char, "")
        return lower == lower[::-1]



        