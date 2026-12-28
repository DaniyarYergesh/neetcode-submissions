class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        minSum = nums[0]
        maxSum = nums[0]
        curSum = 0
        curSumMin = 0
        totalSum = 0
        for n in nums:
            totalSum += n
            curSum = max(curSum, 0)
            curSum += n
            maxSum = max(maxSum, curSum)
            curSumMin = min(curSumMin, 0)
            curSumMin += n
            minSum = min(minSum, curSumMin)

        if maxSum > totalSum - minSum or totalSum <= minSum :
            return maxSum
  
        return totalSum - minSum