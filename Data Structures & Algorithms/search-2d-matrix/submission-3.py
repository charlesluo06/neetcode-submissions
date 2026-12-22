class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        #given m x n 2-D int array, and int target
        #notes: each row is sorted in inc order, first int in each row is greater than last int of prev row.
        #return true if target exists in the matrix, false if not
        #must be O(log(m*n)) time
        
        #always at least 1 row, n = # of cols, every row is same length

        #target = 14
        #[[1,2,4,8], [10,11,12,13], [14,20,30,40]]
        #binary search on rows, then binary search on vals in row[i] (row)
        #if target is < first val of row shift r ptr, if target > last val of the row, shift left
        #found row, perform normal binary search for val
        #i = row, j = index in that row
        l = 0
        r = len(matrix) - 1#start with rows
        while l<=r:
            mid = (l+r) // 2
            if target < matrix[mid][0]:
                r = mid - 1
            elif target > matrix[mid][len(matrix[mid]) - 1]:
                l = mid + 1
            else:
                l = 0
                r = len(matrix[mid]) - 1
                while l <= r:
                    midVal = (l+r) // 2
                    if matrix[mid][midVal] == target:
                        return True
                    elif matrix[mid][midVal] < target:
                        l = midVal + 1
                    else:
                        r = midVal - 1
        return False
