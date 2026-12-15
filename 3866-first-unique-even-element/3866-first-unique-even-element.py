class Solution:
    def firstUniqueEven(self, nums: list[int]) -> int:
        hm={}
        for i in nums:
            hm[i]=hm.get(i,0)+1
        res=[]
        for key,value in hm.items():
            if key%2==0 and value==1:
                res.append(key)
        if len(res)==0:
            return -1
        else:
            return res[0]
                