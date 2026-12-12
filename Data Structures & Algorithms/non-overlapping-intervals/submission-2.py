class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        cnt=0
        end=intervals[0][1]
        for i in range(1,len(intervals)):
            if intervals[i][0]<end:
                cnt+=1
                end=min(end,intervals[i][1])
            else:
                end=intervals[i][1]
        return cnt
        