class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        out = [0]*len(temperatures)
        stor = []

        for i, t in enumerate(temperatures): 
            while stor and stor[-1][1] < t:
                storI, storT = stor.pop()
                out[storI] = (i - storI)

            stor.append([i,t])

        return out

