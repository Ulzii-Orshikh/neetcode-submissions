class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        localmax = 0

        while left < right: 
            distance = right - left
            volume = min(heights[left], heights[right]) * distance
            
            if volume > localmax: localmax = volume

            if heights[left] <= heights[right]:
                left = left + 1
            else: 
                right = right - 1
            

        return localmax
        