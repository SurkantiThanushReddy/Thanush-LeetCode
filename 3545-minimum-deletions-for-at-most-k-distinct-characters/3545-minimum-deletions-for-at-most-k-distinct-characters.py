from collections import Counter
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        c=Counter(s)
        vals = sorted(c.values(),reverse=True)
        if len(c)==k:
            return 0
        else:
            ans=0
            for i in range(len(vals)-1,k-1,-1):
                ans+=vals[i]
            return ans