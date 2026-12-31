class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if not matrix or not matrix[0]:
            return False

        rows, cols = len(matrix), len(matrix[0])
        left, right = 0, rows * cols - 1

        while left <= right:
            middle = left + (right - left) // 2
            r,c = divmod(middle, cols)
            val = matrix[r][c]

            if val == target:
                return True
            elif val < target:
                left = middle + 1
            else:
                right = middle - 1
        
        return False
