class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
       index=0
       for j in range(0,len(nums)):
         if nums[j]!=0:
            nums[j],nums[index]=nums[index],nums[j]
            index+=1

        