class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int: 
        if len(intervals)==0:
            return 0
        count=0
        intervals.sort(key=lambda x:x[1])
        finished=intervals[0][1]
        for i in range(1,len(intervals)):
            if intervals[i][0]>=finished:
                finished=intervals[i][1]
            else:
                count+=1
        return count

        