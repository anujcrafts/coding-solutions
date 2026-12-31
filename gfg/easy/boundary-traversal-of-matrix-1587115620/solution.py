class Solution:
    def boundaryTraversal(self, mat: list[list[int]]) -> list[int]:
        n = len(mat)
        m = len(mat[0])
        ans = []

        # Single row
        if n == 1:
            return mat[0]

        # Single column
        if m == 1:
            return [mat[i][0] for i in range(n)]

        # 1. Top row (left -> right)
        for j in range(m):
            ans.append(mat[0][j])

        # 2. Right column (top -> bottom, excluding top corner)
        for i in range(1, n):
            ans.append(mat[i][m - 1])

        # 3. Bottom row (right -> left, excluding bottom-right corner)
        for j in range(m - 2, -1, -1):
            ans.append(mat[n - 1][j])

        # 4. Left column (bottom -> top, excluding both corners)
        for i in range(n - 2, 0, -1):
            ans.append(mat[i][0])

        return ans