from collections import Counter
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        c=Counter(s)
        vals = sorted(c.values())
        print(vals)
        if len(c)==k:
            return 0
        else:
            ans=0
            for i in range(len(vals)-k):
                ans+=vals[i]
            return ans