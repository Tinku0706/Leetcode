class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        i=j=0
        count=0
        g.sort()
        s.sort()
        gsize=len(g)
        ssize=len(s)
        while i<gsize and j <ssize:
            if g[i]<=s[j]:
                count+=1
                i+=1
                j+=1
            else:
                j+=1
        return count

        