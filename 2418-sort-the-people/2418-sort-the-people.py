class Solution:
    def sortPeople(self, names: list[str], heights: list[int]) -> list[str]:
        h={}
        for i in range(len(heights)):
            h[heights[i]]=names[i]
        res=[]
        hsort = dict(sorted(h.items(),reverse=True))
        for i in hsort:
            res.append(h[i])
        return res
        