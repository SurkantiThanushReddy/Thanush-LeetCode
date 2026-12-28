class Solution:
    def replaceElements(self, arr: list[int]) -> list[int]:
        # for i in range(len(arr)):
        #     if i!=len(arr)-1:
        #         arr[i]=max(arr[i+1:])
        #     else:
        #         arr[i]=-1
        # return arr
        m=-1
        for i in range(len(arr)-1,-1,-1):
            temp=arr[i]
            arr[i]=m
            m=max(m,temp)
        return arr