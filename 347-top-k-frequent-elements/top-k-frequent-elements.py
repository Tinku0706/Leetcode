from collections import Counter
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        
        mp=Counter(nums)
        res=sorted(mp.items(),key=lambda x:-x[1])
        ls=[]
        for key in res:
            if len(ls)<k:
                ls.append(key[0])
        return ls

        