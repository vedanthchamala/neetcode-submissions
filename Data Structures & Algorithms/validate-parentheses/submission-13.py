class Solution:
    def isValid(self, s: str) -> bool:
        check = {
            ")": "(",
            "}": "{",
            "]": "["
        }

        stack = []
        for char in s:
            if char not in check:
                stack.append(char)
            else:
                if stack and stack[-1] == check[char]:
                    stack.pop()
                else:
                    return False
        if len(stack) == 0:
            return True
        else:
            return False


                






            
            

        