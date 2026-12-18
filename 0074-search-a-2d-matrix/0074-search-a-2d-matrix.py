class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        #normal search
        # for row in matrix:
        #     for item in row:
        #         if item==target:
        #             return True 
        #             break
        # return False
        m=len(matrix)
        n=len(matrix[0])
        # sr=0
        # er=(m-1)//2
        # mid=(sr+er)//2
        # while sr<=er:
        # if matrix[mid][0]<=target<=matrix[mid][n-1]:
        l=0
        h=(m*n)-1
        while l<=h:
            mid=(l+h)//2
            r=mid//n
            c=mid%n
            if matrix[r][c]==target:
                return True
            elif matrix[r][c]<target:
                l=mid+1
            else:
                h=mid-1
        return False