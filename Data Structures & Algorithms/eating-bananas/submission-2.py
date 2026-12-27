class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        low, high = 1, max(piles)
        out = high
        
        while low <= high: 
            k = (low + high)//2
            localh = h
            print (k)

            for pile in piles: 
                localh -= math.ceil(float(pile)/k)

            print (localh)
            if localh >= 0:
                if k < out: out = k
                high = k - 1
            else: 
                low = k + 1

        return out