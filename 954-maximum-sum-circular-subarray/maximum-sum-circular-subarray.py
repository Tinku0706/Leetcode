class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        total=sum(nums)
        cur_max=cur_min=0
        maxsum=float('-inf')
        minsum=float('inf')

        for i in range(len(nums)):
            cur_max=max(nums[i],cur_max+nums[i])
            maxsum=max(maxsum,cur_max)
            cur_min=min(nums[i],cur_min+nums[i])
            minsum=min(minsum,cur_min)

        if maxsum<0:
            return maxsum
        return max(maxsum,total-minsum)
        