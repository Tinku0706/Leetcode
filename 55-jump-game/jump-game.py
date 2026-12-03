class Solution:
    def canJump(self, nums: list[int]) -> bool:
        maxdistance=0
        for i in range(len(nums)):
            if i>maxdistance:
                return False
            maxdistance=max(maxdistance,i+nums[i])

            if maxdistance>=len(nums)-1:
                return True
        return True
        