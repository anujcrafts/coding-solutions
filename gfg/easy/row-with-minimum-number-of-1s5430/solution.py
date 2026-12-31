class Solution:
    def minRow(self, mat: list[list[int]]) -> int:
        min_ones = float('inf')
        min_row_idx = 1

        for i, row in enumerate(mat, start=1):
            ones_count = sum(row)
            if ones_count < min_ones:
                min_ones = ones_count
                min_row_idx = i

        return min_row_idx