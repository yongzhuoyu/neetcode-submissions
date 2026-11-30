class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        result = []

        #Initialise the 4 boundaries that represent the edge of the rectangle 
        top = 0
        right = len(matrix[0]) - 1
        bottom = len(matrix) - 1
        left = 0

        #Check that thee is a valid rectangle 
        while top <= bottom and left <= right:
            #Traverse top row from left to right 
            for col in range(left, right + 1):
                result.append(matrix[top][col])
            top += 1
            #Traverse right col from top to bottom
            for row in range(top, bottom + 1):
                result.append(matrix[row][right])
            right -= 1 
            #Check that row has not been visted before traversing bottom row
            if top <= bottom:
                #Traverse bottom row from right to left
                for col in range(right, left - 1, -1):
                    result.append(matrix[bottom][col])
                bottom -= 1 
            #Check that col has not been visited 
            if left <= right:
                #Traverse left col from botton to top 
                for row in range(bottom, top - 1, -1):
                    result.append(matrix[row][left])
                left += 1 
        return result
