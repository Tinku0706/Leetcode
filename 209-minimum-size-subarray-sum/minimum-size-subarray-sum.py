class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        maxc=float('inf')
        left=0
        total=0
        for right in range(len(nums)):
            total+=nums[right]
            while total>=target:
                total-=nums[left]
                maxc=min(maxc,right-left+1)
                left+=1
        return 0 if maxc==float('inf') else maxc
        