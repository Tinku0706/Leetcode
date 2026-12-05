class Solution:
    def maxScore(self, cardPoints: list[int], k: int) -> int:
        n = len(cardPoints)
        if k == n:
            return sum(cardPoints)
        window = n-k
        total = sum(cardPoints)
        curr = sum(cardPoints[:window])
        mini = curr
        for right in range(window,n):
            curr += cardPoints[right]-cardPoints[right-window]
            mini = min(mini,curr)
        return total-mini    