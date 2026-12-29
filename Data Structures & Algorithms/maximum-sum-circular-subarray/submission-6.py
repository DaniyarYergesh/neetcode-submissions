class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        minSum, maxSum = nums[0], nums[0]
        curMax, curMin = 0, 0
        totalSum = 0

        for n in nums:
            curMax = max(curMax + n, n)
            curMin = min(curMin + n, n)
            totalSum += n
            maxSum = max(maxSum,curMax)
            minSum = min(minSum,curMin)
  
        return max(maxSum, totalSum - minSum) if maxSum > 0 else maxSum