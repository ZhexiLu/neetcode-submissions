class Solution:
    def search(self, nums: List[int], target: int) -> int:
        lo, hi = 0, len(nums) - 1
        
        while lo <= hi:                  # 注意是 <=：lo == hi 时还剩一个数要看
            mid = (lo + hi) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                lo = mid + 1             # mid 太小，它和它左边都不可能
            else:
                hi = mid - 1             # mid 太大，它和它右边都不可能
        return -1
