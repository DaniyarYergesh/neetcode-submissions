class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        minRate = 1
        maxRate = max(piles)
        res = maxRate

        while minRate <= maxRate:
            mid = (minRate + maxRate)//2
            sumHour = 0
            for bananas in piles:
                sumHour += (bananas + mid - 1) // mid
            if sumHour <= h:
                maxRate = mid - 1
                res = min(mid, res)
            elif sumHour > h:
                minRate = mid + 1
        return res