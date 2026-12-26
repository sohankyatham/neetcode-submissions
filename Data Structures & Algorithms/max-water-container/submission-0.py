class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1 
        best = 0

        while left < right:
            width = right - left

            # Figure out the maximum height the container can be to hold the water
            height = min(heights[left], heights[right])
            
            # See if the area is the maximum or not and keep the bigger area
            best = max(best, width*height)

            # Move the shorter wall inward (either one can be moved inward if they're equal)
            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1

        return best