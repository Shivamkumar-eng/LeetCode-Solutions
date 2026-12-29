class Solution:
    def generateMatrix(self, n: int) -> list[list[int]]:
        matrix=[[0]*n for _ in range(n)]
        top = 0
        bottom = n-1
        left = 0
        right = n - 1
        value=1
        while top <= bottom and left <= right:

            # Left to Right
            for j in range(left, right + 1):
                matrix[top][j]=value
                value+=1
            top += 1

            # Top to Bottom
            for i in range(top, bottom + 1):
                matrix[i][right]=value
                value+=1
            right -= 1

            # Right to Left
            if top <= bottom:
                for j in range(right, left - 1, -1):
                    matrix[bottom][j]=value
                    value+=1
                bottom -= 1

            # Bottom to Top
            if left <= right:
                for i in range(bottom, top - 1, -1):
                    matrix[i][left]=value
                    value+=1
                left += 1

        return matrix
