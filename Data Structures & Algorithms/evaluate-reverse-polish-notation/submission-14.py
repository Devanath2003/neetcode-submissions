class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        

        opStack = []
        operators = {'+','-','*','/'}

        def operation(c,a,b):
            if c == '+':
                return a+b
            elif c == '-':
                return a-b
            elif c == '*':
                return a*b
            else:
                return int(a/b)

        res = None

        for n in tokens:
            if n not in operators:
                opStack.append(int(n))
            else:
                b = opStack.pop()
                a = opStack.pop()
                res = operation(n,a,b)
                opStack.append(res)
            # print(opStack,res)

        
        return opStack[-1]
                    
        