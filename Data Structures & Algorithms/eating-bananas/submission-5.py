from math import ceil
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        l,r = 1, max(piles)

        k = r
        while l<=r :

            m = l + ((r-l)//2)

            ttime = 0
            for p in piles:
                ttime += ceil(p/m)
            
            if ttime <= h:
                k = m
                r = m -1
            else:
                l = m + 1
            
        return k
            
                

        