class Solution:
    def findMin(self, nums: List[int]) -> int:
        lo, hi = 0, len(nums) -1

        ans = 0

        while lo <= hi:
            mid = (lo+hi) // 2
            if nums[mid] <= nums[-1]:
                ans = mid
                hi = mid-1
            else:
                lo = mid+1

        return nums[ans]