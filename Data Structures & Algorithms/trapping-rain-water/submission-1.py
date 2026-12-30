class Solution:
    def trap(self, height: List[int]) -> int:
        if not height:
            return 0

        abs_max = max(height)
        total = abs_max * len(height) - sum(height)

        l, left_max = 0, height[0]
        while left_max < abs_max:
            left_max = max(left_max, height[l])
            total -= abs_max - left_max
            l += 1

        r, right_max = len(height) - 1, height[-1]
        while right_max < abs_max:
            right_max = max(right_max, height[r])
            total -= abs_max - right_max
            r -= 1

        return total