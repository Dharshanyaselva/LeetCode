class Solution:
    def findPeakGrid(self, mat: list[list[int]]) -> list[int]:
        rows = len(mat)
        cols = len(mat[0])

        left = 0
        right = cols - 1

        while left <= right:
            mid = (left + right) // 2

            row = max(range(rows), key=lambda r:mat[r][mid])

            current = mat[row][mid]
            left_val = mat[row][mid - 1] if mid > 0 else -1
            right_val = mat[row][mid + 1] if mid < cols -1 else -1

            if left_val > current:
                right = mid - 1
            elif right_val > current:
                left = mid + 1
            else:
                return [row, mid]
        return [-1, -1]