class Solution:
    def largestNumber(self, nums: list[int]) -> str:
        # temp=""
        # res=[]
        # f=""
        # for i in nums:
        #     temp+=str(i)
        # for i in temp:
        #     res.append(i)
        # res.sort(reverse=True)
        # for i in res:
        #     f+=i
        # return f
        nums=list(map(str,nums))
        def compare(a,b):
            if a+b>b+a:
                return -1
            return 1
        nums.sort(key=cmp_to_key(compare))
        ans="".join(nums)
        if ans[0]=='0':
            return '0'
        return ans