class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows, cols = len(matrix), len(matrix[0])

        l, r = 0, (rows * cols) - 1

        while l <= r:
            m = (l + r) // 2
            m_row, m_col = m // cols, m % cols

            if matrix[m_row][m_col] == target: return True

            if target > matrix[m_row][m_col]:
                l = m + 1
            else:
                r = m - 1
        return False
