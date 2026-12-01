class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        m = len(matrix)
        n = len(matrix[0])

        #Check whether the last row or column contains any zeros since we are using them as markers
        last_row_zero = any(matrix[m-1][col] == 0 for col in range(n))
        last_col_zero = any(matrix[row][n-1] == 0 for row in range(m))

        #Traverse all cells excluding last row and column 
        for row in range(m - 1):
            for col in range(n - 1):
                #Check if any number is zero
                if matrix[row][col] == 0:
                    #Mark the row using the last col 
                    matrix[row][n - 1] = 0
                    #Mark the col using the last row 
                    matrix[m - 1][col] = 0
        
        #Traverse the interiror again 
        for row in range(m - 1):
            for col in range(n - 1):
                #Check if row or col markers are 0 
                if matrix[row][n - 1] == 0 or matrix[m - 1][col] == 0:
                    #Set the current number to 0
                    matrix[row][col] = 0
        
        #If the last row originally contained a zero
        if last_row_zero:
            #Clear the entire last row 
            for col in range(n):
                matrix[m-1][col] = 0
        
        #If the last col originally contained a zero 
        if last_col_zero:
            #Clear the entire last col 
            for row in range(m):
                matrix[row][n - 1] = 0
