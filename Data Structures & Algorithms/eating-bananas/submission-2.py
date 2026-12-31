class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        lo, hi = 1, max(piles)
        ans = hi                                  # 最大的速度一定吃得完
        while lo <= hi:
            mid = (lo + hi) // 2
            time = 0
            for p in piles:
                time += (p + mid - 1) // mid      # 这一堆要几小时（向上取整）
            if time <= h:                         # 能吃完：记下，再试更小的速度
                ans = mid
                hi = mid - 1
            else:                                 # 吃不完：速度要更大
                lo = mid + 1
        return ans