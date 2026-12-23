class Solution:
    def findRestaurant(self, list1: list[str], list2: list[str]) -> list[str]:
        res=[]
        res1=[]
        ans=[]
        for i in range(len(list1)):
            for j in range(len(list2)):
                if list2[j]==list1[i]:
                    res.append(i+j)
                    res1.append(list1[i])
        if len(res1)==1:
            return res1
        minimum=min(res)
        for i in range(len(res)):
            if res[i]==minimum:
                ans.append(res1[i])
        return ans


            