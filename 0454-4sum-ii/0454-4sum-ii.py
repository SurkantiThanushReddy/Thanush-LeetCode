class Solution:
    def fourSumCount(self, nums1: list[int], nums2: list[int], nums3: list[int], nums4: list[int]) -> int:
        h1={}
        cnt=0
        for i in nums1:
            for j in nums2:
                pos=i+j
                h1[pos]=h1.get(pos,0)+1
        for k in nums3:
            for l in nums4:
                p=-(k+l)
                cnt+=h1.get(p,0)
        return cnt        

