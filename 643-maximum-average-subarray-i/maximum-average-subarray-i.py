class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        total=sum(nums[:k])
        maxsum=total
        for i in range(k,len(nums)):
            total+=nums[i]
            total-=nums[i-k]
            maxsum=max(maxsum,total)
        return maxsum/k
        

        