class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        maxc = float('inf')
        total = left = 0
        for right in range(len(nums)):
            total += nums[right]
            while total >= target:
                maxc = min(maxc, right-left+1)
                total -= nums[left]
                left += 1
        return 0 if maxc == float('inf') else maxc

        