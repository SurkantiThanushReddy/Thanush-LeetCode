class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort()
        res=[intervals[0]]
        for i in intervals[1:]:
            if res[-1][1]<i[0]:
                res.append(i)
            else:
                res[-1][1]=max(i[1],res[-1][1])
        return res