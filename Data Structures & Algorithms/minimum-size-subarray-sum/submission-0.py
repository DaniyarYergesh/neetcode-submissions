class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        L,sum = 0,0
        length = len(nums) + 1

        for R in range(len(nums)):
            sum += nums[R]

            while sum >= target:
                length = min(length, R-L+1)
                sum -= nums[L]
                L+=1
        return 0 if length == len(nums) + 1 else length
        