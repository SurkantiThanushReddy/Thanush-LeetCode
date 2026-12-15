class Solution:
    def partitionString(self, s: str) -> List[str]:
        # st=[]
        # for i in s:
        #     st.append(i)
        # print(st)
        # seen=[]
        # for i in range(len(st)):
        #     if st[i] not in seen :
        #         seen.append(st[i])
        #     else:
        #         if i<len(st)-1:
        #             seen.append(st[i]+st[i+1])
        #         else:
        #             seen.append(st[i])
        # return seen
        seen=[]
        sset=set()
        cur=""
        for i in s:
            cur+=i
            if cur not in sset:
                seen.append(cur)
                sset.add(cur)
                cur=""
        return seen


            