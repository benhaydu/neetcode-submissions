class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l, r = 0, len(matrix) - 1
        while l <= r:
            mid = (l + r) // 2
            if matrix[mid][0] <= target <= matrix[mid][-1]:
                start, end = 0, len(matrix[mid]) - 1
                while start <= end:
                    middle = (start + end) // 2
                    if matrix[mid][middle] == target:
                        return True
                    elif matrix[mid][middle] < target:
                        start = middle + 1
                    else:
                        end = middle - 1
                return False
            elif matrix[mid][0] < target:
                l = mid + 1
            else:
                r = mid - 1
        return False
