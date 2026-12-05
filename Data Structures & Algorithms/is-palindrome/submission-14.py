class Solution:
    def isPalindrome(self, s: str) -> bool:
        new = []
        for char in s.lower()[::-1]:
            if char.isalnum():
                new.append(char)
        st = "".join(new)
        return st == st[::-1]



        