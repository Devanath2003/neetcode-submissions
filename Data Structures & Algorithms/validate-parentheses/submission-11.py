class Solution:
    def isValid(self, s: str) -> bool:
        

        stack = []

        para = {'(':')','[':']','{':'}'}

        for c in s:
            if c in para:
                stack.append(c)
            elif len(stack) != 0:
                if c == para[stack[-1]]:
                    stack.pop()
                else:
                    return False
            else:
                return False
        
        if len(stack) == 0:
            return True
        else:
            return False
            

        