class Solution:
    def missingRolls(self, rolls: list[int], mean: int, n: int) -> list[int]:
        summ=0
        res=[]
        for i in rolls:
            summ+=i
        mn=len(rolls)+n
        sumn=(mn*mean)-summ
        if sumn<n or sumn>6*n:
            return []
        d=sumn//n
        r=sumn%n
        for i in range(n):
            if i<r:
                res.append(d+1)
            else:
                res.append(d)
        return res
        