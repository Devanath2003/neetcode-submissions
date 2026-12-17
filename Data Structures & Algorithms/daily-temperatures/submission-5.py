class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        tlen = len(temperatures)

        result = [0] * tlen
        tstack = [] # [temp,index]

        for i, t in enumerate(temperatures):
            while tstack and t > tstack[-1][0]:
                stackT, stackInd = tstack.pop()
                result[stackInd] = (i - stackInd)
            tstack.append([t,i])

        return result






        