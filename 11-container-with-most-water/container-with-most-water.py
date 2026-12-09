class Solution:
    def maxArea(self, height: list[int]) -> int:
        n = len(height)
        left, right = 0, n - 1
        max_area = 0

        while left < right:
            width = right - left
            h_eight = min(height[left], height[right])

            area = width * h_eight
            max_area = max(max_area, area)

            if height[left] < height[right]:
                left += 1
            else:
                right -= 1
        
        return max_area