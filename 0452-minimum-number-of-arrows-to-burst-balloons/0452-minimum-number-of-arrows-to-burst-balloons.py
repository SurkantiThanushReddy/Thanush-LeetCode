class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        points.sort(key=lambda i:i[1])
        pos=points[0]
        arro=1
        for i in points:
            if pos[1]<i[0]:
                arro+=1
                pos=i
        return arro
            