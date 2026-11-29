class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        i = 0
        while i < len(matrix):
            if matrix[i][0] > target:
                j = 0
                while j < len(matrix[i-1]):
                    if target in matrix[i-1]:
                        return True
                    j += 1
                break
            
            i += 1

        return False
            


print(Solution().searchMatrix([[1,3,5,7],[10,11,16,20],[23,30,34,60]], 3))
print(Solution().searchMatrix([[1,3,5,7],[10,11,16,20],[23,30,34,60]], 13))