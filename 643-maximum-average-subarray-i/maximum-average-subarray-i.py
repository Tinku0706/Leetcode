class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        total=sum(nums[:k])
        maxc=total
        for i in range(k,len(nums)):
            total+=nums[i]
            total-=nums[i-k]
            maxc=max(maxc,total)
        return maxc/k
        