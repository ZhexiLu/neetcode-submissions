class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        a = []

        for i in matrix:
            a += i
        print(a)
        # a = [1,2,4,8,10,11,12,13 ,14,20,30,40]

        lo, hi =  0, len(a)-1

        while lo <= hi:
            mid = (lo + hi) // 2
            if a[mid] == target:
                return True
            elif a[mid] < target:
                lo = mid +1

            else:
                hi = mid-1
        return False
                