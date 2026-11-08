class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        # Get the matrix size n.
        n = len(matrix)

        # Step 1: Transpose the matrix.
        # Iterate through each row i.
        for i in range(n):
            # Iterate through columns j from i + 1 to n - 1.
            for j in range(i + 1, n):
                # Swap matrix[i][j] with matrix[j][i].
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

        # Step 2: Reverse each row.
        # Iterate through every row.
        for row in matrix:
            # Reverse that row in place.
            row.reverse()
