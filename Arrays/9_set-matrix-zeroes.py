# LeetCode Q. 73. Set Matrix Zeroes
# Given an m x n integer matrix matrix, if an element is 0, 
# set its entire row and column to 0's.
# You must do it in place.

class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None
        rows, cols = len(matrix), len(matrix[0])

        first_row_has_zero = False
        for c in range(cols):
            if matrix[0][c] == 0:
                first_row_has_zero = True
                break
        
        first_col_has_zero = False
        for r in range(rows):
            if matrix[r][0] == 0:
                first_col_has_zero = True
                break
        
        for r in range(1, rows):
            for c in range(1, cols):
                if matrix[r][c] == 0:
                    matrix[r][0] = 0
                    matrix[0][c] = 0
        
        for r in range(1, rows):
            if matrix[r][0] == 0:
                for c in range(1, cols):
                    matrix[r][c] = 0

        for c in range(1, cols):
            if matrix[0][c] == 0:
                for r in range(1, rows):
                    matrix[r][c] = 0

        if first_col_has_zero:
            for r in range(rows):
                matrix[r][0] = 0

        if first_row_has_zero:
            for c in range(cols):
                matrix[0][c] = 0
