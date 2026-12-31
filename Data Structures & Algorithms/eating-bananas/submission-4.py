class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        nums = piles
        hi = max(nums)
        lo = 1
        ans = hi
        while lo <= hi:
            mid = (lo+hi) // 2
            time = 0

            for pile in piles:
                time += math.ceil(pile/mid)

            if time <= h:
                ans = mid
                hi = mid-1
            else:
                lo = mid+1

        return ans
            
                

            

