class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        md={}
        temp=0
        for i in arr:
            md[i]=md.get(i,0)+1
        for key,value in md.items():
            if value==1:
                temp+=1
            if temp==k:
                return key
        return ""
                
        
       
