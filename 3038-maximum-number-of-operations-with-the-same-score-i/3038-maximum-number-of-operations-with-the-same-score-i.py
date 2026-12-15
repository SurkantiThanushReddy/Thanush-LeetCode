class Solution:
    def maxOperations(self, nums: List[int]) -> int:
        sum=0
        res=[]
        for i in range(len(nums)):
            if i%2==0 and i<len(nums)-1:
                sum=nums[i]+nums[i+1]
                res.append(sum)
        print(res)
        if len(res)==1:
            return 1
        else:
            cnt=1
            for i in range(len(res)-1):
                if res[i+1]==res[i]:
                    cnt+=1
                else:
                    break
        return cnt
