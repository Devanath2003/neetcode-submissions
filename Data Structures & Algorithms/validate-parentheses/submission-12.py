class Solution:
    def isValid(self, s: str) -> bool:
        

        stack = []

        para = {'(':')','[':']','{':'}'}

        for c in s:
            if c in para:
                stack.append(c)
            else :
                if len(stack) != 0 and c == para[stack[-1]]:
                    stack.pop()
                else:
                    return False
            
        
        if not stack:
            return True
        else:
            return False
            

        