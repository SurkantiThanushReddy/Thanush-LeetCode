class Solution:
    def halvesAreAlike(self, s: str) -> bool:
        st=s.lower()
        a=st[0:int(len(s)/2)]
        b=st[int(len(s)/2):int(len(s))]
        ov="aeiou"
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
        
       