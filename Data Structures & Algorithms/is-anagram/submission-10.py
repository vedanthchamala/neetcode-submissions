class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        count1 = [0] * 26
        count2 = [0] * 26
        for char in s:
            count1[ord(char) - ord('a')] += 1
        for char in t:
            count2[ord(char) - ord('a')] += 1
        return count1 == count2

        


        