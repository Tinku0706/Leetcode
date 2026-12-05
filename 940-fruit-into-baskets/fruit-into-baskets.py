class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        left=total=maxc=0
        mp={}
        for right in range(len(fruits)):
            mp[fruits[right]]=mp.get(fruits[right],0)+1

            while len(mp)>2:
                mp[fruits[left]]-=1
                if mp[fruits[left]]==0:
                    del mp[fruits[left]]
                left+=1
            maxc=max(maxc,right-left+1)
        return maxc
        