class Solution:
    def firstUniqueEven(self, nums: list[int]) -> int:
        hm={}
        for i in nums:
            if i%2==0:
                hm[i]=hm.get(i,0)+1
        for key,value in hm.items():
            if key%2==0 and value==1:
                return key
        return -1