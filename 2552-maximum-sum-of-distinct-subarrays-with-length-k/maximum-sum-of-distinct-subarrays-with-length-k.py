class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        total=left=0
        mp={}
        maxc=0
        for right in range(0,len(nums)):
            total+=nums[right]
            mp[nums[right]]=mp.get(nums[right],0)+1

            if right-left+1>k:
                total-=nums[left]
                mp[nums[left]]-=1
                if mp[nums[left]]==0:
                    del mp[nums[left]]
                left+=1
            if right-left+1==k and len(mp)==k:
                maxc=max(maxc,total)
        return maxc
            
        