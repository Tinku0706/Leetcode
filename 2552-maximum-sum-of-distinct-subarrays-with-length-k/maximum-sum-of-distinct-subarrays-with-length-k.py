class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        left=0
        freq={}
        total=maxsum=0
        for right in range(len(nums)):
            freq[nums[right]]=freq.get(nums[right],0)+1
            total+=nums[right]
            if right-left+1>k:
                total-=nums[left]
                freq[nums[left]]-=1
                if freq[nums[left]]==0:
                    del freq[nums[left]]
                left+=1
            if right-left+1==k and len(freq)==k:
                maxsum=max(maxsum,total)
        return maxsum
        