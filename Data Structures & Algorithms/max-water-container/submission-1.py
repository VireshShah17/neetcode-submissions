class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_water, left, right = 0, 0, len(heights) - 1

        while left < right:
            height = min(heights[left], heights[right])
            area = height * (right - left)
            max_water = max(max_water, area)

            while left < right and heights[left] <= height:
                left += 1
            while left < right and heights[right] <= height:
                right -= 1

        return max_water