class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key=lambda x:x[1])
        check=intervals[0]
        overlap=-1
        for i in intervals:
            if check[1]>i[0]:
                overlap+=1
            else:
                check=i
        return overlap
