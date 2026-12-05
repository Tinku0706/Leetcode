class Solution:
    def maxScore(self, cardPoints: list[int], k: int) -> int:
        size=len(cardPoints)
        if size==k:
            return sum(cardPoints)
        window=size-k
        total=sum(cardPoints)
        cur=sum(cardPoints[:window])
        mini=cur
        for i in range(window,len(cardPoints)):
            cur+=cardPoints[i]-cardPoints[i-window]
            mini=min(mini,cur)
        return total-mini