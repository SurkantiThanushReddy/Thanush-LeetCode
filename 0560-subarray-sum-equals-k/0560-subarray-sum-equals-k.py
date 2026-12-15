class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        freq={0:1}
        total =0
        cnt=0
        for i in nums:
            total+=i
            cnt+=freq.get(total-k,0)
            freq[total]=freq.get(total,0)+1
        return cnt