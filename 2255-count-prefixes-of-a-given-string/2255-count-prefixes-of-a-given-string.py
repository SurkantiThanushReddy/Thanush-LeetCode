class Solution:
    def countPrefixes(self, words: list[str], s: str) -> int:
        cnt=0
        for i in words:
            if len(i)>len(s):
                continue
            for j in range(len(i)):
                if i[j]!=s[j]:
                    break
            else:
                cnt+=1
        return cnt