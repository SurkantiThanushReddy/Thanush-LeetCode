class Solution:
    def halvesAreAlike(self, s: str) -> bool:
        st=s.lower()
        a=list(st[0:int(len(s)/2)])
        b=list(st[int(len(s)/2):int(len(s))])
        ov=['a','e','i','o','u']
        cnt1=0
        cnt2=0
        for i in a:
            if i in ov:
                cnt1+=1
        for i in b:
            if i in ov:
                cnt2+=1
        if cnt1==cnt2:
            return True
        else:
            return False
        
       