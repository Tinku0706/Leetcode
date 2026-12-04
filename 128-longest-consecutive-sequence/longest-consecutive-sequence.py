class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        s=set(nums)
        count=maxc=0
        for i in s:
            if i-1 not in s:
                current=i
                count=1
                while current+1 in s:
                    count+=1
                    current+=1
                maxc=max(maxc,count)
        return maxc